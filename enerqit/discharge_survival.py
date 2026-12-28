"""Finite-horizon battery discharge until usable inventory exhaustion."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.standby import _retention_and_exposure


def discharge_survival(
    discharge_ac_mw: Sequence[float], hours: Sequence[float], *,
    initial_usable_dc_mwh: float, discharge_efficiency: float,
    auxiliary_dc_mw: Sequence[float], loss_rate_per_hour: Sequence[float],
    reserved_dc_mwh: float = 0,
    discharge_limit_ac_mw: Sequence[float] | None = None,
) -> dict:
    """Integrate discharge until first exhaustion, then stop service for the horizon.

    Positive interval-constant AC MW is requested discharge (unlike signed AC
    ramp inputs). Durations are consecutive elapsed UTC hours. No recharge,
    recovery, dispatch, degradation, ramp or accreditation model. Optional aligned
    discharge_limit_ac_mw caps AC output in each interval; None preserves unlimited
    output. Limits are finite nonnegative MW <=1e6. They are declared assumptions,
    not inferred thermal/current limits. The actual pre-exhaustion request is
    min(request, limit), so clipping also changes the exhaustion trajectory.
    Initial usable DC MWh exclude inaccessible fixed reserve. Before exhaustion,
    E'=-p/eta-aux-k*(E+R). Aux is DC MW; k is 1/hour, constant per interval.
    After exhaustion service is latched off; reserve/auxiliary dynamics after
    shutdown are outside this model. Zero usable energy remains a bookkeeping
    state, not a model of subsequent reserve depletion or black-start capability.

    Bounds: 1..4096 intervals, 1e-6..8760 h, MW/MWh/rates <=1e6, k*h<=50,
    efficiency in [.01,1]. Uses existing exact retention/exposure coefficients.
    The root is log1p(k*E/d)/k, d=p/eta+aux+k*R, or E/d at k=0. Pure
    exponential decay without constant withdrawal has no finite exhaustion.
    Returns first exhaustion elapsed hours (None if absent), interval delivered
    and unserved AC MWh, nonnegative usable boundary states and runtime. An
    exhaustion exactly at the horizon need not imply unserved energy. Shortfall
    decomposition applies power clipping first: (request-capped)*hours is
    power-limited AC MWh; capped*hours-delivered is exhaustion-related AC MWh.
    This accounting convention sums to total shortfall without double counting,
    including after shutdown; it is not unique causal attribution. O(n).
    """
    start=perf_counter()
    p,h,aux,k=(np.asarray(v,float) for v in
               (discharge_ac_mw,hours,auxiliary_dc_mw,loss_rate_per_hour))
    if (h.ndim!=1 or not 1<=h.size<=4096 or not np.isfinite(h).all()
            or np.any(h<1e-6) or np.any(h>8760)):
        raise ValueError('Bounded positive elapsed hours required')
    for a in (p,aux,k):
        if a.shape!=h.shape or not np.isfinite(a).all() or np.any(a<0) or np.any(a>1e6):
            raise ValueError('Aligned bounded nonnegative power and loss arrays required')
    for v in (initial_usable_dc_mwh,reserved_dc_mwh):
        if isinstance(v,(bool,np.bool_)) or not np.isscalar(v) or not np.isfinite(v) or not 0<=v<=1e6:
            raise ValueError('Bounded nonnegative DC energy required')
    eta=discharge_efficiency
    if isinstance(eta,(bool,np.bool_)) or not np.isscalar(eta) or not np.isfinite(eta) or not .01<=eta<=1:
        raise ValueError('Efficiency fraction in [.01,1] required')
    capped=p.copy()
    if discharge_limit_ac_mw is not None:
        limit=np.asarray(discharge_limit_ac_mw,float)
        if (limit.shape!=h.shape or not np.isfinite(limit).all()
                or np.any(limit<0) or np.any(limit>1e6)):
            raise ValueError('Aligned bounded nonnegative AC discharge limits required')
        capped=np.minimum(p,limit)
    retention,phi=_retention_and_exposure(h,k)
    e=float(initial_usable_dc_mwh)
    first=0. if e==0 else None
    elapsed=0.
    states=[e]
    delivered=[]
    for i,dt in enumerate(h):
        active=0.
        if first is None:
            d=capped[i]/eta+aux[i]+k[i]*reserved_dc_mwh
            hit=np.inf if d==0 else (e/d if k[i]==0 else np.log1p(k[i]*e/d)/k[i])
            active=float(min(dt,hit))
            if hit<=dt:
                first=float(elapsed+hit)
                e=0.
            else:
                e=max(0.,float(retention[i]*e-d*phi[i]))
        delivered.append(float(capped[i]*active))
        states.append(e)
        elapsed+=dt
    requested=p*h
    unserved=np.maximum(0,requested-np.asarray(delivered))
    power_shortfall=(p-capped)*h
    energy_shortfall=np.maximum(0,capped*h-np.asarray(delivered))
    return dict(capped_discharge_ac_mw=capped.tolist(),
        power_limited_unserved_ac_mwh=power_shortfall.tolist(),
        exhaustion_unserved_ac_mwh=energy_shortfall.tolist(),
        total_power_limited_unserved_ac_mwh=float(sum(power_shortfall)),
        total_exhaustion_unserved_ac_mwh=float(sum(energy_shortfall)),
        first_exhaustion_hours=first,usable_boundary_dc_mwh=states,
        delivered_ac_mwh=delivered,unserved_ac_mwh=unserved.tolist(),
        total_requested_ac_mwh=float(sum(requested)),total_delivered_ac_mwh=float(sum(delivered)),
        total_unserved_ac_mwh=float(sum(unserved)),runtime_s=perf_counter()-start)
