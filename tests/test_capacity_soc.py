import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.capacity_soc import audit_capacity_soc_box
from enerqit.efficiency_box import audit_efficiency_box


def args():
    return dict(net_ac_mw=[-.6,-.6], hours=[1],
                usable_capacity_dc_mwh_bounds=[.8,1.2], initial_usable_soc_bounds=[.75,.85],
                charge_efficiency_bounds=[.8,1], discharge_efficiency_bounds=[.8,1])


def test_nominal_passes_but_capacity_box_fails():
    r=audit_capacity_soc_box(**args())
    assert not r['robust_feasible']
    assert r['lower_violation_dc_mwh']==pytest.approx(.15)
    nominal=audit_efficiency_box([-.6,-.6],[1],initial_dc_mwh=.8,capacity_dc_mwh=1,
                                charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
    assert nominal['robust_feasible']


def test_overflow_is_worst_at_smallest_capacity():
    r=audit_capacity_soc_box(**dict(args(),net_ac_mw=[.2,.2]))
    assert r['upper_violation_dc_mwh']==pytest.approx(.08)
    assert r['witness_capacity_dc_mwh']==.8


def test_capacity_energy_coupling_avoids_false_alarm():
    r=audit_capacity_soc_box(**dict(args(),net_ac_mw=[0,0],initial_usable_soc_bounds=[.8,.8]))
    assert r['robust_feasible']
    # Invalid independent cross-pair: E0=.8*1.2 with a different C=.8.
    assert .8*1.2-.8==pytest.approx(.16)
    assert r['upper_violation_dc_mwh']==0


def test_interior_dip_and_degenerate_capacity():
    a=dict(args(),net_ac_mw=[-1,1],usable_capacity_dc_mwh_bounds=[.4,.4],
           initial_usable_soc_bounds=[.5,.5],charge_efficiency_bounds=[1,1],
           discharge_efficiency_bounds=[1,1])
    r=audit_capacity_soc_box(**a)
    w=r['floor_witness']
    assert all(0<=w['audit']['boundary_dc_mwh'][j]<=.4 for j in w['original_boundary_indices'])
    assert r['lower_violation_dc_mwh']==pytest.approx(.05)
    ref=audit_efficiency_box([-1,1],[1],initial_dc_mwh=.2,capacity_dc_mwh=.4,
                            charge_efficiency_bounds=[1,1],discharge_efficiency_bounds=[1,1])
    assert r['floor_witness']['audit']['boundary_dc_mwh']==ref['lower_corner']['audit']['boundary_dc_mwh']


@pytest.mark.parametrize('seed',range(8))
def test_independent_ode_capacity_soc_corners_and_interiors(seed):
    rng=np.random.default_rng(seed)
    p=rng.uniform(-1,1,5)
    h=rng.uniform(.2,1,4)
    k=rng.uniform(0,.15,4)
    r=audit_capacity_soc_box(p,h,usable_capacity_dc_mwh_bounds=[2,4],
        initial_usable_soc_bounds=[.2,.9],charge_efficiency_bounds=[.7,1],
        discharge_efficiency_bounds=[.75,1],loss_rate_per_hour=k,
        auxiliary_dc_mw=.02,reserved_dc_mwh=.5)
    low=min(r['floor_witness']['audit']['minimum_dc_mwh'])
    high=max(r['overflow_witness']['audit']['maximum_dc_mwh'])-2
    points=[(4,.9,1,1),(4,.2,.7,.75),(2,.9,.7,1),
            *rng.uniform([2,.2,.7,.75],[4,.9,1,1],(5,4))]
    for c,s,ec,ed in points:
        e=c*s
        for i in range(4):
            def ode(t,y):
                ac=p[i]+(p[i+1]-p[i])*t/h[i]
                return [ec*max(ac,0)+min(ac,0)/ed-.02-k[i]*(y[0]+.5)]
            sol=solve_ivp(ode,[0,h[i]],[e],rtol=1e-10,atol=1e-11,max_step=h[i]/100)
            assert sol.success
            assert np.min(sol.y[0])>=low-1e-7
            assert np.max(sol.y[0]-c)<=high+1e-7
            e=sol.y[0,-1]


@pytest.mark.parametrize('key,value',[
    ('usable_capacity_dc_mwh_bounds',[0,1]),('usable_capacity_dc_mwh_bounds',[2,1]),
    ('usable_capacity_dc_mwh_bounds',[1,1e6+1]),('usable_capacity_dc_mwh_bounds',[np.nan,1]),
    ('usable_capacity_dc_mwh_bounds',[True,1]),('usable_capacity_dc_mwh_bounds',[1]),
    ('initial_usable_soc_bounds',[-.1,.5]),('initial_usable_soc_bounds',[.5,1.1]),
    ('initial_usable_soc_bounds',[.8,.7]),('initial_usable_soc_bounds',[[.5,.8]]),
    ('initial_usable_soc_bounds',[0,np.inf]),('initial_usable_soc_bounds',[False,True]),
])
def test_invalid_bounds(key,value):
    with pytest.raises(ValueError):
        audit_capacity_soc_box(**dict(args(),**{key:value}))


def test_extreme_soc_and_fixed_reserve_loss():
    full=audit_capacity_soc_box(**dict(args(),net_ac_mw=[0,0],initial_usable_soc_bounds=[1,1]))
    assert full['robust_feasible']
    empty=audit_capacity_soc_box(**dict(args(),net_ac_mw=[0,0],initial_usable_soc_bounds=[0,0],
                                      reserved_dc_mwh=.5,loss_rate_per_hour=[.1]))
    assert empty['lower_violation_dc_mwh']==pytest.approx(.5*(1-np.exp(-.1)))


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.capacity_soc_study import run_capacity_soc_study
    r=run_capacity_soc_study()
    assert r['success'] and not r['execution_authorized'] and len(r['trace'])==5
