"""Independent affine-intersection references for uncertain retention."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from enerqit.common_recharge import plan_common_recharge


def inputs():
    return dict(paths_mw=[[0,1],[0,1]],charge_limit_mw=[2,0],hours=[1,1],
                price_eur_mwh=[40,40],capacity_dc_mwh=1.5,initial_dc_mwh=0,
                discharge_limit_mw=1,charge_efficiency=1,discharge_efficiency=1)


def test_exact_threshold_and_overflow():
    a=inputs()
    r=plan_common_recharge(**a,loss_rate_paths_per_hour=[[0,0],[.1,.1]])
    assert r['charge_mw'][0]==pytest.approx(np.exp(.1))
    r=plan_common_recharge(**dict(a,capacity_dc_mwh=1.08),loss_rate_paths_per_hour=[[0,0],[.1,.1]])
    assert r['reason']=='no_common_schedule'
    assert all(x['status']=='optimal' for x in r['individual'])


@pytest.mark.parametrize('seed',range(8))
def test_matrix_exponential_reference(seed):
    rng=np.random.default_rng(seed)
    rates=rng.uniform(0,.15,(3,2))
    aux=rng.uniform(0,.03,(3,2))
    h=rng.uniform(.8,1.2,2)
    paths=np.array([[0,.5],[0,.7],[0,.9]])
    lo,hi=0.,3.
    for j in range(3):
        intercept,slope=.2,0.
        for t in range(2):
            T=expm(np.array([[-rates[j,t],1.],[0,0]])*h[t])
            intercept=T[0,0]*intercept+T[0,1]*(-paths[j,t]/.9-aux[j,t]-rates[j,t]*.1)
            slope=T[0,0]*slope+(T[0,1]*.8 if t==0 else 0)
            lo=max(lo,((.1 if t==1 else 0)-intercept)/slope)
            hi=min(hi,(3-intercept)/slope)
    r=plan_common_recharge(paths,[3,0],h,[20,30],capacity_dc_mwh=3,initial_dc_mwh=.2,
                          terminal_dc_mwh=.1,discharge_limit_mw=1,charge_efficiency=.8,
                          discharge_efficiency=.9,reserved_dc_mwh=.1,
                          auxiliary_paths_dc_mw=aux,loss_rate_paths_per_hour=rates)
    if lo>hi:
        assert r['status']=='infeasible'
        return
    assert r['cost_eur']==pytest.approx(lo*h[0]*20)
    for j in range(3):
        state=.2
        for t in range(2):
            forcing=.8*r['charge_mw'][t]-paths[j,t]/.9-aux[j,t]
            k=rates[j,t]
            sol=solve_ivp(lambda _,y:forcing-k*(y+.1),(0,h[t]),[state],rtol=1e-11,atol=1e-12,dense_output=True)
            vals=sol.sol(np.linspace(0,h[t],31))[0]
            assert min(vals)>=-1e-8 and max(vals)<=3+1e-8
            state=sol.y[0,-1]
            assert state==pytest.approx(r['energy_dc_mwh'][j][t+1],abs=1e-8)


@pytest.mark.parametrize('rates',[[0,0],[[0,0]],[[0,-1],[0,0]],[[0,float('nan')],[0,0]],[[0,51],[0,0]]])
def test_invalid_rates(rates):
    with pytest.raises(ValueError):
        plan_common_recharge(**inputs(),loss_rate_paths_per_hour=rates)


def test_compatibility_and_exclusion():
    a=inputs()
    with pytest.raises(ValueError):
        plan_common_recharge(**a,loss_rate_per_hour=[0,0],loss_rate_paths_per_hour=[[0,0]]*2)
    old=plan_common_recharge(**a,loss_rate_per_hour=[.1,.1])
    new=plan_common_recharge(**a,loss_rate_paths_per_hour=[[.1,.1]]*2)
    assert old['cost_eur']==new['cost_eur']
    assert old['energy_dc_mwh']==new['energy_dc_mwh']


def test_agent_run():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.loss_paths_study import run_loss_paths_study
    r=run_loss_paths_study()
    assert r['success'] and len(r['trace'])==5
    assert abs(r['reports']['benchmark_methods']['gap_eur'])<1e-8
    assert not r['execution_authorized']
