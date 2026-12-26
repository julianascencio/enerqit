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
