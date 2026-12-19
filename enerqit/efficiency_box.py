"""Continuous inventory envelopes for bounded directional efficiency uncertainty."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.ac_ramp import audit_ac_ramp


def audit_efficiency_box(
    net_ac_mw: Sequence[float], hours: Sequence[float], *,
    charge_efficiency_bounds: Sequence[float], discharge_efficiency_bounds: Sequence[float],
    initial_dc_mwh: float, capacity_dc_mwh: float, auxiliary_dc_mw: float = 0,
    reserved_dc_mwh: float = 0, loss_rate_per_hour: Sequence[float] | None = None,
) -> dict:
    """Audit all constant efficiency pairs in a closed rectangular uncertainty set.

    Bounds are ordered [lower, upper] fractions in [0.01,1]. Same prescribed AC
    trajectory, initial inventory, reserve, losses and DC auxiliaries apply to
    every pair; efficiency is not a control. Units, interpolation, sign convention
    and resolution bounds follow audit_ac_ramp. No probabilities are assigned.

    DC forcing increases with both efficiencies: eta_c*p for charging and
    p/eta_d for negative discharge. The linear inventory equation has a positive
    propagation kernel, so the two all-low/all-high corners bound every trajectory
    pointwise. Lower corner controls the floor; upper corner controls capacity.
    Mixed corners cannot exceed either envelope. This claim excludes uncertain
    loss, adaptive dispatch, state-dependent efficiency and uncertain initial SOC.
    Results are model-based with 1e-8 MWh feasibility tolerance, not certification.
    Complexity is two O(n) AC audits; no quantum or optimization solver required.
    """
    bounds=[]
    for value in (charge_efficiency_bounds, discharge_efficiency_bounds):
        a=np.asarray(value,float)
        if a.shape!=(2,) or not np.isfinite(a).all() or not .01<=a[0]<=a[1]<=1:
            raise ValueError('Ordered finite efficiency bounds in [0.01,1] required')
        bounds.append(a)
    start=perf_counter()
    results=[]
    for i in (0,1):
        results.append(audit_ac_ramp(net_ac_mw,hours,charge_efficiency=float(bounds[0][i]),
            discharge_efficiency=float(bounds[1][i]),initial_dc_mwh=initial_dc_mwh,
            capacity_dc_mwh=capacity_dc_mwh,auxiliary_dc_mw=auxiliary_dc_mw,
            reserved_dc_mwh=reserved_dc_mwh,loss_rate_per_hour=loss_rate_per_hour))
    low,high=results
    lower=low['audit']['lower_violation_dc_mwh']
    upper=high['audit']['upper_violation_dc_mwh']
    return dict(lower_corner=low,upper_corner=high,robust_feasible=lower<=1e-8 and upper<=1e-8,
                lower_violation_dc_mwh=lower,upper_violation_dc_mwh=upper,
                runtime_s=perf_counter()-start)
