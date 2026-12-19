"""Offline continuous inventory audit using the registered QML Engineer tools."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.ac_ramp import audit_ac_ramp
from enerqit.benchmarking import environment
from enerqit.efficiency_box import audit_efficiency_box


def run_efficiency_box_study() -> dict:
    """Run bounded synthetic benchmarks through the existing scripted role."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw = files('enerqit').joinpath('data/efficiency_box_20261219.json').read_bytes()
    data = json.loads(raw)
    a = data['inputs']

    def benchmark(_):
        nominal = audit_ac_ramp(**a,charge_efficiency=.9,discharge_efficiency=.9)
        envelope = audit_efficiency_box(**a,charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
        overflow = audit_efficiency_box(**dict(a,net_ac_mw=[1,1],initial_dc_mwh=.1),charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
        return dict(nominal=nominal,envelope=envelope,overflow=overflow,
                    methods='Two classical corner audits; no quantum-inspired or hybrid execution',
                    economics='Nominal feasibility is insufficient for the declared efficiency box; no realized revenue estimate')

    def sensitivity(_):
        return dict(lower_efficiency={str(v):audit_efficiency_box(**a,charge_efficiency_bounds=[v,1],discharge_efficiency_bounds=[v,1]) for v in (.7,.8,.85,.9,1)},
                    scaling={str(n):audit_efficiency_box([0]*(n+1),[1]*n,initial_dc_mwh=.3,capacity_dc_mwh=1,charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])['runtime_s'] for n in (1,64,2048)})

    r = run_quantum_research_study(dict(objective='Audit continuous battery inventory before a flexibility commitment', classification='synthetic'),
        dict(inspect_evidence=lambda _: data, benchmark_methods=benchmark, assess_sensitivity=sensitivity,
             prepare_handoff=lambda _: dict(next_action='Obtain timestamped net DC boundary power, losses, reserve and usable capacity; validate interpolation against high-rate measurements and controller behavior.', execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(), environment=environment(),
             agent_commit=data['agent_commit'], test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__ == '__main__':
    p = Path('results/efficiency-box.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_efficiency_box_study(), indent=2, allow_nan=False)+'\n')
    print(p)
