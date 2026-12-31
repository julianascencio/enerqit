"""Offline continuous charging ramp audit through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.charge_windows import audit_charge_slew


def run_charge_slew_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_slew_20261231.json').read_bytes()
    data=json.loads(raw)
    def benchmark(_):
        return dict(slew=audit_charge_slew(data['samples'],data['hours'],data['caps'],[],data['rate']),
            methods='Classical cone envelopes and analytic positive-part integration',
            economics='Unknown between-sample excess is not priced as actual penalty or revenue')

    def sensitivity(_):
        return {str(rate):audit_charge_slew(data['samples'],[1],[1],[],rate)
                for rate in (0,.4,.8,1.2)}

    r=run_quantum_research_study(
        dict(objective='Bound hidden charging excursions using exact samples and a justified slew limit',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Obtain licensed synchronized power samples and validate their accuracy plus continuous slew bounds; retain SOC, thermal, commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/charge-slew.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_charge_slew_study(),indent=2,allow_nan=False)+'\n')
    print(path)
