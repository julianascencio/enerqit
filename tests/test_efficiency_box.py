import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.ac_ramp import audit_ac_ramp
from enerqit.efficiency_box import audit_efficiency_box


def test_nominal_passes_box_fails_floor():
    a=dict(net_ac_mw=[-1,1],hours=[1],initial_dc_mwh=.3,capacity_dc_mwh=1)
    assert audit_ac_ramp(**a,charge_efficiency=.9,discharge_efficiency=.9)['audit']['feasible']
    r=audit_efficiency_box(**a,charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
    assert not r['robust_feasible']
    assert r['lower_violation_dc_mwh']==pytest.approx(.0125)


def test_upper_corner_controls_capacity():
    a=dict(net_ac_mw=[1,1],hours=[1],initial_dc_mwh=.1,capacity_dc_mwh=1)
    r=audit_efficiency_box(**a,charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
    assert r['lower_corner']['audit']['feasible']
    assert r['upper_violation_dc_mwh']==pytest.approx(.1)
    assert not r['robust_feasible']


@pytest.mark.parametrize('seed',range(8))
def test_independent_continuum_samples(seed):
    rng=np.random.default_rng(seed)
    # Positive initial inventory avoids interpreting post-breach extrapolation.
    p=rng.uniform(-1,1,5)
    h=rng.uniform(.3,1,4)
    args=dict(net_ac_mw=p,hours=h,initial_dc_mwh=10,capacity_dc_mwh=20,
              auxiliary_dc_mw=.02,reserved_dc_mwh=.2,loss_rate_per_hour=[.05]*4)
    r=audit_efficiency_box(**args,charge_efficiency_bounds=[.7,1],discharge_efficiency_bounds=[.75,1])
    for c,d in [( .7,1),(1,.75),*rng.uniform([.7,.75],[1,1],(5,2))]:
        e=10.
        for i in range(4):
            def ode(t,y):
                ac=p[i]+(p[i+1]-p[i])*t/h[i]
                return [c*max(ac,0)+min(ac,0)/d-.02-.05*(y[0]+.2)]
            sol=solve_ivp(ode,[0,h[i]],[e],rtol=1e-10,atol=1e-11,max_step=h[i]/50)
            e=sol.y[0,-1]
            j=r['lower_corner']['original_boundary_indices'][i+1]
            assert r['lower_corner']['audit']['boundary_dc_mwh'][j]-1e-7<=e
            assert e<=r['upper_corner']['audit']['boundary_dc_mwh'][j]+1e-7


@pytest.mark.parametrize('bound',[[1,.8],[0,1],[.8,1.1],[np.nan,1],[.8],[[.8,1]]])
def test_bad_bounds(bound):
    with pytest.raises(ValueError):
        audit_efficiency_box([0,0],[1],initial_dc_mwh=0,capacity_dc_mwh=1,
                             charge_efficiency_bounds=bound,discharge_efficiency_bounds=[.8,1])


def test_degenerate_box():
    r=audit_efficiency_box([0,0],[1],initial_dc_mwh=0,capacity_dc_mwh=0,
                          charge_efficiency_bounds=[1,1],discharge_efficiency_bounds=[1,1])
    assert r['robust_feasible']


def test_registered_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.efficiency_box_study import run_efficiency_box_study
    r=run_efficiency_box_study()
    assert r['success'] and not r['execution_authorized'] and len(r['trace'])==5
