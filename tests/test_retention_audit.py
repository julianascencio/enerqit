import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.capacity_soc import audit_retention_paths


def args():
    return dict(net_ac_mw=[-.5,-.5],hours=[2],loss_rate_paths_per_hour=[[0],[.1]],
        usable_capacity_dc_mwh_bounds=[1,1],initial_usable_soc_bounds=[1,1],
        charge_efficiency_bounds=[1,1],discharge_efficiency_bounds=[1,1])


def test_analytic_depletion_and_no_cherry_picking():
    r=audit_retention_paths(**args())
    assert r['paths'][0]['robust_feasible']
    assert not r['declared_paths_feasible'] and r['worst_floor_path']==1
    assert r['lower_violation_dc_mwh']==pytest.approx(5-6*np.exp(-.2))


def test_overflow_can_have_different_worst_path():
    r=audit_retention_paths(**dict(args(),net_ac_mw=[.1,.1],initial_usable_soc_bounds=[.9,.9]))
    assert r['worst_overflow_path']==0
    assert r['upper_violation_dc_mwh']==pytest.approx(.1)
    assert r['paths'][1]['robust_feasible']


@pytest.mark.parametrize('seed',range(5))
def test_independent_paired_ode(seed):
    rng=np.random.default_rng(seed)
    rates=rng.uniform(0,.3,(3,4))
    p=rng.uniform(-.3,.3,5)
    h=rng.uniform(.2,.8,4)
    r=audit_retention_paths(**dict(args(),net_ac_mw=p,hours=h,loss_rate_paths_per_hour=rates,
        initial_usable_soc_bounds=[.5,.5],auxiliary_dc_mw=.01,reserved_dc_mwh=.2))
    for row,report in zip(rates,r['paths'],strict=True):
        e=.5
        for i in range(4):
            sol=solve_ivp(lambda t,y:[p[i]+(p[i+1]-p[i])*t/h[i]-.01-row[i]*(y[0]+.2)],
                          [0,h[i]],[e],rtol=1e-11,atol=1e-12,max_step=h[i]/50)
            e=sol.y[0,-1]
            w=report['floor_witness']
            assert e==pytest.approx(w['audit']['boundary_dc_mwh'][w['original_boundary_indices'][i+1]],abs=1e-9)


@pytest.mark.parametrize('paths',[[],[0,.1],[[0,0]],[[np.nan]],[[-1]],[[0]]*65,[[100]]])
def test_invalid(paths):
    with pytest.raises(ValueError):
        audit_retention_paths(**dict(args(),loss_rate_paths_per_hour=paths))


def test_pair_budget():
    with pytest.raises(ValueError):
        audit_retention_paths(**dict(args(),hours=[1]*257,net_ac_mw=[0]*258,
                                    loss_rate_paths_per_hour=np.zeros((64,257))))


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.retention_audit_study import run_retention_audit_study
    r=run_retention_audit_study()
    assert r['success'] and len(r['trace'])==5 and not r['execution_authorized']
