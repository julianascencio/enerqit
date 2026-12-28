"""Offline discharge power-limit study through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.discharge_scenarios import DischargeScenario, audit_discharge_scenarios


def run_discharge_scenarios_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/discharge_scenarios_20261225.json').read_bytes()
    data=json.loads(raw)
    rows=[DischargeScenario(**v) for v in data['scenarios']]
    def run(items):
        return audit_discharge_scenarios(data['request_ac_mw'],data['hours'],items)

    def benchmark(_):
        return dict(nominal=run(rows[:1]),paired=run(rows),
            methods='Classical finite scenario enumeration; no quantum-inspired or hybrid execution',
            economics='Screen joint design assumptions before procurement; no realized savings')

    def sensitivity(_):
        return dict(leave_one_out={str(i):run(rows[:i]+rows[i+1:]) for i in range(len(rows))},
            scaling={str(n):run([rows[0]]*n)['runtime_s'] for n in (1,16,64)})

    r=run_quantum_research_study(
        dict(objective='Audit paired battery design scenarios without assuming probabilities',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/discharge-scenarios.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_discharge_scenarios_study(),indent=2,allow_nan=False)+'\n')
    print(path)
