import numpy as np
import pytest

from enerqit.charge_windows import ChargeRestriction as R
from enerqit.charge_windows import compile_charge_windows


def test_partial_and_overlap():
    r=compile_charge_windows([1,1],[2,1],[R(.5,1.5,.5),R(.75,1,0)])
    assert r['hours']==[.5,.25,.25,.5,.5]
    assert r['parent_index']==[0,0,0,1,1]
    assert r['charge_limit_mw']==[2,.5,0,.5,1]
    assert r['exact_headroom_ac_mwh']==1.875
    assert r['conservative_charge_limit_mw']==[0,.5]


def test_half_open_and_no_restriction():
    assert compile_charge_windows([1,1],[1,2],[R(0,1,0)])['charge_limit_mw']==[0,2]
    assert compile_charge_windows([1],[2],[])['exact_headroom_ac_mwh']==2


@pytest.mark.parametrize('seed',range(8))
def test_independent_minute_reference(seed):
    rng=np.random.default_rng(seed)
    rows=[R(int(a)/60,int(b)/60,float(c)) for a,b,c in
          [(rng.integers(0,30),rng.integers(31,60),rng.uniform(0,2)) for _ in range(5)]]
    r=compile_charge_windows([1],[2],rows)
    expected=sum(min([2]+[x.limit_ac_mw for x in rows if x.start_hour<(i+.5)/60<x.end_hour]) for i in range(60))/60
    assert r['exact_headroom_ac_mwh']==pytest.approx(expected)
    assert r['conservative_headroom_ac_mwh']<=expected+1e-12


@pytest.mark.parametrize('rows',[[R(-1,1,0)],[R(0,2,0)],[R(1,1,0)],[R(0,1,-1)],[R(0,1,np.nan)],[R(0,1e-8,0)],[R(0,1,0)]*129])
def test_bad_restrictions(rows):
    with pytest.raises(ValueError):
        compile_charge_windows([1],[1],rows)


def test_role():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.charge_windows_study import run_charge_windows_study
    r=run_charge_windows_study()
    assert r['success'] and len(r['trace'])==5
    b=r['reports']['benchmark_methods']
    assert b['unrestricted']['cost_eur']==pytest.approx(20)
    assert b['refined']['cost_eur']==pytest.approx(50)
    assert b['conservative']['cost_eur']==pytest.approx(80)
