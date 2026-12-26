import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.ac_ramp import audit_ac_ramp


def test_analytic_conversion_bias():
    r=audit_ac_ramp([-1,1],[1],charge_efficiency=.8,discharge_efficiency=.8,
                    initial_dc_mwh=.4,capacity_dc_mwh=1)
    assert r['hours']==[.5,.5]
    assert r['original_boundary_indices']==[0,2]
    assert r['audit']['boundary_dc_mwh']==pytest.approx([.4,.0875,.2875])
    assert r['audit']['feasible']


@pytest.mark.parametrize('seed',range(8))
def test_independent_ac_ode(seed):
    rng=np.random.default_rng(seed)
    p=rng.uniform(-1,1,6)
    h=rng.uniform(.2,2,5)
    k=rng.uniform(0,.1,5)
    c,d=.75,.85
    r=audit_ac_ramp(p,h,charge_efficiency=c,discharge_efficiency=d,
        initial_dc_mwh=10,capacity_dc_mwh=20,loss_rate_per_hour=k,
        auxiliary_dc_mw=.03,reserved_dc_mwh=.5)
    e=10.
    for i in range(5):
        def ode(t,y):
            ac=p[i]+(p[i+1]-p[i])*t/h[i]
            return [c*max(ac,0)+min(ac,0)/d-.03-k[i]*(y[0]+.5)]
        sol=solve_ivp(ode,[0,h[i]],[e],rtol=1e-10,atol=1e-11,max_step=h[i]/100)
        e=sol.y[0,-1]
        idx=r['original_boundary_indices'][i+1]
        assert r['audit']['boundary_dc_mwh'][idx]==pytest.approx(e,abs=1e-7)


@pytest.mark.parametrize('power',[[0,1],[1,0],[-1,0],[0,-1],[0,0]])
def test_no_unnecessary_split(power):
    r=audit_ac_ramp(power,[1],charge_efficiency=1,discharge_efficiency=1,
                    initial_dc_mwh=2,capacity_dc_mwh=3)
    assert r['hours']==[1]


@pytest.mark.parametrize('change',[dict(charge_efficiency=0),dict(discharge_efficiency=1.1),
 dict(charge_efficiency=True),dict(auxiliary_dc_mw=-1),dict(hours=[0]),
 dict(net_ac_mw=[0]),dict(loss_rate_per_hour=[]),dict(net_ac_mw=[-1e-9,1]),
 dict(net_ac_mw=[-1e6,1],discharge_efficiency=.01)])
def test_invalid(change):
    a=dict(net_ac_mw=[-1,1],hours=[1],charge_efficiency=.8,discharge_efficiency=.8,
           initial_dc_mwh=.4,capacity_dc_mwh=1)
    a.update(change)
    with pytest.raises(ValueError):
        audit_ac_ramp(**a)


def test_agent():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.ac_ramp_study import run_ac_ramp_study
    r=run_ac_ramp_study()
    assert r['success'] and len(r['trace'])==5 and not r['execution_authorized']
