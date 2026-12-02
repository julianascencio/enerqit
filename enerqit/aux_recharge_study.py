"""Bounded QML Engineer integration for auxiliary-aware recharge."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.recharge import plan_recharge
from enerqit.standby import audit_standby_activation
from enerqit.storage_envelope import ActivationWindow


def run_aux_recharge_study() -> dict:
    """Execute four existing registered tools; synthetic offline scenario."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/aux_recharge_20261202.json").read_bytes()
    data = json.loads(raw)
    a, aux = data["inputs"], data["auxiliary_dc_mw"]

    def benchmark(_):
        nominal = plan_recharge(**a)
        aware = plan_recharge(**a, auxiliary_dc_mw=aux)
        signed = [d - q for d, q in zip(a["discharge_mw"], nominal["charge_mw"])]
        window = ActivationWindow(signed, signed, a["hours"], 1, 1, a["capacity_dc_mwh"], 0.9, 0.9)
        return dict(
            nominal=nominal,
            auxiliary_aware=aware,
            nominal_under_auxiliary=audit_standby_activation(
                window, signed, a["initial_dc_mwh"], aux, [0] * 3
            ),
            late_only=plan_recharge(**dict(a, charge_limit_mw=[0, 2, 0]), auxiliary_dc_mw=aux),
            incremental_purchase_cost_eur=aware["cost_eur"] - nominal["cost_eur"],
            economics="Scenario purchase expense, not revenue/savings; known services/prices and import permission",
        )

    def sensitivity(_):
        return dict(
            auxiliary={
                str(q): plan_recharge(**a, auxiliary_dc_mw=[q] * 3) for q in (0, 0.025, 0.05, 0.1)
            },
            capacity={
                str(c): plan_recharge(**dict(a, capacity_dc_mwh=c), auxiliary_dc_mw=aux)
                for c in (1, 1.2, 2)
            },
            scaling={
                str(n): {
                    k: v
                    for k, v in plan_recharge(
                        **dict(
                            a,
                            discharge_mw=[0, 0, 1] * (n // 3),
                            charge_limit_mw=[1, 1, 0] * (n // 3),
                            hours=[1] * n,
                            price_eur_mwh=[10, 100, 100] * (n // 3),
                        ),
                        auxiliary_dc_mw=[0.05] * n,
                    ).items()
                    if k in ("status", "cost_eur", "runtime_s", "variables")
                }
                for n in (3, 24, 168, 8760)
            },
        )

    r = run_quantum_research_study(
        dict(
            objective="Fund DC auxiliary consumption in mandatory-service recharge",
            classification="synthetic",
        ),
        dict(
            inspect_evidence=lambda _: data,
            benchmark_methods=benchmark,
            assess_sensitivity=sensitivity,
            prepare_handoff=lambda _: dict(
                quantum_used=False,
                next_action="Measure DC auxiliaries and confirm import permissions before pilot",
                limits="No proportional self-discharge, thermal/ramp/current limits or future uncertainty",
            ),
        ),
    )
    if not r["success"]:
        raise RuntimeError(r["trace"])
    r.update(
        fixture_sha256=hashlib.sha256(raw).hexdigest(),
        environment=environment(),
        test_seeds=list(range(6)),
        agent_install=json.loads(
            importlib.metadata.distribution("energy-agents").read_text("direct_url.json") or "{}"
        ),
    )
    return r


if __name__ == "__main__":
    p = Path("results/aux-recharge.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_aux_recharge_study(), indent=2, allow_nan=False) + "\n")
    print(p)
