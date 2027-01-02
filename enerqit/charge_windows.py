"""Compile declared charging restrictions onto an exact elapsed-time grid."""
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ChargeRestriction:
    """Half-open elapsed UTC-hour window and nonnegative AC import MW cap."""

    start_hour: float
    end_hour: float
    limit_ac_mw: float


def compile_charge_windows(hours: Sequence[float], base_limit_ac_mw: Sequence[float],
                           restrictions: Sequence[ChargeRestriction]) -> dict:
    """Split intervals at restriction endpoints; overlapping caps take minimum.

    Inputs are elapsed hours from a caller-recorded UTC origin, not local clock
    strings. Require 1..4096 intervals, 1..8760 total hours, positive finite
    durations >=1e-6 h, limits <=1e6 MW and <=128 restrictions wholly inside
    the horizon. Return parent indices for repeating interval-constant model
    inputs, exact subinterval caps and conservative unsplit caps. Never average
    a partial restriction. Headroom is available AC MWh, not deliverable energy.
    No grid-stability inference, authorization or equipment dispatch. Existing
    model assumptions must remain valid when repeating each parent's values.
    """
    h=np.asarray(hours,float)
    cap=np.asarray(base_limit_ac_mw,float)
    if (h.ndim!=1 or not 1<=h.size<=4096 or not np.isfinite(h).all()
            or np.any(h<1e-6) or not 1<=sum(h)<=8760):
        raise ValueError('Bounded positive elapsed-hour grid required')
    if cap.shape!=h.shape or not np.isfinite(cap).all() or np.any(cap<0) or np.any(cap>1e6):
        raise ValueError('Aligned bounded nonnegative AC MW caps required')
    if len(restrictions)>128:
        raise ValueError('At most 128 restrictions')
    edges=np.r_[0,np.cumsum(h)]
    for r in restrictions:
        if (not isinstance(r,ChargeRestriction) or
            not np.isfinite([r.start_hour,r.end_hour,r.limit_ac_mw]).all() or
            not 0<=r.start_hour<r.end_hour<=edges[-1] or not 0<=r.limit_ac_mw<=1e6):
            raise ValueError('Valid in-horizon restriction required')
    cuts=np.unique(np.r_[edges,[v for r in restrictions for v in (r.start_hour,r.end_hour)]])
    if np.any(np.diff(cuts)<1e-6):
        raise ValueError('Restriction creates a subinterval shorter than 1e-6 hours')
    parents=np.searchsorted(edges,cuts[:-1],side='right')-1
    limits=cap[parents].copy()
    for r in restrictions:
        active=(cuts[:-1]<r.end_hour)&(cuts[1:]>r.start_hour)
        limits[active]=np.minimum(limits[active],r.limit_ac_mw)
    coarse=cap.copy()
    np.minimum.at(coarse,parents,limits)
    dt=np.diff(cuts)
    return dict(hours=dt.tolist(),parent_index=parents.tolist(),charge_limit_mw=limits.tolist(),
        conservative_charge_limit_mw=coarse.tolist(),
        exact_headroom_ac_mwh=float(limits@dt),conservative_headroom_ac_mwh=float(coarse@h))


def audit_charge_windows(charge_ac_mw: Sequence[float], hours: Sequence[float],
                         base_limit_ac_mw: Sequence[float],
                         restrictions: Sequence[ChargeRestriction]) -> dict:
    """Measure cap exceedance of a prescribed interval-constant AC charging plan.

    Reuse exact endpoint partition and input bounds from compile_charge_windows.
    Charge must be finite, nonnegative, <=1e6 MW and aligned with hours. Return
    raw excess MW, excess AC MWh, duration hours and first excess elapsed hour.
    Overlapping restrictions are counted once under their minimum cap. This is
    an exact floating-point diagnostic with no acceptance tolerance or feasibility
    certificate: energy/SOC, ramp, stability and commercial checks remain separate.
    Does not clip, repair or execute the input schedule. O((N+R)*R) partition work.
    """
    grid=compile_charge_windows(hours,base_limit_ac_mw,restrictions)
    charge=np.asarray(charge_ac_mw,float)
    if (charge.shape!=np.asarray(hours).shape or not np.isfinite(charge).all()
            or np.any(charge<0) or np.any(charge>1e6)):
        raise ValueError('Aligned bounded nonnegative AC charging schedule required')
    p=charge[np.asarray(grid['parent_index'])]
    h=np.asarray(grid['hours'])
    excess=np.maximum(0,p-np.asarray(grid['charge_limit_mw']))
    active=excess>0
    edges=np.r_[0,np.cumsum(h)]
    first=np.flatnonzero(active)
    return dict(grid=grid,charge_ac_mw=p.tolist(),excess_ac_mw=excess.tolist(),
        excess_ac_mwh=(excess*h).tolist(),total_excess_ac_mwh=float(excess@h),
        peak_excess_ac_mw=float(max(excess)),excess_duration_hours=float(sum(h[active])),
        first_excess_hour=float(edges[first[0]]) if first.size else None)


