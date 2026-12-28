"""Independent continuous-physics references for loss-aware shared import."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from enerqit.shared_import import plan_shared_import


def asset(k):
    return dict(discharge_mw=[0,1],charge_limit_mw=[4,0],capacity_dc_mwh=5,initial_dc_mwh=.2,discharge_limit_mw=1,charge_efficiency=.9,discharge_efficiency=.8,loss_rate_per_hour=[k,k],auxiliary_dc_mw=[.01,.03],reserved_dc_mwh=.4,terminal_dc_mwh=.1)


@pytest.mark.parametrize('seed',range(8))
def test_exact_required_import_and_continuous_replay(seed):
    rng=np.random.default_rng(seed)
    h=rng.uniform(.5,1.5,2)
    assets=[asset(k) for k in rng.uniform(.001,.2,2)]
    required=[]
    for a in assets:
        state=a['initial_dc_mwh']
        response=0
        for t in range(2):
            k=a['loss_rate_per_hour'][t]
            T=expm(np.array([[-k,1.],[0,0]])*h[t])
            u=-a['discharge_mw'][t]/.8-a['auxiliary_dc_mw'][t]-k*.4
            state=T[0,0]*state+T[0,1]*u
            response=T[0,0]*response+(T[0,1]*.9 if t==0 else 0)
        required.append((.1-state)/response)
    cap=sum(required)
    r=plan_shared_import(assets,h,[20,30],[cap+1e-6,0])
    assert r['cost_eur']==pytest.approx(cap*h[0]*20,abs=1e-7)
    assert plan_shared_import(assets,h,[20,30],[cap-.001,0])['reason']=='shared_import'
    for j,a in enumerate(assets):
        state=.2
        for t in range(2):
            u=.9*r['charge_mw'][j][t]-a['discharge_mw'][t]/.8-a['auxiliary_dc_mw'][t]
            k=a['loss_rate_per_hour'][t]
            sol=solve_ivp(lambda _,y:u-k*(y+.4),(0,h[t]),[state],rtol=1e-11,atol=1e-12,dense_output=True)
            points=sol.sol(np.linspace(0,h[t],31))[0]
            assert min(points)>=-1e-8 and max(points)<=5+1e-8
            state=sol.y[0,-1]
            assert state==pytest.approx(r['energy_dc_mwh'][j][t+1],abs=1e-8)


def test_legacy_and_none():
    a={k:v for k,v in asset(0).items() if k not in ('auxiliary_dc_mw','loss_rate_per_hour','reserved_dc_mwh')}
    old=plan_shared_import([a],[1,1],[1,1],[4,0])
    new=plan_shared_import([dict(a,auxiliary_dc_mw=None,loss_rate_per_hour=None,reserved_dc_mwh=1)],[1,1],[1,1],[4,0])
    assert old['audits']==new['audits'] and old['cost_eur']==new['cost_eur']


@pytest.mark.parametrize('change',[dict(loss_rate_per_hour=[-1,0]),dict(auxiliary_dc_mw=[0]),dict(reserved_dc_mwh=True)])
def test_invalid(change):
    with pytest.raises(ValueError):
        plan_shared_import([dict(asset(.1),**change)],[1,1],[1,1],[4,0])


def test_agent_and_analytic_allocation():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.shared_loss_study import run_shared_loss_study
    r=run_shared_loss_study()
    b=r['reports']['benchmark_methods']
    assert r['success'] and not r['execution_authorized'] and r['human_review_required']
    assert len(r['trace'])==5 and abs(b['gap_eur'])<1e-8
    assert b['shared']['charge_mw'][0][1]==pytest.approx(1)
    assert b['shared']['charge_mw'][1][1]==pytest.approx(0)
    assert b['independent_cap_violation_mw']>1
