"""Firm constant-power screening using existing continuous standby physics."""

from collections.abc import Sequence
from dataclasses import replace
from time import perf_counter

import numpy as np

from enerqit.standby import _coefficients, audit_standby_activation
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

    Zero-service inventory and a direct unit-power recurrence determine the
    affine response without subtracting nearly equal inventory trajectories. Intersect every boundary constraint and terminal lower bound to obtain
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
    unit_case = replace(case, upper_mw=tuple(float(v) for v in mask), discharge_mw=1)
    retention, increment, _, _ = _coefficients(
        unit_case, np.zeros(len(mask)), loss_rate_per_hour, 0
    )
    response = np.zeros(len(mask) + 1)
    for i, (a, b) in enumerate(zip(retention, increment)):
        response[i + 1] = a * response[i] - b
    floor = np.zeros(len(mask) + 1)
    floor[-1] = terminal_dc_mwh
    margin = zero - floor
    if np.any(margin < 0):
        return dict(status="infeasible", firm_ac_mw=None, runtime_s=perf_counter() - start)
    active = response > 0
    power = min(discharge_limit_mw, float(np.min(margin[active] / response[active])))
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


def firm_service_scenarios(scenarios: Sequence[dict]) -> dict:
    """Find one constant AC MW commitment feasible in every declared scenario.

    Each of 1..128 mappings contains arguments for :func:`firm_service_power`.
    Hours and service flags must be identical: a common service obligation is
    required. Physical parameters, initial inventory and terminal floors may vary.
    No probabilities, scenario selection after observing outcomes, or recourse.

    Feasible power sets are intervals [0, P_i] because there is no charging and
    all losses are nonnegative. Their intersection is [0, min(P_i)]. This exact
    finite-scenario robust solution does not guarantee unlisted conditions. All
    scenarios are validated, including those after an infeasible one. Runtime is
    O(sum(interval counts)); audits report delivery at the common commitment.
    """
    if not 1 <= len(scenarios) <= 128:
        raise ValueError("Need 1..128 scenarios")
    start = perf_counter()
    results = [firm_service_power(**s) for s in scenarios]
    first = scenarios[0]
    if any(
        tuple(s["hours"]) != tuple(first["hours"])
        or tuple(s["service"]) != tuple(first["service"])
        for s in scenarios
    ):
        raise ValueError("Scenarios must share elapsed hours and service flags")
    failed = [i for i, r in enumerate(results) if r["status"] != "optimal"]
    if failed:
        return dict(
            status="infeasible",
            firm_ac_mw=None,
            failed_scenarios=failed,
            scenario_results=results,
            runtime_s=perf_counter() - start,
        )
    binding = min(range(len(results)), key=lambda i: results[i]["firm_ac_mw"])
    power = results[binding]["firm_ac_mw"]
    common = [firm_service_power(**dict(s, discharge_limit_mw=power)) for s in scenarios]
    if any(
        r["status"] != "optimal" or not np.isclose(r["firm_ac_mw"], power, atol=1e-9, rtol=1e-9)
        for r in common
    ):
        raise RuntimeError("Common commitment audit failed")
    return dict(
        status="optimal",
        firm_ac_mw=power,
        binding_scenario=binding,
        scenario_results=results,
        common_commitment_audits=common,
        runtime_s=perf_counter() - start,
    )