def audit_charge_ramps(boundary_charge_ac_mw: Sequence[float], hours: Sequence[float],
                       base_limit_ac_mw: Sequence[float],
                       restrictions: Sequence[ChargeRestriction]) -> dict:
    """Integrate cap excess for continuous piecewise-linear AC charging ramps.

    Supply N+1 nonnegative finite MW boundary values for N elapsed UTC intervals.
    Reuses compiler bounds and exact restriction partition. Linear interpolation
    is an explicit assumption, not reconstruction of unobserved measured ramps.
    Positive excess is integrated analytically using trapezoids or crossing
    triangles. Peak is the supremum, including limiting boundary values of
    half-open cap windows. Duration excludes zero-excess portions. Returns raw
    diagnostics without tolerance, repair, dispatch or physical certification.
    Does not enforce ramp-rate, SOC, voltage, thermal or commercial constraints.
    """
    grid=compile_charge_windows(hours,base_limit_ac_mw,restrictions)
    p=np.asarray(boundary_charge_ac_mw,float)
    if (p.shape!=(len(hours)+1,) or not np.isfinite(p).all()
            or np.any(p<0) or np.any(p>1e6)):
        raise ValueError('N+1 bounded nonnegative AC MW boundary values required')
    edges=np.r_[0,np.cumsum(hours)]
    cuts=np.r_[0,np.cumsum(grid['hours'])]
    values=np.interp(cuts,edges,p)
    caps=np.asarray(grid['charge_limit_mw'])
    left=values[:-1]-caps
    right=values[1:]-caps
    energy=[]
    duration=[]
    first=None
    for i,(a,b,dt) in enumerate(zip(left,right,grid['hours'],strict=True)):
        if max(a,b)<=0:
            energy.append(0.)
            duration.append(0.)
            continue
        if min(a,b)>=0:
            active=dt
            area=(a+b)*dt/2
            begin=cuts[i]
        else:
            active=dt*max(a,b)/abs(b-a)
            area=max(a,b)*active/2
            begin=cuts[i] if a>0 else cuts[i]+dt-active
        energy.append(float(area))
        duration.append(float(active))
        if first is None:
            first=float(begin)
    return dict(grid=grid,boundary_charge_ac_mw=values.tolist(),
        excess_ac_mwh=energy,total_excess_ac_mwh=float(sum(energy)),
        peak_excess_supremum_ac_mw=float(max(0,max(left),max(right))),
        excess_duration_hours=float(sum(duration)),first_excess_hour=first)


def audit_charge_envelope(lower_boundary_ac_mw: Sequence[float],
                          upper_boundary_ac_mw: Sequence[float],
                          hours: Sequence[float], base_limit_ac_mw: Sequence[float],
                          restrictions: Sequence[ChargeRestriction]) -> dict:
    """Bound excess energy for a pointwise band between linear power envelopes.

    Lower and upper arrays contain N+1 AC MW values, ordered at every boundary.
    Both envelopes are linearly interpolated in elapsed UTC hours. The caller
    must justify containment at ALL times: endpoint measurements alone do not
    imply it. No probabilities, confidence coverage or sensor accuracy inferred.
    Bounds are sharp over all measurable trajectories within this band because
    positive-part excess is monotone and each envelope itself is admissible.
    Correlation, energy budgets or other coupled constraints can make bounds loose.

    Return lower/upper ramp audits and a cap-only screening outcome. A zero upper
    energy bound means no excess of positive duration within the declared band;
    it is not operational certification. Positive lower energy means unavoidable
    excess; otherwise the result is indeterminate. No numerical tolerance applied.
    Complexity and resource limits match two calls to audit_charge_ramps.
    """
    lower=audit_charge_ramps(lower_boundary_ac_mw,hours,base_limit_ac_mw,restrictions)
    upper=audit_charge_ramps(upper_boundary_ac_mw,hours,base_limit_ac_mw,restrictions)
    if np.any(np.asarray(lower_boundary_ac_mw)>np.asarray(upper_boundary_ac_mw)):
        raise ValueError('Lower power envelope must not exceed upper envelope')
    lo=lower['total_excess_ac_mwh']
    hi=upper['total_excess_ac_mwh']
    outcome=('no_positive_duration_excess' if hi==0 else
             'unavoidable_excess' if lo>0 else 'indeterminate')
    return dict(lower=lower,upper=upper,excess_ac_mwh_bounds=[lo,hi],outcome=outcome)


