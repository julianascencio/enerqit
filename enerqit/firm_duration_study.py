"""Offline QML Engineer firm-duration screening study."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.firm_duration import firm_service_power, firm_service_scenarios


def run_firm_duration_study() -> dict:
    """Run four bounded registered tools through the existing scripted planner."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/firm_duration_20261206.json").read_bytes()
    data = json.loads(raw)
    a = data["inputs"]

    def benchmark(_):
        return dict(
            physical=firm_service_power(**a),
            exact_terminal_regression=firm_service_power(**data["numerical_regression"]),
            robust=firm_service_scenarios(data["uncertainty_scenarios"]),
            lossless=firm_service_power(
                **dict(a, auxiliary_dc_mw=[0, 0], loss_rate_per_hour=[0, 0])
            ),
            nameplate_ratio_mw=a["capacity_dc_mwh"] / a["hours"][-1],
        )

    def sensitivity(_):
        return {
            str(wait): firm_service_power(**dict(a, hours=[wait, 8])) for wait in (1, 24, 48, 168)
        }

    r = run_quantum_research_study(
        dict(objective="Screen firm constant power after waiting", classification="synthetic"),
        dict(
            inspect_evidence=lambda _: data,
            benchmark_methods=benchmark,
            assess_sensitivity=sensitivity,
            prepare_handoff=lambda _: dict(
                quantum_used=False,
                next_action="Measure auxiliary loads, usable inventory and standing loss before bids",
                limits="No actual project calibration, accreditation or revenue prediction",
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
    p = Path("results/firm-duration.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_firm_duration_study(), indent=2, allow_nan=False) + "\n")
    print(p)
