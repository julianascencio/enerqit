"""Discrete charging commitment study through the existing QML Engineer."""
import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

import numpy as np

from enerqit.benchmarking import environment
from enerqit.common_recharge import plan_common_recharge


def run_charge_steps_study() -> dict:
    """Run registered tools offline with scripted planning, without dispatch."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_steps_20261216.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        constrained=plan_common_recharge(**a)
        free=plan_common_recharge(**dict(a,charge_step_limit_mw=None))
        violation=float(np.max(np.abs(np.diff([0,*free['charge_mw']]))-np.array(a['charge_step_limit_mw'])))
        return dict(constrained=constrained,unconstrained=free,unconstrained_step_violation_mw=violation,
                    analytic_cost_eur=55.,gap_eur=constrained['cost_eur']-55,
                    infeasible=plan_common_recharge(**dict(a,charge_step_limit_mw=[.49]*3)),
                    economics='EUR45 additional modeled purchase to satisfy discrete charging limits; not revenue or realized savings.',
                    methods='Classical sparse LP and independent polygon-vertex reference; no quantum-inspired/hybrid execution.')

    def sensitivity(_):
        def compact(r):
            return {k:r[k] for k in ('status','cost_eur','variables','runtime_s') if k in r}
        return dict(step={str(v):compact(plan_common_recharge(**dict(a,charge_step_limit_mw=[v]*3))) for v in (0,.49,.5,.75,1,2)},
                    scaling={str(m):compact(plan_common_recharge(**dict(a,paths_mw=[[0,0,1]]*m))) for m in (1,8,64)},
                    limits='Duplicate paths for scaling only; one timing each, no general speed claim.')
    r=run_quantum_research_study(dict(objective='Commit recharge with discrete charging setpoint limits',classification='synthetic'),
         dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
              prepare_handoff=lambda _:dict(next_action='Obtain actual controller transition limits, verify time semantics and test continuous net-power response separately.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),agent_commit=data['agent_commit'],test_seeds=list(range(8)),agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    p=Path('results/charge-steps.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_charge_steps_study(),indent=2,allow_nan=False)+'\n')
    print(p)
