"""Offline study of one loss-aware charging commitment across service paths."""
import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

import numpy as np

from enerqit.benchmarking import environment
from enerqit.common_recharge import plan_common_recharge
from enerqit.standby import audit_standby_activation
from enerqit.storage_envelope import ActivationWindow


def run_common_loss_study(*, include_scaling: bool = True) -> dict:
    """Run the generic QML Engineer's four registered tools with scripted planning.

    Numerical inputs are authored stress scenarios. No network, LLM or QPU call.
    Analytic reference is fixture-specific; no probability or adaptive recourse.
    """
    from energy_agents.quantum_ml import run_quantum_research_study

    raw=files('enerqit').joinpath('data/common_loss_20261212.json').read_bytes()
    data=json.loads(raw)
    a, paths=data['inputs'],data['paths_mw']

    def benchmark(_):
        aware=plan_common_recharge(paths,**a)
        unaware=plan_common_recharge(paths,**dict(a,loss_rate_per_hour=[0]*4,auxiliary_dc_mw=[0]*4))
        audits=[]
        for row in paths:
            signed=np.array(row)-unaware['charge_mw']
            window=ActivationWindow(signed,signed,a['hours'],3,2,3,.9,.9)
            audits.append(audit_standby_activation(window,signed,0,a['auxiliary_dc_mw'],
                                                   a['loss_rate_per_hour'],reserved_dc_mwh=.2))
        # Independent hand elimination: A's slot-2 floor and B's terminal floor bind.
        decay=np.exp(-.02)
        phi=-np.expm1(-.02)/.02
        b=.01+.02*.2
        q0=(b*(1+decay)+1/.9)/(decay*.9)
        q2=(.1-decay**2*phi/.9+phi*(2/.9+b*(1+decay)))/(decay*phi*.9)
        reference=float(10*q0+q2)
        return dict(common=aware,unaware=unaware,unaware_audits=audits,
                    analytic_cost_eur=reference,analytic_gap_eur=aware['cost_eur']-reference,
                    analytic_charge_mw=[float(q0),0,float(q2),0],
                    cost_above_each_oracle_eur=[aware['cost_eur']-x['cost_eur'] for x in aware['individual']],
                    solver_class='Classical sparse continuous LP; no quantum-inspired or hybrid algorithm',
                    economics='Same purchase commitment for every declared path. Oracle costs require future path knowledge. No probabilities, expected saving, revenue or realized cash benefit.')

    def sensitivity(_):
        result=dict(capacity_dc_mwh={str(v):plan_common_recharge(paths,**dict(a,capacity_dc_mwh=v))
                                    for v in (1,2,2.4,2.5,3)},
                    loss_rate_per_hour={str(v):plan_common_recharge(paths,**dict(a,loss_rate_per_hour=[v]*4))
                                        for v in (0,.001,.01,.02,.05)},
                    auxiliary_dc_mw={str(v):plan_common_recharge(paths,**dict(a,auxiliary_dc_mw=[v]*4))
                                     for v in (0,.01,.05)},
                    limits='Parameter sensitivity, not empirical coverage. All paths share known rates and auxiliaries.')
        if include_scaling:
            result['scaling']={}
            for m,n in ((2,4),(4,24),(8,168),(16,256)):
                rows=[[0]*(n-1)+[.1+.01*j] for j in range(m)]
                r=plan_common_recharge(rows,[1]*(n-1)+[0],[1]*n,[1]*n,
                    capacity_dc_mwh=3,initial_dc_mwh=.1,discharge_limit_mw=1,
                    auxiliary_dc_mw=[.001]*n,loss_rate_per_hour=[.001]*n,reserved_dc_mwh=.1)
                result['scaling'][f'{m}x{n}']={k:r[k] for k in ('status','cost_eur','runtime_s','variables')}
        return result

    r=run_quantum_research_study(
        dict(objective='Commit one loss-aware recharge vector before service path revelation',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(quantum_used=False,hybrid_used=False,
                 next_action='Obtain operator-approved paths, commitment timing, import rights and measured auxiliary/loss profiles.',
                 limits='Finite-set open-loop guarantee only. No path probabilities, adaptive recourse, hydro head, thermal/ramp/current constraints, accreditation or operational authority.')))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             independent_test_seeds=list(range(12)),agent_commit=data['agent_commit'],
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    p=Path('results/common-loss.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_common_loss_study(),indent=2,allow_nan=False)+'\n')
    print(p)
