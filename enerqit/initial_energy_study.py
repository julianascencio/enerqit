"""Offline continuous inventory audit using the registered QML Engineer tools."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.efficiency_box import audit_efficiency_box


def run_initial_energy_study() -> dict:
    """Run bounded synthetic benchmarks through the existing scripted role."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw = files('enerqit').joinpath('data/initial_energy_20261220.json').read_bytes()
    data = json.loads(raw)
    a = data['inputs']

    def benchmark(_):
        nominal = audit_efficiency_box(**a,initial_dc_mwh=1)
        joint = audit_efficiency_box(**a,initial_dc_mwh_bounds=[.9,1.1])
        overflow = audit_efficiency_box(**dict(a,net_ac_mw=[.8,.8],capacity_dc_mwh=1.8),initial_dc_mwh_bounds=[.9,1.1])
        return dict(nominal=nominal,joint=joint,overflow=overflow,
                    methods='Two classical corner audits, no quantum-inspired or hybrid execution',
                    economics='A nominal starting-energy assumption misses a 0.1 DC MWh shortfall; no realized revenue estimate')

    def sensitivity(_):
        return dict(half_width={str(v):audit_efficiency_box(**a,initial_dc_mwh_bounds=[1-v,1+v]) for v in (0,.025,.05,.1,.2)},
                    scaling={str(n):audit_efficiency_box(**dict(a,net_ac_mw=[0]*(n+1),hours=[1]*n),initial_dc_mwh_bounds=[.9,1.1])['runtime_s'] for n in (1,64,2048)})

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
    p = Path('results/initial-energy.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_initial_energy_study(), indent=2, allow_nan=False)+'\n')
    print(p)
