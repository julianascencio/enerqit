"""Independent two-dimensional vertex references for discrete charge steps."""
from itertools import combinations

import numpy as np
import pytest

from enerqit.common_recharge import plan_common_recharge


def inputs():
    return dict(paths_mw=[[0,0,1]],charge_limit_mw=[2,2,0],hours=[1,1,1],
                price_eur_mwh=[10,100,0],capacity_dc_mwh=2,initial_dc_mwh=0,
                discharge_limit_mw=1,charge_efficiency=1,discharge_efficiency=1)


def test_cost_and_shutdown_boundary():
    assert plan_common_recharge(**inputs())['cost_eur']==pytest.approx(10)
    r=plan_common_recharge(**inputs(),charge_step_limit_mw=[.5]*3)
    assert r['charge_mw']==pytest.approx([.5,.5,0])
    assert r['cost_eur']==pytest.approx(55)
    assert plan_common_recharge(**inputs(),charge_step_limit_mw=[.49]*3)['status']=='infeasible'


@pytest.mark.parametrize('seed',range(8))
def test_vertex_reference(seed):
    rng=np.random.default_rng(seed)
    step=rng.uniform(.25,1.2,3)
    previous=float(rng.uniform(0,.3))
    h=rng.uniform(.8,1.2,3)
    eta=.8
    # Independent 2D feasible polygon in q0,q1; q2=0 by permission.
    A=np.array([[-1,0],[0,-1],[1,0],[0,1],[1,-1],[-1,1],
                [1,0],[-1,0],[0,1],[-eta*h[0],-eta*h[1]],[eta*h[0],eta*h[1]]])
    b=np.array([0,0,2,2,step[1],step[1],previous+step[0],step[0]-previous,
                step[2],-h[2]/.9,2])
    vertices=[]
    for i,j in combinations(range(len(b)),2):
        M=A[[i,j]]
        if abs(np.linalg.det(M))<1e-12:
            continue
        x=np.linalg.solve(M,b[[i,j]])
        if np.all(A@x<=b+1e-9):
            vertices.append(x)
    r=plan_common_recharge(**dict(inputs(),hours=h,charge_efficiency=eta,discharge_efficiency=.9),
                          charge_step_limit_mw=step,previous_charge_mw=previous)
    if not vertices:
        assert r['status']=='infeasible'
    else:
        best=min(float(x@np.array([10*h[0],100*h[1]])) for x in vertices)
        assert r['cost_eur']==pytest.approx(best,abs=1e-8)
        assert max(np.abs(np.diff([previous,*r['charge_mw']]))-step)<1e-8


@pytest.mark.parametrize('step',[[1],[1,-1,1],[1,float('nan'),1],[1,float('inf'),1]])
def test_invalid(step):
    with pytest.raises(ValueError):
        plan_common_recharge(**inputs(),charge_step_limit_mw=step)


def test_previous_and_default():
    with pytest.raises(ValueError):
        plan_common_recharge(**inputs(),previous_charge_mw=.1)
    with pytest.raises(ValueError):
        plan_common_recharge(**inputs(),charge_step_limit_mw=[1]*3,previous_charge_mw=-1)
    a=plan_common_recharge(**inputs())
    b=plan_common_recharge(**inputs(),charge_step_limit_mw=[2]*3)
    assert a['cost_eur']==b['cost_eur']
    r=plan_common_recharge(**inputs(),charge_step_limit_mw=[0,.5,.5],previous_charge_mw=.5)
    assert r['charge_mw']==pytest.approx([.5,.5,0])


def test_actual_agent():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.charge_steps_study import run_charge_steps_study
    r=run_charge_steps_study()
    assert r['success'] and len(r['trace'])==5
    assert r['reports']['benchmark_methods']['gap_eur']==pytest.approx(0)
    assert not r['execution_authorized']


def test_loss_scenarios_with_steps():
    a=dict(inputs(),paths_mw=[[0,0,1]]*2,loss_rate_paths_per_hour=[[0]*3,[.1]*3])
    r=plan_common_recharge(**a,charge_step_limit_mw=[.6]*3)
    q1=np.exp(.1)-np.exp(-.1)*.6
    assert r['charge_mw']==pytest.approx([.6,q1,0])
    assert r['cost_eur']==pytest.approx(6+100*q1)


def test_single_interval_has_no_implicit_shutdown():
    r=plan_common_recharge([[0]],[1],[1],[10],capacity_dc_mwh=2,initial_dc_mwh=0,
                          terminal_dc_mwh=.2,discharge_limit_mw=1,charge_efficiency=1,
                          charge_step_limit_mw=[0],previous_charge_mw=.2)
    assert r['charge_mw']==pytest.approx([.2])
