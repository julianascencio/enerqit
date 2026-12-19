"""Independent state-eliminated polygon and ODE checks for shared controls."""
from itertools import combinations

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from enerqit.common_recharge import plan_common_recharge
from enerqit.recharge import plan_recharge


def vertex_reference(paths, a):
    """Two charge controls at slots 0/2; enumerate intersection of ALL paths.

    No production transition, optimizer or replay is called. Matrix exponentials
    propagate affine state responses; pairwise boundary intersections solve the
    small continuous LP exactly up to floating-point tolerance.
    """
    rows, rhs = [], []
    for path in paths:
        state, response = a['initial_dc_mwh'], np.zeros(2)
        for t, h in enumerate(a['hours']):
            k = a['loss_rate_per_hour'][t]
            trans = expm(np.array([[-k, 1.0], [0, 0]]) * h)
            forcing = -path[t]/a['discharge_efficiency']-a['auxiliary_dc_mw'][t]-k*a['reserved_dc_mwh']
            state = trans[0, 0]*state + trans[0, 1]*forcing
            response = trans[0, 0]*response
            if t in (0, 2):
                response[t//2] += trans[0, 1]*a['charge_efficiency']
            lo = a['terminal_dc_mwh'] if t == 3 else 0
            rows.extend([response.copy(), -response.copy()])
            rhs.extend([a['capacity_dc_mwh']-state, state-lo])
    for j in range(2):
        rows.extend([np.eye(2)[j], -np.eye(2)[j]])
        rhs.extend([a['charge_limit_mw'][2*j], 0])
    matrix, bound = np.array(rows), np.array(rhs)
    objective = np.array(a['hours'])[::2]*np.array(a['price_eur_mwh'])[::2]
    costs = []
    for idx in combinations(range(len(rows)), 2):
        block = matrix[list(idx)]
        if abs(np.linalg.det(block)) < 1e-12:
            continue
        q = np.linalg.solve(block, bound[list(idx)])
        if np.all(matrix@q <= bound+1e-9):
            costs.append(float(objective@q))
    return min(costs) if costs else None


def args():
    return dict(charge_limit_mw=[3,0,3,0], hours=[1]*4,
                price_eur_mwh=[10,10,1,1], capacity_dc_mwh=3,
                initial_dc_mwh=.1, terminal_dc_mwh=.1, discharge_limit_mw=2,
                charge_efficiency=.9, discharge_efficiency=.9,
                auxiliary_dc_mw=[.01]*4, loss_rate_per_hour=[.02]*4, reserved_dc_mwh=.2)


@pytest.mark.parametrize('seed', range(12))
def test_polygon_and_continuous_path_replay(seed):
    rng=np.random.default_rng(seed)
    a=dict(args(), hours=rng.uniform(.3,1.3,4), price_eur_mwh=rng.uniform(1,30,4),
           auxiliary_dc_mw=rng.uniform(0,.03,4),loss_rate_per_hour=rng.uniform(0,.1,4))
    paths=[[0,1,0,0],[0,0,0,1.5],[0,.4,0,.7]]
    expected=vertex_reference(paths,a)
    r=plan_common_recharge(paths,**a)
    assert expected is not None and r['status']=='optimal'
    assert r['cost_eur']==pytest.approx(expected,abs=1e-7)
    for j,path in enumerate(paths):
        state=a['initial_dc_mwh']
        for t,h in enumerate(a['hours']):
            u=.9*r['charge_mw'][t]-path[t]/.9-a['auxiliary_dc_mw'][t]
            k=a['loss_rate_per_hour'][t]
            sol=solve_ivp(lambda _,y:u-k*(y+.2),(0,h),[state],rtol=1e-11,atol=1e-12,dense_output=True)
            dense=sol.sol(np.linspace(0,h,31))[0]
            assert dense.min()>=-1e-8 and dense.max()<=3+1e-8
            state=sol.y[0,-1]
            assert state==pytest.approx(r['energy_dc_mwh'][j][t+1],abs=1e-8)
        assert state>=a['terminal_dc_mwh']-1e-8


def test_zero_inputs_preserve_legacy_and_duplicate_path():
    a=args()
    plain={k:v for k,v in a.items() if k not in ('auxiliary_dc_mw','loss_rate_per_hour','reserved_dc_mwh')}
    paths=[[0,1,0,0],[0,0,0,2]]
    old=plan_common_recharge(paths,**plain)
    zero=plan_common_recharge(paths,**plain,auxiliary_dc_mw=[0]*4,loss_rate_per_hour=[0]*4,reserved_dc_mwh=1)
    for key in ('charge_mw','cost_eur','audits','energy_dc_mwh'):
        assert old[key]==zero[key]
    one=plan_common_recharge([paths[0]],**a)
    assert one['cost_eur']==pytest.approx(plan_recharge(paths[0],**a)['cost_eur'])
    assert plan_common_recharge([paths[0]]*3,**a)['cost_eur']==pytest.approx(one['cost_eur'])


def test_individual_feasibility_does_not_guarantee_common_feasibility():
    a=dict(args(),capacity_dc_mwh=1.5,charge_efficiency=1,discharge_efficiency=1)
    paths=[[0,0,0,0],[0,1,0,1]]
    assert vertex_reference(paths,a) is None
    r=plan_common_recharge(paths,**a)
    assert all(v['status']=='optimal' for v in r['individual'])
    assert r['reason']=='no_common_schedule'


def test_auxiliary_only_and_reserve_losses():
    a=dict(args(), initial_dc_mwh=0)
    r=plan_common_recharge([[0]*4],**a)
    assert r['purchase_ac_mwh']>a['terminal_dc_mwh']/.9
    assert r['energy_dc_mwh'][0][-1]==pytest.approx(.1)


@pytest.mark.parametrize('change', [dict(auxiliary_dc_mw=[0]),dict(auxiliary_dc_mw=[-1]*4),
    dict(loss_rate_per_hour=[float('nan')]*4),dict(loss_rate_per_hour=[51]*4),
    dict(reserved_dc_mwh=True),dict(reserved_dc_mwh=-1)])
def test_reject_invalid_physics(change):
    with pytest.raises(ValueError):
        plan_common_recharge([[0,1,0,0]],**dict(args(),**change))


def test_agent():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.common_loss_study import run_common_loss_study
    r=run_common_loss_study(include_scaling=False)
    assert r['success'] and r['human_review_required'] and not r['execution_authorized']
    assert len(r['trace'])==5
    b=r['reports']['benchmark_methods']
    assert abs(b['analytic_gap_eur'])<1e-8
    assert max(x['lower_violation_dc_mwh'] for x in b['unaware_audits'])>.01
