"""Offline continuous charging ramp audit through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.charge_windows import audit_charge_envelope, audit_charge_ramps


def run_charge_envelope_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_envelope_20261229.json').read_bytes()
    data=json.loads(raw)
    def benchmark(_):
        return dict(nominal=audit_charge_ramps([0,1],data['hours'],data['caps'],[]),
            envelope=audit_charge_envelope(data['lower'],data['upper'],data['hours'],data['caps'],[]),
            economics='Uncertain excess is not a penalty or realized revenue estimate',
            methods='Classical monotone envelope integration; no quantum or hybrid execution')

    def sensitivity(_):
        return {str(width):audit_charge_envelope([0,1-width],[0,1+width],[1],[1],[])
                for width in (0,.1,.2,.4)}

    r=run_quantum_research_study(
        dict(objective='Bound charging excess under declared pointwise power uncertainty',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/charge-envelope.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_charge_envelope_study(),indent=2,allow_nan=False)+'\n')
    print(path)
