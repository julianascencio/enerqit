"""Finite retention-scenario study through the existing generic QML Engineer."""
import hashlib
import importlib.metadata
import json
import math
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.common_recharge import plan_common_recharge
from enerqit.standby import audit_standby_activation
from enerqit.storage_envelope import ActivationWindow


def run_loss_paths_study() -> dict:
    """Run four registered tools with scripted planning; offline, no QPU or LLM."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/loss_paths_20261215.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        robust=plan_common_recharge(**a)
        nominal=plan_common_recharge(**dict(a,loss_rate_paths_per_hour=[[0,0]]*2))
        signed=[-nominal['charge_mw'][0],1]
        audit=audit_standby_activation(ActivationWindow(signed,signed,[1,1],2,1,1.5,1,1),signed,0,[0,0],[.1,.1])
        return dict(robust=robust,nominal=nominal,nominal_high_aux_audit=audit,
                    analytic_cost_eur=40*math.exp(.1),gap_eur=robust['cost_eur']-40*math.exp(.1),
                    tight_capacity=plan_common_recharge(**dict(a,capacity_dc_mwh=1.08)),
                    economics='Additional modeled purchase buys declared-path feasibility, not expected cost or realized saving.',
                    solver_class='Classical sparse continuous LP; no quantum-inspired/hybrid execution')

    def sensitivity(_):
        def compact(r):
            return {k:r[k] for k in ('status','cost_eur','variables','runtime_s') if k in r}
        return dict(capacity={str(c):compact(plan_common_recharge(**dict(a,capacity_dc_mwh=c))) for c in (1,1.08,1.11,1.5,2)},
                    high_rate={str(v):compact(plan_common_recharge(**dict(a,loss_rate_paths_per_hour=[[0,0],[v,v]]))) for v in (0,.05,.1,.2)},
                    scaling={str(m):compact(plan_common_recharge(**dict(a,paths_mw=[[0,1]]*m,loss_rate_paths_per_hour=[[.1*j/(m-1)]*2 for j in range(m)]))) for m in (2,8,64)},
                    limits='Declared finite alternatives, not statistical confidence or unseen-path coverage.')
    r=run_quantum_research_study(dict(objective='Commit recharge against paired service and retention scenarios',classification='synthetic'),
         dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
              prepare_handoff=lambda _:dict(quantum_used=False,hybrid_used=False,next_action='Calibrate retention and DC auxiliaries and approve joint scenarios, charging rights and commitment timing.',limits='No adaptive recourse, probabilistic calibration, thermal dynamics or operational authority.')))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),agent_commit=data['agent_commit'],test_seeds=list(range(8)),agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    p=Path('results/loss-paths.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_loss_paths_study(),indent=2,allow_nan=False)+'\n')
    print(p)
