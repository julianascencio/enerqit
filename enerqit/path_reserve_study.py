"""Actual registered QML Engineer study of complete reserve paths."""
import hashlib
import importlib.metadata
import json
from dataclasses import replace
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.path_reserve import path_energy_envelope, path_lp_reference
from enerqit.storage_envelope import ActivationWindow, initial_energy_envelope, replay_activation


def run_path_reserve_study() -> dict:
    """Run four bounded tools; default scripted planner, no dispatch authority."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw = files('enerqit').joinpath('data/path_reserve_20261130.json').read_bytes()
    data = json.loads(raw)
    case = ActivationWindow(**data['inputs'])
    paths = data['paths_mw']

    def benchmark(_):
        finite = path_energy_envelope(case, paths)
        box = initial_energy_envelope(case)
        lp = path_lp_reference(case, paths)
        initial = finite['initial_lower_dc_mwh']
        return dict(finite_paths=finite, cartesian_box=box, classical_lp=lp,
                    lp_gap_mwh=abs(initial-lp['initial_lower_dc_mwh']),
                    declared_replays=[replay_activation(case, p, initial) for p in paths],
                    omitted_path_replay=replay_activation(case, data['omitted_stress_path_mw'], initial),
                    conditional_capacity_cost_difference_eur=(box['required_capacity_dc_mwh']-finite['required_capacity_dc_mwh'])*data['assumed_capacity_eur_per_dc_mwh'],
                    economic_limit='Different service guarantees; not like-for-like savings or procurement advice')

    def sensitivity(_):
        return dict(added_missing_path=path_energy_envelope(case, paths+[data['omitted_stress_path_mw']]),
                    efficiencies={str(e): path_energy_envelope(replace(case, discharge_efficiency=e), paths) for e in (.8,.9,1)},
                    capacities={str(c): path_energy_envelope(replace(case, capacity_dc_mwh=c), paths) for c in (1,1.5,2.5)},
                    scaling={str(n):path_energy_envelope(ActivationWindow([0]*n,[1]*n,[1/n]*n,1,1,2),[[0]*n,[1]*n]) for n in (2,24,168,8760)},
                    uncertainty='Finite deterministic scenarios, not statistical coverage or calibrated correlation')

    r = run_quantum_research_study(dict(objective='Compare complete service paths with Cartesian reserve bounds', classification='synthetic'),
        dict(inspect_evidence=lambda _:data, benchmark_methods=benchmark, assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(quantum_used=False,next_action='Validate admissible complete paths with operator; retain missing-path stress test',limits='No unseen-path, standby, ramp, thermal or probability guarantee')))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__ == '__main__':
    p = Path('results/path-reserve.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_path_reserve_study(),indent=2,allow_nan=False)+'\n')
    print(p)
