"""Offline continuous inventory audit using the registered QML Engineer tools."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.ac_ramp import audit_ac_ramp
from enerqit.benchmarking import environment
from enerqit.ramp_inventory import audit_ramp_inventory


def run_ac_ramp_study() -> dict:
    """Run bounded synthetic benchmarks through the existing scripted role."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw = files('enerqit').joinpath('data/ac_ramp_20261218.json').read_bytes()
    data = json.loads(raw)
    a = data['inputs']

    def benchmark(_):
        exact = audit_ac_ramp(**a)
        naive = audit_ramp_inventory(exact['net_dc_mw'][::2], [1], initial_dc_mwh=.4, capacity_dc_mwh=1)
        return dict(sign_split=exact, endpoint_interpolation=naive,
                    terminal_bias_dc_mwh=exact['audit']['boundary_dc_mwh'][-1]-naive['boundary_dc_mwh'][-1],
                    methods='Classical analytic propagation; no quantum-inspired or hybrid execution',
                    economics='Audit conversion before committing flexibility; no price or realized savings modeled')

    def sensitivity(_):
        return {str(eta): audit_ac_ramp(**dict(a,charge_efficiency=eta,discharge_efficiency=eta))
                for eta in (.7,.8,.9,1.)}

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
    p = Path('results/ac-ramp.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_ac_ramp_study(), indent=2, allow_nan=False)+'\n')
    print(p)
