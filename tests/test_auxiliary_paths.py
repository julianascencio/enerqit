"""Independent scenario intersection references for uncertain auxiliary demand."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from enerqit.common_recharge import plan_common_recharge


def args():
    return dict(charge_limit_mw=[2,0], hours=[1,1], price_eur_mwh=[40,40],
                capacity_dc_mwh=1.3, initial_dc_mwh=0, discharge_limit_mw=1,
                charge_efficiency=1,discharge_efficiency=1)


def test_upper_bound_prevents_high_aux_only_shortcut():
    paths=[[0,1],[0,1]]
    aux=[[0,0],[.1,.1]]
    r=plan_common_recharge(paths,**args(),auxiliary_paths_dc_mw=aux)
    assert r['cost_eur']==pytest.approx(48)
    assert r['energy_dc_mwh']==pytest.approx(np.array([[0,1.2,.2],[0,1.1,0]]))
    r=plan_common_recharge(paths,**dict(args(),capacity_dc_mwh=1.1),auxiliary_paths_dc_mw=aux)
    assert r['reason']=='no_common_schedule'
    assert all(x['status']=='optimal' for x in r['individual'])


@pytest.mark.parametrize('seed',range(8))
def test_independent_affine_intersection_and_ode(seed):
    rng=np.random.default_rng(seed)
    aux=rng.uniform(0,.1,(3,2))
    h=rng.uniform(.5,1.5,2)
    rate=rng.uniform(0,.1,2)
    paths=[[0,.5],[0,.7],[0,.9]]
    lo,hi=0.,3.
    for row,draw in zip(paths,aux):
        constant,response=.2,0.
        for t in range(2):
            T=expm(np.array([[-rate[t],1.],[0,0]])*h[t])
            constant=T[0,0]*constant+T[0,1]*(-row[t]/.9-draw[t]-rate[t]*.1)
            response=T[0,0]*response+(T[0,1]*.8 if t==0 else 0)
            lo=max(lo,((.1 if t==1 else 0)-constant)/response)
            hi=min(hi,(3-constant)/response)
    a=dict(charge_limit_mw=[3,0],hours=h,price_eur_mwh=[20,30],capacity_dc_mwh=3,
           initial_dc_mwh=.2,terminal_dc_mwh=.1,discharge_limit_mw=1,
           charge_efficiency=.8,discharge_efficiency=.9,loss_rate_per_hour=rate,
           reserved_dc_mwh=.1,auxiliary_paths_dc_mw=aux)
    r=plan_common_recharge(paths,**a)
    if lo>hi:
        assert r["status"]=="infeasible"
        return
    assert r['charge_mw'][0]==pytest.approx(lo,abs=1e-8)
    assert r['cost_eur']==pytest.approx(lo*h[0]*20)
    for j,row in enumerate(paths):
        state=.2
        for t in range(2):
            u=.8*r['charge_mw'][t]-row[t]/.9-aux[j,t]
            k=rate[t]
            sol=solve_ivp(lambda _,y:u-k*(y+.1),(0,h[t]),[state],rtol=1e-11,atol=1e-12,dense_output=True)
            dense=sol.sol(np.linspace(0,h[t],31))[0]
            assert min(dense)>=-1e-8 and max(dense)<=3+1e-8
            state=sol.y[0,-1]
            assert state==pytest.approx(r['energy_dc_mwh'][j][t+1],abs=1e-8)


@pytest.mark.parametrize('aux',[[0,0],[[0,0]],[[0,-1],[0,0]],[[0,float('nan')],[0,0]]])
def test_invalid(aux):
    with pytest.raises(ValueError):
        plan_common_recharge([[0,1]]*2,**args(),auxiliary_paths_dc_mw=aux)


def test_mutually_exclusive_and_shared_equivalence():
    with pytest.raises(ValueError):
        plan_common_recharge([[0,1]]*2,**args(),auxiliary_dc_mw=[0,0],auxiliary_paths_dc_mw=[[0,0]]*2)
    shared=plan_common_recharge([[0,1]]*2,**args(),auxiliary_dc_mw=[.1,.1])
    paths=plan_common_recharge([[0,1]]*2,**args(),auxiliary_paths_dc_mw=[[.1,.1]]*2)
    assert shared['energy_dc_mwh']==paths['energy_dc_mwh']
    assert shared['cost_eur']==paths['cost_eur']


def test_agent():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.auxiliary_paths_study import run_auxiliary_paths_study
    r=run_auxiliary_paths_study()
    assert r['success'] and not r['execution_authorized'] and r['human_review_required']
    assert len(r['trace'])==5
