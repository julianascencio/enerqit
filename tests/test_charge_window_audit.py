import numpy as np
import pytest

from enerqit.charge_windows import ChargeRestriction as R
from enerqit.charge_windows import audit_charge_windows


def test_averaging_misses_violation():
    r=audit_charge_windows([.5],[1],[1],[R(.5,1,0)])
    assert r['total_excess_ac_mwh']==.25
    assert r['peak_excess_ac_mw']==.5
    assert r['excess_duration_hours']==.5
    assert r['first_excess_hour']==.5


def test_overlap_counted_once_and_base_cap():
    r=audit_charge_windows([2],[1],[1],[R(.25,.75,.5),R(.5,1,0)])
    assert r['total_excess_ac_mwh']==1.625
    assert r['excess_duration_hours']==1
    assert r['first_excess_hour']==0


def test_refined_schedule_and_half_open_end():
    r=audit_charge_windows([1,0,1],[.5,.5,1],[1,1,1],[R(.5,1,0)])
    assert r['total_excess_ac_mwh']==0
    assert r['first_excess_hour'] is None
    assert r['excess_duration_hours']==0


@pytest.mark.parametrize('seed',range(8))
def test_independent_minute_integral(seed):
    rng=np.random.default_rng(seed)
    charge=float(rng.uniform(0,2))
    rows=[R(int(a)/60,int(b)/60,float(c)) for a,b,c in
          [(rng.integers(0,30),rng.integers(31,60),rng.uniform(0,1)) for _ in range(5)]]
    x=[max(0,charge-min([1]+[r.limit_ac_mw for r in rows if r.start_hour<(i+.5)/60<r.end_hour])) for i in range(60)]
    result=audit_charge_windows([charge],[1],[1],rows)
    assert result['total_excess_ac_mwh']==pytest.approx(sum(x)/60)
    assert result['peak_excess_ac_mw']==pytest.approx(max(x))
    assert result['excess_duration_hours']==pytest.approx(sum(v>0 for v in x)/60)


@pytest.mark.parametrize('p',[[],[-1],[np.inf],[np.nan],[[1]],[1,2],[1e6+1]])
def test_invalid_schedule(p):
    with pytest.raises(ValueError):
        audit_charge_windows(p,[1],[1],[])


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.charge_audit_study import run_charge_audit_study
    r=run_charge_audit_study()
    assert r['success'] and len(r['trace'])==5
    assert r['reports']['benchmark_methods']['averaged']['total_excess_ac_mwh']==.25
