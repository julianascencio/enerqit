import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.discharge_survival import discharge_survival


def args():
    return dict(discharge_ac_mw=[1],hours=[1],initial_usable_dc_mwh=2,
                discharge_efficiency=1,auxiliary_dc_mw=[0],loss_rate_per_hour=[0])


def test_power_only_and_compatibility():
    a=discharge_survival(**args())
    b=discharge_survival(**args(),discharge_limit_ac_mw=[.4])
    c=discharge_survival(**args(),discharge_limit_ac_mw=[1])
    assert a['total_unserved_ac_mwh']==c['total_unserved_ac_mwh']==0
    assert b['total_unserved_ac_mwh']==pytest.approx(.6)
    assert b['total_exhaustion_unserved_ac_mwh']==0
    assert b['usable_boundary_dc_mwh'][-1]==pytest.approx(1.6)
    assert b['first_exhaustion_hours'] is None


def test_both_causes_without_double_counting():
    r=discharge_survival(**dict(args(),hours=[2],initial_usable_dc_mwh=.5),discharge_limit_ac_mw=[.5])
    assert r['first_exhaustion_hours']==1
    assert r['total_power_limited_unserved_ac_mwh']==1
    assert r['total_exhaustion_unserved_ac_mwh']==.5
    assert r['total_unserved_ac_mwh']==1.5


def test_changing_limits_and_zero_limit():
    r=discharge_survival([1,1],[1,1],initial_usable_dc_mwh=2,discharge_efficiency=1,
        auxiliary_dc_mw=[0,0],loss_rate_per_hour=[0,0],discharge_limit_ac_mw=[0,.5])
    assert r['delivered_ac_mwh']==[0,.5]
    assert r['unserved_ac_mwh']==[1,.5]


@pytest.mark.parametrize('seed',range(8))
def test_independent_limited_ode(seed):
    rng=np.random.default_rng(seed)
    request=1.
    cap=float(rng.uniform(.2,.8))
    rate=float(rng.uniform(.01,.3))
    eta=.85
    def event(t,y):
        return y[0]
    event.terminal=True
    event.direction=-1
    sol=solve_ivp(lambda t,y:[-cap/eta-.03-rate*(y[0]+.2)],[0,10],[.5],
                  events=event,rtol=1e-11,atol=1e-12,max_step=.01)
    t=sol.t_events[0][0]
    r=discharge_survival([request],[10],initial_usable_dc_mwh=.5,discharge_efficiency=eta,
        auxiliary_dc_mw=[.03],loss_rate_per_hour=[rate],reserved_dc_mwh=.2,discharge_limit_ac_mw=[cap])
    assert r['first_exhaustion_hours']==pytest.approx(t,abs=1e-9)
    assert r['total_delivered_ac_mwh']==pytest.approx(cap*t,abs=1e-9)
    assert r['total_unserved_ac_mwh']==pytest.approx(r['total_power_limited_unserved_ac_mwh']+r['total_exhaustion_unserved_ac_mwh'])
    assert r['total_requested_ac_mwh']==pytest.approx(r['total_delivered_ac_mwh']+r['total_unserved_ac_mwh'])


@pytest.mark.parametrize('limit',[[],[1,2],[-1],[np.nan],[np.inf],[1e6+1],[[1]]])
def test_invalid(limit):
    with pytest.raises(ValueError):
        discharge_survival(**args(),discharge_limit_ac_mw=limit)


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.discharge_limits_study import run_discharge_limits_study
    r=run_discharge_limits_study()
    assert r['success'] and not r['execution_authorized'] and len(r['trace'])==5
