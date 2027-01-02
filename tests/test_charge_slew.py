"""Independent dense cone integration and edge cases."""
import numpy as np
import pytest
from scipy.integrate import quad

from enerqit.charge_windows import ChargeRestriction, audit_charge_slew


def test_hidden_peak():
    r=audit_charge_slew([.8,.8],[1],[1],[],1.2)
    assert r['sample_interpolation']['total_excess_ac_mwh']==0
    assert r['excess_ac_mwh_bounds']==pytest.approx([0,2/15])
    assert r['outcome']=='indeterminate'


def test_zero_rate():
    assert audit_charge_slew([2,2],[1],[1],[],0)['excess_ac_mwh_bounds']==[1,1]


def test_nonnegative_floor():
    assert audit_charge_slew([0,0],[1],[.5],[],2)['excess_ac_mwh_bounds']==pytest.approx([0,.125])


@pytest.mark.parametrize('seed',range(8))
def test_independent_cones(seed):
    rng=np.random.default_rng(seed)
    a,b=rng.uniform(.2,1.5,2)
    rate=abs(b-a)+1
    r=audit_charge_slew([a,b],[1],[1],[ChargeRestriction(.2,.7,.5)],rate)
    def integrate(upper):
        def f(t):
            value=min(a+rate*t,b+rate*(1-t)) if upper else max(0,a-rate*t,b-rate*(1-t))
            cap=.5 if .2<=t<.7 else 1
            return max(0,value-cap)
        return sum(quad(f,left,right,epsabs=1e-10)[0] for left,right in [(0,.2),(.2,.7),(.7,1)])
    assert r['excess_ac_mwh_bounds']==pytest.approx([integrate(False),integrate(True)],abs=1e-8)


@pytest.mark.parametrize('rate',[-1,float('nan'),float('inf'),1e7])
def test_invalid_rate(rate):
    with pytest.raises(ValueError):
        audit_charge_slew([1,1],[1],[1],[],rate)


def test_impossible_samples():
    with pytest.raises(ValueError):
        audit_charge_slew([0,2],[1],[1],[],1)


def test_agent():
    from enerqit.charge_slew_study import run_charge_slew_study
    r=run_charge_slew_study()
    assert r['success'] and len(r['trace'])==5
