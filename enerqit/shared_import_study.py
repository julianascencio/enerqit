"""Existing QML Engineer coordinating bounded shared-import research tools."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.shared_import import plan_shared_import


def run_shared_import_study() -> dict:
    """Run actual registered callbacks with the default scripted role planner."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/shared_import_20261204.json").read_bytes()
    data = json.loads(raw)
    a = data["inputs"]

    def sensitivity(_):
        def compact(r):
            return {k: r[k] for k in ("status", "cost_eur", "variables", "runtime_s") if k in r}

        return dict(
            caps={
                str(c): compact(plan_shared_import(**dict(a, site_import_mw=[c, c, 0])))
                for c in (0.4, 1, 2)
            },
            scaling={
                str(m): compact(
                    plan_shared_import(
                        [a["assets"][0]] * m, a["hours"], a["price_eur_mwh"], [m / 2, m / 2, 0]
                    )
                )
                for m in (2, 8, 32)
            },
            uncertainty="Deterministic sensitivity, not probabilistic field reliability",
        )

    r = run_quantum_research_study(
        dict(
            objective="Recharge assets subject to one shared gross import cap",
            classification="synthetic",
        ),
        dict(
            inspect_evidence=lambda _: data,
            benchmark_methods=lambda _: plan_shared_import(**a),
            assess_sensitivity=sensitivity,
            prepare_handoff=lambda _: dict(
                quantum_used=False,
                next_action="Confirm contracted import limits, service obligations and metering boundaries",
                limits="No network/security study, auxiliary losses, degradation or dispatch authority",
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
    p = Path("results/shared-import.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_shared_import_study(), indent=2, allow_nan=False) + "\n")
    print(p)
