"""Continuous inventory envelopes for bounded directional efficiency uncertainty."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.ac_ramp import audit_ac_ramp


def audit_efficiency_box(
    net_ac_mw: Sequence[float], hours: Sequence[float], *,
    charge_efficiency_bounds: Sequence[float], discharge_efficiency_bounds: Sequence[float],
    initial_dc_mwh: float | None = None, capacity_dc_mwh: float, auxiliary_dc_mw: float = 0,
    initial_dc_mwh_bounds: Sequence[float] | None = None,
    reserved_dc_mwh: float = 0, loss_rate_per_hour: Sequence[float] | None = None,
) -> dict:
    """Audit all constant efficiency pairs in a closed rectangular uncertainty set.

    Bounds are ordered [lower, upper] fractions in [0.01,1]. Same prescribed AC
    trajectory, reserve, losses and DC auxiliaries apply to
    every pair; efficiency is not a control. Supply exactly one of initial_dc_mwh
    or ordered initial_dc_mwh_bounds in usable DC MWh. The latter is an independent
    interval of starting energy, not SOC percent or a confidence interval.
    Units, interpolation, sign convention
    and resolution bounds follow audit_ac_ramp. No probabilities are assigned.

    DC forcing increases with both efficiencies: eta_c*p for charging and
    p/eta_d for negative discharge. The linear inventory equation has a positive
    propagation kernel, so the two all-low/all-high corners bound every trajectory
    pointwise. Lower corner controls the floor; upper corner controls capacity.
    Mixed corners cannot exceed either envelope. This claim excludes uncertain
    loss, adaptive dispatch and state-dependent efficiency. Initial energy enters
    with positive coefficient exp(-integral(k dt)); its lower/upper endpoints
    combine with the corresponding efficiency corners. Reserve stays fixed.
    Results are model-based with 1e-8 MWh feasibility tolerance, not certification.
    Complexity is two O(n) AC audits; no quantum or optimization solver required.
    """
    bounds=[]
    for value in (charge_efficiency_bounds, discharge_efficiency_bounds):
        a=np.asarray(value,float)
        if a.shape!=(2,) or not np.isfinite(a).all() or not .01<=a[0]<=a[1]<=1:
            raise ValueError('Ordered finite efficiency bounds in [0.01,1] required')
        bounds.append(a)
    if (initial_dc_mwh is None) == (initial_dc_mwh_bounds is None):
        raise ValueError('Supply exactly one initial energy scalar or interval')
    if initial_dc_mwh_bounds is None:
        initial = [initial_dc_mwh, initial_dc_mwh]
    else:
        initial = np.asarray(initial_dc_mwh_bounds, float)
        if (initial.shape != (2,) or not np.isfinite(initial).all()
                or not 0 <= initial[0] <= initial[1] <= capacity_dc_mwh):
            raise ValueError('Initial usable energy bounds must be ordered within capacity')
    start=perf_counter()
    results=[]
    for i in (0,1):
        results.append(audit_ac_ramp(net_ac_mw,hours,charge_efficiency=float(bounds[0][i]),
            discharge_efficiency=float(bounds[1][i]),initial_dc_mwh=initial[i],
            capacity_dc_mwh=capacity_dc_mwh,auxiliary_dc_mw=auxiliary_dc_mw,
            reserved_dc_mwh=reserved_dc_mwh,loss_rate_per_hour=loss_rate_per_hour))
    low,high=results
    lower=low['audit']['lower_violation_dc_mwh']
    upper=high['audit']['upper_violation_dc_mwh']
    return dict(lower_corner=low,upper_corner=high,robust_feasible=lower<=1e-8 and upper<=1e-8,
                lower_violation_dc_mwh=lower,upper_violation_dc_mwh=upper,
                runtime_s=perf_counter()-start)
