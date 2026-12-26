import numpy as np
import pytest

from enerqit.discharge_scenarios import DischargeScenario, audit_discharge_scenarios


def case(e=1,cap=1,n=1):
    return DischargeScenario(e,1,[0]*n,[0]*n,[cap]*n)


def test_paired_not_cartesian():
    r=audit_discharge_scenarios([1],[1],[case(.5,1),case(2,.4)])
    assert r['worst_scenario_index']==1
    assert r['worst_unserved_ac_mwh']==pytest.approx(.6)
    assert [s['total_delivered_ac_mwh'] for s in r['scenarios']]==[.5,.4]
    assert r['scenarios'][0]['first_exhaustion_hours']==.5
    assert r['scenarios'][1]['first_exhaustion_hours'] is None


def test_tie_and_permutation():
    a=audit_discharge_scenarios([1],[1],[case(.5),case(2,.5)])
    assert a['worst_scenario_index']==0
    b=audit_discharge_scenarios([1],[1],[case(2,.4),case(.5)])
    assert b['worst_scenario_index']==0
    assert b['worst_unserved_ac_mwh']==pytest.approx(.6)


@pytest.mark.parametrize('seed',range(8))
def test_independent_zero_loss_balance(seed):
    rng=np.random.default_rng(seed)
    p=rng.uniform(.1,2,5)
    h=rng.uniform(.1,1,5)
    rows=[]
    expected=[]
    for _ in range(6):
        e=float(rng.uniform(.1,3))
        eta=float(rng.uniform(.5,1))
        cap=rng.uniform(0,2,5)
        rows.append(DischargeScenario(e,eta,[0]*5,[0]*5,cap))
        # Independent cumulative-energy reference: no event formula or core call.
        delivered=min(e*eta,float(np.minimum(p,cap)@h))
        expected.append(float(p@h)-delivered)
    r=audit_discharge_scenarios(p,h,rows)
    assert [s['total_unserved_ac_mwh'] for s in r['scenarios']]==pytest.approx(expected)
    assert r['worst_unserved_ac_mwh']==pytest.approx(max(expected))


@pytest.mark.parametrize('rows',[[],[case()]*65,[{}],[case(-1)],[case(cap=-1)]])
def test_invalid(rows):
    with pytest.raises(ValueError):
        audit_discharge_scenarios([1],[1],rows)


def test_pair_budget():
    with pytest.raises(ValueError):
        audit_discharge_scenarios([0]*257,[1]*257,[case(n=257)]*64)


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.discharge_scenarios_study import run_discharge_scenarios_study
    r=run_discharge_scenarios_study()
    assert r['success'] and len(r['trace'])==5 and not r['execution_authorized']
