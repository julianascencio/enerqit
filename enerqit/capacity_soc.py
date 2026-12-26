"""Fixed battery-response readiness with coupled usable capacity and initial SOC."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.efficiency_box import audit_efficiency_box


def audit_capacity_soc_box(
    net_ac_mw: Sequence[float], hours: Sequence[float], *,
    usable_capacity_dc_mwh_bounds: Sequence[float],
    initial_usable_soc_bounds: Sequence[float],
    charge_efficiency_bounds: Sequence[float],
    discharge_efficiency_bounds: Sequence[float],
    auxiliary_dc_mw: float = 0, reserved_dc_mwh: float = 0,
    loss_rate_per_hour: Sequence[float] | None = None,
) -> dict:
    """Check a fixed AC response across a capacity/SOC/efficiency rectangle.

    Parameters
    ----------
    net_ac_mw, hours
        Instantaneous signed AC boundary MW (positive charges) and elapsed UTC
        hours, using the interpolation and resolution contract of audit_ac_ramp.
    usable_capacity_dc_mwh_bounds
        Ordered [lower, upper] usable DC MWh, strictly positive, at most 1e6.
        Capacity is constant within each response, but unknown within this range.
    initial_usable_soc_bounds
        Ordered fractions in [0,1] of *usable* capacity, excluding fixed reserve.
        This is not raw BMS SOC or a percentage. Initial usable energy is s*C.
    charge_efficiency_bounds, discharge_efficiency_bounds
        Independent constant efficiency ranges; inherited audit_efficiency_box
        validation applies. No probability or confidence level is attached.
    auxiliary_dc_mw, reserved_dc_mwh, loss_rate_per_hour
        Fixed DC auxiliary demand, fixed inaccessible reserve, interval loss
        rates. These and AC power must be independent of capacity and SOC.

    Returns
    -------
    dict
        Worst floor and capacity violations, robust_feasible, two witness audits,
        input bounds and runtime. The overflow witness bounds E-C, NOT E itself
        across capacities. Feasibility uses the inherited 1e-8 DC MWh tolerance.

    Notes
    -----
    E(t)=a(t)*s*C+b(t), with 0<a<=1 and b independent of C,s. Hence E increases
    with C and s, while E-C has capacity derivative a*s-1<=0. Both worst
    violations therefore occur at minimum capacity: low SOC/efficiencies for
    the floor, high SOC/efficiencies for overflow. This keeps initial energy
    coupled to the same capacity used for the upper constraint. Two O(n) audits
    suffice; a larger-capacity trajectory can have higher absolute energy without
    having a worse overflow margin. Independent sampling tests implementation,
    not this ordering argument. Excludes reserve proportional to capacity,
    capacity-dependent power/loss/efficiency, changing capacity and adaptive
    control. No field certification, optimizer, dispatch or quantum execution.
    """
    start = perf_counter()
    parsed = []
    for value, maximum, positive in (
        (usable_capacity_dc_mwh_bounds, 1e6, True),
        (initial_usable_soc_bounds, 1., False),
    ):
        raw = np.asarray(value, dtype=object)
        a = np.asarray(value, dtype=float)
        if (a.shape != (2,) or any(isinstance(v, (bool, np.bool_)) for v in raw.flat)
                or not np.isfinite(a).all() or not 0 <= a[0] <= a[1] <= maximum
                or (positive and a[0] == 0)):
            raise ValueError('Ordered finite capacity/SOC bounds within the declared limits required')
        parsed.append(a)
    capacity, soc = parsed
    minimum_capacity = float(capacity[0])
    r = audit_efficiency_box(
        net_ac_mw, hours, capacity_dc_mwh=minimum_capacity,
        initial_dc_mwh_bounds=(soc*minimum_capacity).tolist(),
        charge_efficiency_bounds=charge_efficiency_bounds,
        discharge_efficiency_bounds=discharge_efficiency_bounds,
        auxiliary_dc_mw=auxiliary_dc_mw, reserved_dc_mwh=reserved_dc_mwh,
        loss_rate_per_hour=loss_rate_per_hour,
    )
    return dict(
        robust_feasible=r['robust_feasible'],
        lower_violation_dc_mwh=r['lower_violation_dc_mwh'],
        upper_violation_dc_mwh=r['upper_violation_dc_mwh'],
        floor_witness=r['lower_corner'], overflow_witness=r['upper_corner'],
        witness_capacity_dc_mwh=minimum_capacity,
        usable_capacity_dc_mwh_bounds=capacity.tolist(),
        initial_usable_soc_bounds=soc.tolist(),
        feasibility_tolerance_dc_mwh=1e-8, runtime_s=perf_counter()-start,
    )


def audit_retention_paths(
    net_ac_mw: Sequence[float], hours: Sequence[float], *,
    loss_rate_paths_per_hour: Sequence[Sequence[float]],
    usable_capacity_dc_mwh_bounds: Sequence[float],
    initial_usable_soc_bounds: Sequence[float],
    charge_efficiency_bounds: Sequence[float],
    discharge_efficiency_bounds: Sequence[float],
    auxiliary_dc_mw: float = 0, reserved_dc_mwh: float = 0,
) -> dict:
    """Audit a fixed AC response against 1..64 explicitly supplied loss paths.

    Rows contain one nonnegative per-hour loss rate per elapsed UTC interval.
    Rows remain paired trajectories: no Cartesian mixing between intervals or
    probabilities are inferred. Every row is crossed with the same independent
    capacity/SOC/efficiency box. Inherited physical units, input bounds and
    interpolation apply. At most 16384 original path-interval pairs are accepted.

    Returns every path audit and the first worst floor/overflow path indices
    (zero-based; ties use input order). A pass covers only these declared paths,
    not unsampled rates or a continuum. No favorable path selection or adaptation
    is permitted. O(paths*intervals) time/storage, two corner audits per path.
    Negative extrapolated inventory remains diagnostic only; uncertain loss is
    enumerated, never ordered using an unphysical post-depletion trajectory.
    """
    start = perf_counter()
    h = np.asarray(hours, float)
    rates = np.asarray(loss_rate_paths_per_hour, float)
    if (h.ndim != 1 or rates.ndim != 2 or not 1 <= rates.shape[0] <= 64
            or rates.shape[1] != h.size or not 1 <= rates.size <= 16384
            or not np.isfinite(rates).all() or np.any(rates < 0)):
        raise ValueError('Provide 1..64 finite nonnegative loss paths with matching intervals')
    reports = [audit_capacity_soc_box(net_ac_mw, hours,
        usable_capacity_dc_mwh_bounds=usable_capacity_dc_mwh_bounds,
        initial_usable_soc_bounds=initial_usable_soc_bounds,
        charge_efficiency_bounds=charge_efficiency_bounds,
        discharge_efficiency_bounds=discharge_efficiency_bounds,
        auxiliary_dc_mw=auxiliary_dc_mw, reserved_dc_mwh=reserved_dc_mwh,
        loss_rate_per_hour=row) for row in rates]
    low = int(np.argmax([r['lower_violation_dc_mwh'] for r in reports]))
    high = int(np.argmax([r['upper_violation_dc_mwh'] for r in reports]))
    return dict(paths=reports, worst_floor_path=low, worst_overflow_path=high,
        lower_violation_dc_mwh=reports[low]['lower_violation_dc_mwh'],
        upper_violation_dc_mwh=reports[high]['upper_violation_dc_mwh'],
        declared_paths_feasible=all(r['robust_feasible'] for r in reports),
        coverage='declared finite loss paths only', runtime_s=perf_counter()-start)