def audit_charge_slew(samples_ac_mw: Sequence[float], hours: Sequence[float],
                      base_limit_ac_mw: Sequence[float],
                      restrictions: Sequence[ChargeRestriction],
                      max_slew_mw_per_hour: float) -> dict:
    """Bound between-sample excess assuming exact samples and a global slew limit.

    For endpoints a,b separated by h, upper power is min(a+rt,b+r(h-t));
    lower is max(0,a-rt,b-r(h-t)). These are attainable Lipschitz envelopes,
    unlike linear interpolation alone. Bounds are sharp for nonnegative paths
    with ``abs(dP/dt)<=r`` almost everywhere and no other coupled constraints.
    Caller must justify exact synchronized samples and the continuous rate limit.
    No sensor accuracy, probability, ramp calibration or certification inferred.

    Require <=512 source intervals, rate finite in [0,1e6] MW/hour and all
    generated power<=1e6 MW. Inherit elapsed UTC grid/restriction bounds; reject
    refined segments below 1e-6 hours. Complexity is the existing envelope audit
    on at most five segments per original interval. No dispatch or repair.
    """
    audit_charge_ramps(samples_ac_mw,hours,base_limit_ac_mw,restrictions)
    r=float(max_slew_mw_per_hour)
    if not np.isfinite(r) or not 0<=r<=1e6 or len(hours)>512:
        raise ValueError('Bounded slew rate and at most 512 intervals required')
    p=np.asarray(samples_ac_mw,float)
    h=np.asarray(hours,float)
    if np.any(np.abs(np.diff(p))>r*h):
        raise ValueError('Samples incompatible with declared slew limit')
    durations=[]
    caps=[]
    lower=[]
    upper=[]
    for i,dt in enumerate(h):
        a,b=p[i:i+2]
        interior=[] if r==0 else [(b-a+r*dt)/(2*r),(a-b+r*dt)/(2*r),a/r,dt-b/r]
        cuts=np.unique([0,dt]+[t for t in interior if 0<t<dt])
        # Coalesce only machine-roundoff duplicates, not genuine short segments.
        eps=16*np.finfo(float).eps*dt
        cuts=np.r_[0, cuts[(cuts>eps)&(cuts<dt-eps)], dt]
        cuts=cuts[np.r_[True,np.diff(cuts)>eps]]
        lo=np.maximum(0,np.maximum(a-r*cuts,b-r*(dt-cuts)))
        hi=np.minimum(a+r*cuts,b+r*(dt-cuts))
        lo[0],lo[-1],hi[0],hi[-1]=a,b,a,b
        lower.extend(lo[:-1].tolist())
        upper.extend(hi[:-1].tolist())
        durations.extend(np.diff(cuts).tolist())
        caps.extend([base_limit_ac_mw[i]]*(len(cuts)-1))
    lower.append(float(p[-1]))
    upper.append(float(p[-1]))
    result=audit_charge_envelope(lower,upper,durations,caps,restrictions)
    result['sample_interpolation']=audit_charge_ramps(samples_ac_mw,hours,base_limit_ac_mw,restrictions)
    result['assumption']='Exact samples, nonnegative continuous paths, declared global Lipschitz rate'
    return result


