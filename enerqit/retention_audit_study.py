"""Offline capacity/SOC readiness study through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.capacity_soc import audit_retention_paths


def run_retention_audit_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/retention_audit_20261222.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        return dict(discharge=audit_retention_paths(**a),
            charge=audit_retention_paths(**dict(a,net_ac_mw=[.1,.1],initial_usable_soc_bounds=[.9,.9])),
            methods='Classical physical audits only; no quantum-inspired or hybrid execution',
            economics='A zero-loss assumption accepts unsupported delivery; no tariff or realized savings modeled')

    def sensitivity(_):
        return dict(loss_rate={str(k):audit_retention_paths(**dict(a,loss_rate_paths_per_hour=[[0],[k]])) for k in (0,.01,.05,.1)},
            scaling={str(n):audit_retention_paths(**dict(a,loss_rate_paths_per_hour=[[0]]*n))['runtime_s'] for n in (1,8,64)})

    r=run_quantum_research_study(
        dict(objective='Audit fixed battery delivery against declared finite retention trajectories',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(5)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/retention-audit.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_retention_audit_study(),indent=2,allow_nan=False)+'\n')
    print(path)
