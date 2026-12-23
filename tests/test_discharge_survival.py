import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.discharge_survival import discharge_survival


def args():
    return dict(discharge_ac_mw=[.5],hours=[2],initial_usable_dc_mwh=1,
                discharge_efficiency=1,auxiliary_dc_mw=[0],loss_rate_per_hour=[.1])


def test_analytic_and_lossless_boundary():
    r=discharge_survival(**args())
    t=10*np.log(1.2)
    assert r['first_exhaustion_hours']==pytest.approx(t)
    assert r['total_unserved_ac_mwh']==pytest.approx(.5*(2-t))
    zero=discharge_survival(**dict(args(),loss_rate_per_hour=[0]))
    assert zero['first_exhaustion_hours']==2 and zero['total_unserved_ac_mwh']==0


def test_no_recovery_after_shutdown():
    r=discharge_survival([1,0,1],[1,1,1],initial_usable_dc_mwh=.5,
        discharge_efficiency=1,auxiliary_dc_mw=[0]*3,loss_rate_per_hour=[0]*3)
    assert r['delivered_ac_mwh']==[.5,0,0]
    assert r['unserved_ac_mwh']==[.5,0,1]


def test_pure_loss_and_empty():
    r=discharge_survival(**dict(args(),discharge_ac_mw=[0]))
    assert r['first_exhaustion_hours'] is None
    assert r['usable_boundary_dc_mwh'][-1]==pytest.approx(np.exp(-.2))
    r=discharge_survival(**dict(args(),initial_usable_dc_mwh=0))
    assert r['first_exhaustion_hours']==0 and r['total_unserved_ac_mwh']==1


@pytest.mark.parametrize('seed',range(8))
def test_independent_ode_event(seed):
    rng=np.random.default_rng(seed)
    p=float(rng.uniform(.2,1))
    k=float(rng.uniform(.01,.3))
    aux=.03
    reserve=.2
    eta=.85
    e=.5
    def event(t,y):
        return y[0]
    event.terminal=True
    event.direction=-1
    sol=solve_ivp(lambda t,y:[-p/eta-aux-k*(y[0]+reserve)],[0,10],[e],
                  events=event,rtol=1e-11,atol=1e-12,max_step=.01)
    t=sol.t_events[0][0]
    r=discharge_survival([p],[10],initial_usable_dc_mwh=e,discharge_efficiency=eta,
                         auxiliary_dc_mw=[aux],loss_rate_per_hour=[k],reserved_dc_mwh=reserve)
    assert r['first_exhaustion_hours']==pytest.approx(t,abs=1e-9)
    assert r['total_unserved_ac_mwh']==pytest.approx(p*(10-t),abs=1e-9)


@pytest.mark.parametrize('key,value',[('hours',[0]),('hours',[]),('discharge_ac_mw',[-1]),
 ('auxiliary_dc_mw',[np.nan]),('loss_rate_per_hour',[100]),('discharge_efficiency',0),
 ('initial_usable_dc_mwh',True),('reserved_dc_mwh',-1)])
def test_invalid(key,value):
    with pytest.raises(ValueError):
        discharge_survival(**dict(args(),**{key:value}))


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.discharge_survival_study import run_discharge_survival_study
    r=run_discharge_survival_study()
    assert r['success'] and not r['execution_authorized'] and len(r['trace'])==5
