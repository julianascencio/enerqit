"""Offline bounded QML Engineer study of standby reserve readiness."""

import hashlib
import importlib.metadata
import json
from dataclasses import replace
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.standby import audit_standby_activation, standby_energy_envelope, standby_lp_reference
from enerqit.storage_envelope import ActivationWindow, initial_energy_envelope


def run_standby_study() -> dict:
    """Execute the four registered role tools; no credentials or plant control."""
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files("enerqit").joinpath("data/standby_20261129.json").read_bytes()
    data = json.loads(raw)
    fields = ActivationWindow.__dataclass_fields__
    case = ActivationWindow(**{k: data[k] for k in fields})
    aux, rate = data["auxiliary_dc_mw"], data["loss_rate_per_hour"]
    options = {k: data[k] for k in ("reserved_dc_mwh", "terminal_usable_dc_mwh")}

    def benchmark(_):
        nominal = initial_energy_envelope(case)
        robust = standby_energy_envelope(case, aux, rate, **options)
        lp = standby_lp_reference(case, aux, rate, **options)
        lower = nominal["initial_lower_dc_mwh"]
        required = robust["initial_lower_dc_mwh"]
        return dict(
            nominal=nominal, with_standby=robust, classical_lp=lp,
            lp_lower_gap_dc_mwh=abs(robust["initial_lower_dc_mwh"]-lp["initial_lower_dc_mwh"]),
            nominal_request_audit=audit_standby_activation(
                case, case.upper_mw, lower, aux, rate, reserved_dc_mwh=options["reserved_dc_mwh"]),
            prepared_request_audit=audit_standby_activation(
                case, case.upper_mw, required, aux, rate, reserved_dc_mwh=options["reserved_dc_mwh"]),
            additional_initial_dc_mwh=required-lower,
            additional_preparation_ac_mwh=(required-lower)/case.charge_efficiency,
            additional_preparation_cost_eur=(required-lower)/case.charge_efficiency*data["preparation_eur_mwh"],
            cost_boundary="Earlier preparation with no losses, unconstrained permission/time; not realized savings",
        )

    def sensitivity(_):
        rows = []
        for auxiliary in (0, 0.01, 0.02, 0.05):
            for loss in (0, 0.001, 0.005):
                rows.append(dict(auxiliary_dc_mw=auxiliary, loss_rate_per_hour=loss,
                                 result=standby_energy_envelope(case, [auxiliary]*2, [loss]*2, **options)))
        scaling = {}
        for n in (2, 24, 168, 8760):
            c = ActivationWindow([0]*n, [0]*n, [1]*n, 1, 1, 2)
            scaling[str(n)] = standby_energy_envelope(c, [0]*n, [0.00001]*n)
        return dict(parameter_grid=rows, scaling=scaling,
                    waiting_hours={str(h): standby_energy_envelope(replace(case, hours=(h, 1)), aux, rate, **options) for h in (1, 10, 24, 48)},
                    terminal_targets={str(t): standby_energy_envelope(case, aux, rate, reserved_dc_mwh=options["reserved_dc_mwh"], terminal_usable_dc_mwh=t) for t in (0, .25, .5, 1)},
                    interpretation="Engineering stress ranges, not confidence intervals; single timings")

    result = run_quantum_research_study(
        dict(objective="Find reserve preparation energy including standby losses", classification="synthetic"),
        dict(inspect_evidence=lambda _: data, benchmark_methods=benchmark,
             assess_sensitivity=sensitivity,
             prepare_handoff=lambda _: dict(
                 quantum_used=False, next_action="Measure DC auxiliary draw, total inventory and standing loss before asset use",
                 limits="Cartesian request bounds; fixed efficiencies and auxiliaries; no temperature, ramp, degradation or settlement model")),
    )
    if not result["success"]:
        raise RuntimeError(result["trace"])
    result.update(fixture_sha256=hashlib.sha256(raw).hexdigest(), environment=environment(),
                  test_seeds=list(range(8)),
                  agent_install=json.loads(importlib.metadata.distribution("energy-agents").read_text("direct_url.json") or "{}"))
    return result


if __name__ == "__main__":
    p = Path("results/standby.json")
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_standby_study(), indent=2, allow_nan=False) + "\n")
    print(p)
