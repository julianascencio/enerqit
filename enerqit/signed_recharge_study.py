"""Bounded QML Engineer study of signed purchase prices and terminal accounting."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.recharge import plan_recharge


def run_signed_recharge_study() -> dict:
    """Execute four registered tools under the existing generic research role."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/signed_recharge_20261205.json").read_bytes()
    data = json.loads(raw)
    a = data["inputs"]

    def benchmark(_):
        return dict(
            surplus_allowed=plan_recharge(**a, allow_negative_prices=True),
            exact_terminal=plan_recharge(**a, allow_negative_prices=True, terminal_max_dc_mwh=0),
            clipped_prices=plan_recharge(
                **dict(a, price_eur_mwh=[0, 10, 10]), terminal_max_dc_mwh=0
            ),
        )

    def compact(r):
        return {
            k: r[k]
            for k in ("status", "cost_eur", "purchase_ac_mwh", "variables", "runtime_s")
            if k in r
        }

    def sensitivity(_):
        return dict(
            prices={
                str(p): compact(
                    plan_recharge(
                        **dict(a, price_eur_mwh=[p, 10, 10]),
                        allow_negative_prices=True,
                        terminal_max_dc_mwh=0,
                    )
                )
                for p in (-20, -5, 0, 5)
            },
            scaling={
                str(n): compact(
                    plan_recharge(
                        [0] * (n - 1) + [1],
                        [2] * (n - 1) + [0],
                        [1] * n,
                        [-1] * n,
                        capacity_dc_mwh=2,
                        initial_dc_mwh=0,
                        discharge_limit_mw=1,
                        allow_negative_prices=True,
                        terminal_max_dc_mwh=0,
                    )
                )
                for n in (3, 24, 168, 8760)
            },
            uncertainty="Deterministic assumptions; no forecast confidence or settlement validation",
        )

    r = run_quantum_research_study(
        dict(
            objective="Separate signed purchase credits from terminal surplus effects",
            classification="synthetic",
        ),
        dict(
            inspect_evidence=lambda _: data,
            benchmark_methods=benchmark,
            assess_sensitivity=sensitivity,
            prepare_handoff=lambda _: dict(
                quantum_used=False,
                next_action="Confirm import settlement, tariffs and terminal obligations",
                limits="No PPA valuation, PV origin tracing, degradation or dispatch authority",
            ),
        ),
    )
    if not r["success"]:
        raise RuntimeError(r["trace"])
    r.update(
        fixture_sha256=hashlib.sha256(raw).hexdigest(),
        environment=environment(),
        test_seeds=list(range(8)),
        agent_install=json.loads(
            importlib.metadata.distribution("energy-agents").read_text("direct_url.json") or "{}"
        ),
    )
    return r


if __name__ == "__main__":
    p = Path("results/signed-recharge.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_signed_recharge_study(), indent=2, allow_nan=False) + "\n")
    print(p)
