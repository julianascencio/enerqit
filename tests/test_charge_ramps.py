import numpy as np
import pytest
from scipy.integrate import quad

from enerqit.charge_windows import ChargeRestriction as R
from enerqit.charge_windows import audit_charge_ramps, audit_charge_windows


def test_average_misses_triangle():
    r=audit_charge_ramps([0,2],[1],[1],[])
    assert r['total_excess_ac_mwh']==.25
    assert r['excess_duration_hours']==.5
    assert r['first_excess_hour']==.5
    assert r['peak_excess_supremum_ac_mw']==1
    assert audit_charge_windows([1],[1],[1],[])['total_excess_ac_mwh']==0


def test_falling_and_constant():
    assert audit_charge_ramps([2,0],[1],[1],[])['first_excess_hour']==0
    assert audit_charge_ramps([1,1],[1],[1],[])['first_excess_hour'] is None
    a=audit_charge_ramps([.5,.5],[1],[1],[R(.5,1,0)])
    assert a['total_excess_ac_mwh']==.25
    assert a['first_excess_hour']==.5


def test_restriction_crosses_parent_and_half_open():
    r=audit_charge_ramps([0,2,0],[1,1],[2,2],[R(.5,1.5,1)])
    assert r['total_excess_ac_mwh']==.5
    assert r['excess_duration_hours']==1
    assert r['first_excess_hour']==.5


@pytest.mark.parametrize('seed',range(8))
def test_independent_quadrature(seed):
    rng=np.random.default_rng(seed)
    p=rng.uniform(0,3,4)
    caps=rng.uniform(.2,2,3)
    rows=[R(.25,1.5,.4),R(1,2.75,.8)]
    r=audit_charge_ramps(p,[1]*3,caps,rows)
    cuts=[0,.25,1,1.5,2,2.75,3]
    expected=0
    for lo,hi in zip(cuts[:-1],cuts[1:],strict=True):
        mid=(lo+hi)/2
        cap=min([caps[int(mid)]]+[x.limit_ac_mw for x in rows if x.start_hour<=mid<x.end_hour])
        val,_=quad(lambda t:max(0,float(np.interp(t,[0,1,2,3],p))-cap),lo,hi,epsabs=1e-10)
        expected+=val
    assert r['total_excess_ac_mwh']==pytest.approx(expected,abs=1e-8)


@pytest.mark.parametrize('p',[[],[1],[-1,0],[0,np.nan],[0,np.inf],[[0,1]],[0,1e6+1]])
def test_bad_boundaries(p):
    with pytest.raises(ValueError):
        audit_charge_ramps(p,[1],[1],[])


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.charge_ramps_study import run_charge_ramps_study
    r=run_charge_ramps_study()
    assert r['success'] and len(r['trace'])==5
    assert r['reports']['benchmark_methods']['ramp']['total_excess_ac_mwh']==.25
