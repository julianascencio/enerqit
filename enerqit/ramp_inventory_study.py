"""Offline continuous inventory audit using the registered QML Engineer tools."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

import numpy as np

from enerqit.benchmarking import environment
from enerqit.ramp_inventory import audit_ramp_inventory


def run_ramp_inventory_study() -> dict:
    """Run bounded synthetic benchmarks through the existing scripted role."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw = files('enerqit').joinpath('data/ramp_inventory_20261217.json').read_bytes()
    data = json.loads(raw)
    a = data['inputs']

    def benchmark(_):
        floor = audit_ramp_inventory(**a)
        overflow = audit_ramp_inventory(**dict(a, net_dc_mw=[1, -1], initial_dc_mwh=.9))
        return dict(floor=floor, overflow=overflow, hand_reference_minimum_dc_mwh=-.15,
                    minimum_error_dc_mwh=floor['minimum_dc_mwh'][0]+.15,
                    methods='Classical analytic propagation and bounded root finding; endpoint-only ablation. No quantum-inspired, hybrid, circuit or QPU run.',
                    economics='The proposed trajectory fails its energy floor by 0.15 DC MWh. Reassess flexibility before commitment; no tariffs, realized savings or revenue modeled.')

    def sensitivity(_):
        def compact(r):
            return {k: r[k] for k in ('feasible', 'endpoint_feasible', 'lower_violation_dc_mwh', 'runtime_s')}
        return dict(amplitude_mw={str(v): compact(audit_ramp_inventory(**dict(a, net_dc_mw=[-v, v]))) for v in (.2, .4, 1, 2)},
                    loss_per_hour={str(v): compact(audit_ramp_inventory(**dict(a, loss_rate_per_hour=[v]))) for v in (0, 1e-7, .1, 1)},
                    duration_hours={str(v): compact(audit_ramp_inventory(**dict(a, hours=[v]))) for v in (.25, .4, 1, 2)},
                    scaling={str(n): compact(audit_ramp_inventory(np.zeros(n+1), np.ones(n), initial_dc_mwh=.1, capacity_dc_mwh=1)) for n in (1, 64, 4096)},
                    limits='Scaling uses constant zero forcing, one timing per size. Not a performance distribution or empirical uncertainty estimate.')

    r = run_quantum_research_study(dict(objective='Audit continuous battery inventory before a flexibility commitment', classification='synthetic'),
        dict(inspect_evidence=lambda _: data, benchmark_methods=benchmark, assess_sensitivity=sensitivity,
             prepare_handoff=lambda _: dict(next_action='Obtain timestamped net DC boundary power, losses, reserve and usable capacity; validate interpolation against high-rate measurements and controller behavior.', execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(), environment=environment(),
             agent_commit=data['agent_commit'], test_seeds=list(range(4)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__ == '__main__':
    p = Path('results/ramp-inventory.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_ramp_inventory_study(), indent=2, allow_nan=False)+'\n')
    print(p)
