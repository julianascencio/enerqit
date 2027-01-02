"""Offline continuous charging ramp audit through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.charge_windows import audit_charge_bias


def run_charge_bias_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_bias_20270101.json').read_bytes()
    data=json.loads(raw)
    def benchmark(_):
        return dict(bias=audit_charge_bias(data['samples'],data['hours'],data['caps'],[],data['rate'],data['bias_lower'],data['bias_upper']),
            methods='Classical monotonic common-bias and slew envelopes',
            economics='Calibration uncertainty changes screening; no actual penalty or revenue')

    def sensitivity(_):
        return {str(width):audit_charge_bias(data['samples'],[1],[1],[],1.2,-width,width)
                for width in (0,.05,.1,.2)}

    r=run_quantum_research_study(
        dict(objective='Bound charging excursions with a common calibration bias and slew limit',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Obtain licensed synchronized power samples and validate their accuracy plus continuous slew bounds; retain SOC, thermal, commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/charge-bias.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_charge_bias_study(),indent=2,allow_nan=False)+'\n')
    print(path)
