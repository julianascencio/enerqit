import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.efficiency_box import audit_efficiency_box


def args():
    return dict(net_ac_mw=[-.8,-.8],hours=[1],capacity_dc_mwh=2,
                charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])


def test_nominal_and_joint_uncertainty():
    a=args()
    nominal=audit_efficiency_box(**a,initial_dc_mwh=1)
    joint=audit_efficiency_box(**a,initial_dc_mwh_bounds=[.9,1.1])
    assert nominal['robust_feasible'] and not joint['robust_feasible']
    assert joint['lower_violation_dc_mwh']==pytest.approx(.1)


def test_upper_initial_endpoint():
    a=dict(args(),net_ac_mw=[.8,.8],capacity_dc_mwh=1.8)
    r=audit_efficiency_box(**a,initial_dc_mwh_bounds=[.9,1.1])
    assert r['lower_corner']['audit']['feasible']
    assert r['upper_violation_dc_mwh']==pytest.approx(.1)


@pytest.mark.parametrize('seed',range(8))
def test_independent_joint_ode(seed):
    rng=np.random.default_rng(seed)
    p=rng.uniform(-1,1,5)
    h=rng.uniform(.2,1,4)
    r=audit_efficiency_box(p,h,capacity_dc_mwh=20,initial_dc_mwh_bounds=[8,10],
                          charge_efficiency_bounds=[.7,1],discharge_efficiency_bounds=[.75,1],
                          loss_rate_per_hour=[.1]*4,auxiliary_dc_mw=.02,reserved_dc_mwh=.5)
    # Interior triples and opposite mixed endpoints test the joint box independently.
    triples=[(8,1,1),(10,.7,.75),*rng.uniform([8,.7,.75],[10,1,1],(5,3))]
    for e,c,d in triples:
        for i in range(4):
            def ode(t,y):
                ac=p[i]+(p[i+1]-p[i])*t/h[i]
                return [c*max(ac,0)+min(ac,0)/d-.02-.1*(y[0]+.5)]
            sol=solve_ivp(ode,[0,h[i]],[e],rtol=1e-10,atol=1e-11,max_step=h[i]/50)
            e=sol.y[0,-1]
            j=r['lower_corner']['original_boundary_indices'][i+1]
            assert r['lower_corner']['audit']['boundary_dc_mwh'][j]-1e-7 <= e
            assert e <= r['upper_corner']['audit']['boundary_dc_mwh'][j]+1e-7


@pytest.mark.parametrize('bounds',[[1,.9],[-.1,1],[0,3],[np.nan,1],[1],[[0,1]]])
def test_invalid_bounds(bounds):
    with pytest.raises(ValueError):
        audit_efficiency_box(**args(),initial_dc_mwh_bounds=bounds)


def test_exclusive_inputs_and_compatibility():
    with pytest.raises(ValueError):
        audit_efficiency_box(**args())
    with pytest.raises(ValueError):
        audit_efficiency_box(**args(),initial_dc_mwh=1,initial_dc_mwh_bounds=[1,1])
    a=audit_efficiency_box(**args(),initial_dc_mwh=1)
    b=audit_efficiency_box(**args(),initial_dc_mwh_bounds=[1,1])
    assert a['lower_corner']['audit']['boundary_dc_mwh']==b['lower_corner']['audit']['boundary_dc_mwh']
    assert a['robust_feasible']==b['robust_feasible']


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.initial_energy_study import run_initial_energy_study
    r=run_initial_energy_study()
    assert r['success'] and not r['execution_authorized'] and len(r['trace'])==5
