"""Offline continuous charging ramp audit through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.charge_windows import audit_charge_ramps, audit_charge_windows


def run_charge_ramps_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_ramps_20261228.json').read_bytes()
    data=json.loads(raw)
    def benchmark(_):
        return dict(average=audit_charge_windows([1],data['hours'],data['caps'],[]),
            ramp=audit_charge_ramps(data['boundary_charge_ac_mw'],data['hours'],data['caps'],[]),
            flat=audit_charge_ramps([1,1],data['hours'],data['caps'],[]),
            economics='Same requested AC MWh and flat-price expense can hide different cap violations; no realized revenue or penalty rate',
            methods='Classical analytic positive-part integration; no quantum-inspired or hybrid execution')

    def sensitivity(_):
        return {str(cap):audit_charge_ramps(data['boundary_charge_ac_mw'],data['hours'],[cap],[])
                for cap in (.5,1,1.5,2)}

    r=run_quantum_research_study(
        dict(objective='Audit continuous charging ramps against exact restrictions',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/charge-ramps.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_charge_ramps_study(),indent=2,allow_nan=False)+'\n')
    print(path)
