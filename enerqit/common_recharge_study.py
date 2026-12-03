"""Bounded QML Engineer study of recharge without future path knowledge."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.common_recharge import plan_common_recharge


def run_common_recharge_study() -> dict:
    """Execute the existing role through four registered local research tools."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/common_recharge_20261203.json").read_bytes()
    data = json.loads(raw)
    a, paths = data["inputs"], data["paths_mw"]

    def sensitivity(_):
        return dict(
            capacities={
                str(c): plan_common_recharge(paths, **dict(a, capacity_dc_mwh=c))
                for c in (1, 2, 3)
            },
            scaling={
                str(n): plan_common_recharge(
                    [[0] * (n - 1) + [1]] * 2,
                    [1] * (n - 1) + [0],
                    [1] * n,
                    [1] * n,
                    capacity_dc_mwh=2,
                    initial_dc_mwh=0,
                    discharge_limit_mw=1,
                )
                for n in (4, 24, 168)
            },
            uncertainty="Declared finite paths only; no probabilities or empirical coverage",
        )

    r = run_quantum_research_study(
        dict(
            objective="Find one open-loop recharge schedule before path revelation",
            classification="synthetic",
        ),
        dict(
            inspect_evidence=lambda _: data,
            benchmark_methods=lambda _: plan_common_recharge(paths, **a),
            assess_sensitivity=sensitivity,
            prepare_handoff=lambda _: dict(
                quantum_used=False,
                next_action="Obtain operator-approved paths and charging commitments",
                limits="No adaptive recourse, auxiliary losses, thermal dynamics or operational authority",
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
    p = Path("results/common-recharge.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_common_recharge_study(), indent=2, allow_nan=False) + "\n")
    print(p)