def audit_charge_bias(samples_ac_mw: Sequence[float], hours: Sequence[float],
                      base_limit_ac_mw: Sequence[float],
                      restrictions: Sequence[ChargeRestriction],
                      max_slew_mw_per_hour: float,
                      bias_lower_mw: float, bias_upper_mw: float) -> dict:
    """Bound cap excess with a common constant additive calibration bias.

    True sample power equals reported power plus b, where one common b lies in
    [bias_lower_mw,bias_upper_mw] for the entire horizon. Constant shifts preserve
    the declared global slew rate. Monotonicity gives sharp energy bounds from
    the lower bias's minimum path and upper bias's maximum path. These bounds
    do NOT describe independent sample noise, timing error or drifting bias.

    Bias endpoints must be finite, ordered, within +/-1e6 MW. All reported and
    shifted endpoint powers must remain in [0,1e6] MW; reject rather than clip.
    Other resource and resolution limits inherit audit_charge_slew. The caller
    must justify both calibration bias and continuous rate; no confidence or
    probability, dispatch, penalty or physical certification is inferred.
    """
    bounds=np.asarray([bias_lower_mw,bias_upper_mw],float)
    if (bounds.shape!=(2,) or not np.isfinite(bounds).all()
            or bounds[0]>bounds[1] or np.any(np.abs(bounds)>1e6)):
        raise ValueError('Finite ordered bounded common bias required')
    p=np.asarray(samples_ac_mw,float)
    reported=audit_charge_slew(p,hours,base_limit_ac_mw,restrictions,max_slew_mw_per_hour)
    lower=audit_charge_slew(p+bounds[0],hours,base_limit_ac_mw,restrictions,max_slew_mw_per_hour)
    upper=audit_charge_slew(p+bounds[1],hours,base_limit_ac_mw,restrictions,max_slew_mw_per_hour)
    lo=lower['excess_ac_mwh_bounds'][0]
    hi=upper['excess_ac_mwh_bounds'][1]
    return dict(reported_reference=reported,lower_bias=lower,upper_bias=upper,
                bias_mw=bounds.tolist(),excess_ac_mwh_bounds=[lo,hi],
                outcome=('no_positive_duration_excess' if hi==0 else
                         'unavoidable_excess' if lo>0 else 'indeterminate'))


def audit_charge_sample_bands(lower_samples_ac_mw: Sequence[float],
                              upper_samples_ac_mw: Sequence[float],
                              hours: Sequence[float], base_limit_ac_mw: Sequence[float],
                              restrictions: Sequence[ChargeRestriction],
                              max_slew_mw_per_hour: float) -> dict:
    """Bound excess for interval-valued samples and a global slew limit.

    Parameters
    ----------
    lower_samples_ac_mw, upper_samples_ac_mw : sequence of float
        N+1 nonnegative AC MW sample bounds. All combinations consistent with
        the slew limit are allowed; no constant-bias correlation is imposed.
    hours : sequence of float
        N elapsed UTC interval durations; origin is caller-recorded.
    base_limit_ac_mw : sequence of float
        N interval-constant AC charging caps.
    restrictions : sequence of ChargeRestriction
        Additional half-open UTC elapsed-hour restrictions.
    max_slew_mw_per_hour : float
        Justified continuous absolute rate bound, not inferred from readings.

    Returns
    -------
    dict
        Tightened sample bounds, extremal audits, sharp excess AC MWh bounds
        and cap-only screening outcome. Forward/backward propagation is O(N);
        integration uses two bounded existing slew audits (N <= 512).

    Notes
    -----
    Lower cones are maximized across every sample, upper cones minimized.
    Two directional passes propagate their endpoint constraints. Feasibility
    requires tightened lower <= upper everywhere; the extremal Lipschitz paths
    are attainable. This is set-membership uncertainty, not statistical
    independence or confidence coverage. Inherits numerical resolution limits;
    nearly infeasible floating-point inputs may be rejected conservatively.
    No dispatch, SOC, thermal, price or stability certification.
    """
    audit_charge_ramps(lower_samples_ac_mw,hours,base_limit_ac_mw,restrictions)
    audit_charge_ramps(upper_samples_ac_mw,hours,base_limit_ac_mw,restrictions)
    low=np.asarray(lower_samples_ac_mw,float).copy()
    high=np.asarray(upper_samples_ac_mw,float).copy()
    rate=float(max_slew_mw_per_hour)
    if (not np.isfinite(rate) or not 0<=rate<=1e6 or len(hours)>512
            or np.any(low>high)):
        raise ValueError('Ordered sample bands and bounded slew required')
    for i,dt in enumerate(hours):
        low[i+1]=max(low[i+1],low[i]-rate*dt)
        high[i+1]=min(high[i+1],high[i]+rate*dt)
    for i in range(len(hours)-1,-1,-1):
        low[i]=max(low[i],low[i+1]-rate*hours[i])
        high[i]=min(high[i],high[i+1]+rate*hours[i])
    if np.any(low>high):
        raise ValueError('No trajectory consistent with sample bands and slew')
    lower=audit_charge_slew(low,hours,base_limit_ac_mw,restrictions,rate)
    upper=audit_charge_slew(high,hours,base_limit_ac_mw,restrictions,rate)
    lo=lower['excess_ac_mwh_bounds'][0]
    hi=upper['excess_ac_mwh_bounds'][1]
    return dict(tightened_lower_ac_mw=low.tolist(),tightened_upper_ac_mw=high.tolist(),
                lower=lower,upper=upper,excess_ac_mwh_bounds=[lo,hi],
                outcome=('no_positive_duration_excess' if hi==0 else
                         'unavoidable_excess' if lo>0 else 'indeterminate'))
