"""Offline discharge power-limit study through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.discharge_survival import discharge_survival


def run_discharge_limits_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/discharge_limits_20261224.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        return dict(unlimited=discharge_survival(**a),limited=discharge_survival(**a,discharge_limit_ac_mw=[.4]),
            combined=discharge_survival(**dict(a,hours=[2],initial_usable_dc_mwh=.5),discharge_limit_ac_mw=[.5]),
            methods='Classical physical integration; no quantum-inspired or hybrid execution',
            economics='Separate power and energy shortfalls before sizing a service; no tariff or realized revenue estimated')

    def sensitivity(_):
        return dict(power_limit={str(v):discharge_survival(**a,discharge_limit_ac_mw=[v]) for v in (0,.25,.5,1)},
            scaling={str(n):discharge_survival(**dict(a,discharge_ac_mw=[0]*n,hours=[1]*n,auxiliary_dc_mw=[0]*n,loss_rate_per_hour=[0]*n),discharge_limit_ac_mw=[1]*n)['runtime_s'] for n in (1,64,4096)})

    r=run_quantum_research_study(
        dict(objective='Separate battery output-power and exhaustion shortfalls for design screening',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/discharge-limits.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_discharge_limits_study(),indent=2,allow_nan=False)+'\n')
    print(path)
