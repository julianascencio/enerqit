"""Finite paired scenarios for fixed battery discharge requests."""
from collections.abc import Sequence
from dataclasses import dataclass
from time import perf_counter

from enerqit.discharge_survival import discharge_survival


@dataclass(frozen=True)
class DischargeScenario:
    """One joint assumption set; MW/MWh DC unless explicitly AC, rates 1/hour."""

    initial_usable_dc_mwh: float
    discharge_efficiency: float
    auxiliary_dc_mw: Sequence[float]
    loss_rate_per_hour: Sequence[float]
    discharge_limit_ac_mw: Sequence[float]
    reserved_dc_mwh: float = 0


def audit_discharge_scenarios(
    discharge_ac_mw: Sequence[float], hours: Sequence[float],
    scenarios: Sequence[DischargeScenario],
) -> dict:
    """Score the same prescribed AC request under 1..64 joint scenarios.

    Consecutive elapsed UTC hours and all physical bounds follow
    discharge_survival. At most 16384 scenario-interval pairs are accepted.
    Each row preserves its initial inventory, efficiency, auxiliaries, loss,
    reserve and output-limit trajectory. No cross-row or cross-time mixing.
    Returns every physical result and the first input index attaining maximum
    total unserved AC MWh (deterministic ties). No probabilities, expected loss,
    unsampled uncertainty guarantee or adaptive optimization are implied.
    Complexity and returned trajectory storage are O(scenarios * intervals).
    Exhaustion is latched separately within each scenario; no recharge/restart.
    """
    start=perf_counter()
    if not 1<=len(scenarios)<=64 or len(scenarios)*len(hours)>16384:
        raise ValueError('Require 1..64 scenarios and <=16384 scenario-interval pairs')
    if any(not isinstance(s,DischargeScenario) for s in scenarios):
        raise ValueError('Each scenario must be a DischargeScenario')
    results=[discharge_survival(discharge_ac_mw,hours,
        initial_usable_dc_mwh=s.initial_usable_dc_mwh,
        discharge_efficiency=s.discharge_efficiency,
        auxiliary_dc_mw=s.auxiliary_dc_mw,loss_rate_per_hour=s.loss_rate_per_hour,
        discharge_limit_ac_mw=s.discharge_limit_ac_mw,reserved_dc_mwh=s.reserved_dc_mwh)
        for s in scenarios]
    worst=max(range(len(results)),key=lambda i:results[i]['total_unserved_ac_mwh'])
    return dict(scenarios=results,worst_scenario_index=worst,
        worst_unserved_ac_mwh=results[worst]['total_unserved_ac_mwh'],
        runtime_s=perf_counter()-start)
