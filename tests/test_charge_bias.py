"""Independent common-bias cone references."""
import numpy as np
import pytest
from scipy.integrate import quad

from enerqit.charge_windows import audit_charge_bias


def test_analytic_bias():
    r=audit_charge_bias([.8,.8],[1],[1],[],1.2,-.1,.1)
    assert r['reported_reference']['excess_ac_mwh_bounds']==pytest.approx([0,2/15])
    assert r['excess_ac_mwh_bounds']==pytest.approx([0,5/24])


def test_constant_bias_zero_slew():
    r=audit_charge_bias([1,1],[1],[1],[],0,.1,.2)
    assert r['excess_ac_mwh_bounds']==pytest.approx([.1,.2])
    assert r['outcome']=='unavoidable_excess'


def test_zero_bias_identity():
    r=audit_charge_bias([.8,.8],[1],[1],[],1.2,0,0)
    assert r['excess_ac_mwh_bounds']==r['reported_reference']['excess_ac_mwh_bounds']


@pytest.mark.parametrize('seed',range(8))
def test_independent_integral(seed):
    rng=np.random.default_rng(seed)
    a,b=rng.uniform(.5,1.5,2)
    rate=abs(a-b)+1
    r=audit_charge_bias([a,b],[1],[1],[],rate,-.2,.3)
    def integral(bias,upper):
        def f(t):
            value=min(a+bias+rate*t,b+bias+rate*(1-t)) if upper else max(0,a+bias-rate*t,b+bias-rate*(1-t))
            return max(0,value-1)
        return quad(f,0,1,epsabs=1e-10)[0]
    assert r['excess_ac_mwh_bounds']==pytest.approx([integral(-.2,False),integral(.3,True)],abs=1e-8)
    interior=integral(.05,True)
    assert r['excess_ac_mwh_bounds'][0]-1e-8<=interior<=r['excess_ac_mwh_bounds'][1]+1e-8


@pytest.mark.parametrize('lo,hi',[(1,0),(float('nan'),1),(-1e7,0),(-2,0),(0,1e6)])
def test_invalid(lo,hi):
    with pytest.raises(ValueError):
        audit_charge_bias([1,1],[1],[1],[],1,lo,hi)


def test_agent():
    from enerqit.charge_bias_study import run_charge_bias_study
    r=run_charge_bias_study()
    assert r['success'] and len(r['trace'])==5


def test_roundoff_coincident_floor_crossings():
    r=audit_charge_bias([.8,.8],[1],[1],[],1.2,-.2,.2)
    assert r['excess_ac_mwh_bounds']==pytest.approx([0,.3])
