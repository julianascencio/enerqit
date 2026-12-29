"""Independent analytic bounds and containment regressions."""
import numpy as np
import pytest
from scipy.integrate import quad

from enerqit.charge_windows import ChargeRestriction, audit_charge_envelope


def test_ambiguous_nominal_pass():
    r=audit_charge_envelope([0,.8],[0,1.2],[1],[1],[])
    assert r['outcome']=='indeterminate'
    assert r['excess_ac_mwh_bounds']==pytest.approx([0,1/60])


@pytest.mark.parametrize('lo,hi,outcome', [([0,0],[1,1],'no_positive_duration_excess'),
    ([2,2],[3,3],'unavoidable_excess'),([0,0],[0,0],'no_positive_duration_excess')])
def test_outcomes(lo,hi,outcome):
    assert audit_charge_envelope(lo,hi,[1],[1],[])['outcome']==outcome


@pytest.mark.parametrize('lo,hi', [([2,0],[1,1]),([0],[1,1]),([0,0],[1,float('nan')]),
                                 ([-1,0],[1,1]),([0,0],[1,1e7])])
def test_invalid(lo,hi):
    with pytest.raises(ValueError):
        audit_charge_envelope(lo,hi,[1],[1],[])


@pytest.mark.parametrize('seed',range(8))
def test_independent_containment(seed):
    rng=np.random.default_rng(seed)
    lo=rng.uniform(0,2,4)
    hi=lo+rng.uniform(0,1,4)
    restrictions=[ChargeRestriction(.4,1.6,.6),ChargeRestriction(1.2,2.7,.8)]
    r=audit_charge_envelope(lo,hi,[1,1,1],[1,1,1],restrictions)
    cuts=[0,.4,1,1.2,1.6,2,2.7,3]
    def integral(values):
        def integrand(t):
            cap=min([1]+[x.limit_ac_mw for x in restrictions if x.start_hour<=t<x.end_hour])
            return max(0,np.interp(t,[0,1,2,3],values)-cap)
        return sum(quad(integrand,a,b,epsabs=1e-10)[0] for a,b in zip(cuts[:-1],cuts[1:]))
    bounds=r['excess_ac_mwh_bounds']
    assert bounds==pytest.approx([integral(lo),integral(hi)],abs=1e-8)
    interior=lo+rng.random(4)*(hi-lo)
    assert bounds[0]-1e-8<=integral(interior)<=bounds[1]+1e-8


def test_agent():
    from enerqit.charge_envelope_study import run_charge_envelope_study
    r=run_charge_envelope_study()
    assert r['success'] and not r['execution_authorized']
