"""Firm constant-power screening using existing continuous standby physics."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.standby import audit_standby_activation
from enerqit.storage_envelope import ActivationWindow


def firm_service_power(
    hours: Sequence[float],
    service: Sequence[bool],
    auxiliary_dc_mw: Sequence[float],
    loss_rate_per_hour: Sequence[float],
    *,
    capacity_dc_mwh: float,
    initial_dc_mwh: float,
    discharge_limit_mw: float,
    discharge_efficiency: float = 0.9,
    reserved_dc_mwh: float = 0,
    terminal_dc_mwh: float = 0,
) -> dict:
    """Maximize constant AC MW across declared service intervals without recharge.

    Consecutive UTC elapsed hours; True intervals deliver the same power, False
    intervals wait. DC auxiliaries and exponential loss rates (1/hour) operate
    throughout. Usable DC MWh exclude inaccessible reserved physical energy.
    Reuses the standby ODE and its constant-coefficient exact transitions.

    Two trajectories (zero and rated service) determine the affine response to
    power. Intersect every boundary constraint and terminal lower bound to obtain
    the optimum in O(n). Continuous states are monotone within each interval.
    If even zero service cannot preserve inventory, return infeasible, not zero
    feasible MW. No recharge, ramp, temperature, degradation, market settlement
    or asset certification. Rates and durations inherit standby model bounds.
    """
    start = perf_counter()
    mask = list(service)
    if not mask or any(type(v) is not bool for v in mask) or not any(mask):
        raise ValueError("service must contain bool flags and at least one True")
    if (
        isinstance(terminal_dc_mwh, (bool, np.bool_))
        or not np.isscalar(terminal_dc_mwh)
        or not np.isfinite(terminal_dc_mwh)
        or not 0 <= terminal_dc_mwh <= capacity_dc_mwh
    ):
        raise ValueError("Terminal inventory must lie inside capacity")
    p = np.asarray(mask, float) * discharge_limit_mw
    case = ActivationWindow(
        tuple(np.zeros(len(mask))),
        tuple(p),
        tuple(hours),
        0,
        discharge_limit_mw,
        capacity_dc_mwh,
        1,
        discharge_efficiency,
    )

    def audit(request):
        return audit_standby_activation(
            case,
            request,
            initial_dc_mwh,
            auxiliary_dc_mw,
            loss_rate_per_hour,
            reserved_dc_mwh=reserved_dc_mwh,
        )

    zero = np.asarray(audit(np.zeros(len(mask)))["requested_usable_dc_mwh"])
    rated = np.asarray(audit(p)["requested_usable_dc_mwh"])
    floor = np.zeros(len(mask) + 1)
    floor[-1] = terminal_dc_mwh
    margin = zero - floor
    if np.any(margin < 0):
        return dict(status="infeasible", firm_ac_mw=None, runtime_s=perf_counter() - start)
    response = zero - rated
    active = response > 0
    fraction = min(1.0, float(np.min(margin[active] / response[active]))) if active.any() else 1.0
    power = fraction * discharge_limit_mw
    replay = audit(np.asarray(mask, float) * power)
    if replay["lower_violation_dc_mwh"] > 1e-7 or replay["upper_violation_dc_mwh"] > 1e-7:
        raise RuntimeError("Firm power replay failed")
    return dict(
        status="optimal",
        firm_ac_mw=float(power),
        service_ac_mwh=float(power * np.dot(mask, hours)),
        audit=replay,
        runtime_s=perf_counter() - start,
    )
