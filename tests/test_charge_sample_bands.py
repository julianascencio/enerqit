"""Independent global-cone quadrature for uncertain samples."""
import numpy as np
import pytest
from scipy.integrate import quad

from enerqit.charge_windows import audit_charge_sample_bands


def test_propagation():
    r=audit_charge_sample_bands([0,0,0],[.5,2,.5],[1,1],[.5,.5],[],.5)
    assert r['tightened_upper_ac_mw']==[.5,1,.5]
    assert r['excess_ac_mwh_bounds']==pytest.approx([0,.5])


@pytest.mark.parametrize('seed',range(8))
def test_global_cones(seed):
    rng=np.random.default_rng(seed)
    low=rng.integers(0,3,5)/4
    high=low+1
    times=np.arange(5)
    r=audit_charge_sample_bands(low,high,[1]*4,[.75]*4,[],.5)
    lo=quad(lambda t:max(0,max(0,np.max(low-.5*abs(times-t)))-.75),0,4,points=times)[0]
    hi=quad(lambda t:max(0,np.min(high+.5*abs(times-t))-.75),0,4,points=times,epsabs=1e-9)[0]
    assert r['excess_ac_mwh_bounds']==pytest.approx([lo,hi],abs=1e-7)


def test_nonlocal_infeasible():
    with pytest.raises(ValueError,match='No trajectory'):
        audit_charge_sample_bands([0,0,3],[0,4,3],[1,1],[1,1],[],1)


def test_zero_rate_intersection():
    r=audit_charge_sample_bands([0,.5],[1,2],[1],[.25],[],0)
    assert r['excess_ac_mwh_bounds']==pytest.approx([.25,.75])


@pytest.mark.parametrize('low,high,rate',[([1,0],[0,1],1),([-1,0],[1,1],1),([0,0],[1,1],-1),([0,0],[1,1],float('nan'))])
def test_invalid(low,high,rate):
    with pytest.raises(ValueError):
        audit_charge_sample_bands(low,high,[1],[1],[],rate)


def test_agent():
    from enerqit.charge_sample_bands_study import run_charge_sample_bands_study
    r=run_charge_sample_bands_study()
    assert r['success'] and len(r['trace'])==5
