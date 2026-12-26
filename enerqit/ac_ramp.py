"""Sign-aware conversion of instantaneous AC ramps to battery inventory."""

from collections.abc import Sequence

import numpy as np

from enerqit.ramp_inventory import audit_ramp_inventory


def audit_ac_ramp(
    net_ac_mw: Sequence[float], hours: Sequence[float], *,
    charge_efficiency: float, discharge_efficiency: float,
    initial_dc_mwh: float, capacity_dc_mwh: float,
    auxiliary_dc_mw: float = 0, reserved_dc_mwh: float = 0,
    loss_rate_per_hour: Sequence[float] | None = None,
) -> dict:
    """Split AC ramps at zero before applying directional converter efficiency.

    Positive instantaneous AC MW means charging; negative means discharge.
    DC forcing is eta_c*max(p,0)+min(p,0)/eta_d-aux. Efficiencies and DC
    auxiliaries are constant over the horizon; loss rates are interval-constant.
    Input durations are elapsed UTC hours, not timestamps or sample averages.
    At most 2048 original intervals; splitting produces at most 4096 segments.
    Every resulting segment must be >=1e-6 h; near-boundary crossings below this
    resolution are rejected, never silently dropped. The DC audit's other bounds
    apply after conversion. No power clipping, optimizer or physical dispatch.

    Returns the DC audit with refined boundary times, original-boundary indices,
    AC/DC endpoint vectors and interval durations. Extrema times in the audit
    remain relative to each refined segment. Infeasible inventory extrapolation
    is diagnostic only; no physical operation or field certification is implied.
    """
    p, h = np.asarray(net_ac_mw, float), np.asarray(hours, float)
    if (h.ndim != 1 or not 1 <= h.size <= 2048 or p.shape != (h.size+1,)
            or not np.isfinite(p).all() or not np.isfinite(h).all()
            or np.any(abs(p)>1e6) or np.any(h<1e-6) or np.any(h>8760)):
        raise ValueError('Bounded instantaneous AC boundary MW and elapsed hours required')
    for eta in (charge_efficiency, discharge_efficiency):
        if isinstance(eta, (bool, np.bool_)) or not np.isscalar(eta) or not np.isfinite(eta) or not .01 <= eta <= 1:
            raise ValueError('Efficiencies must be finite fractions in [0.01,1]')
    if not np.isscalar(auxiliary_dc_mw) or not np.isfinite(auxiliary_dc_mw) or not 0 <= auxiliary_dc_mw <= 1e6:
        raise ValueError('Auxiliary DC MW must be finite and nonnegative')
    k = np.zeros_like(h) if loss_rate_per_hour is None else np.asarray(loss_rate_per_hour, float)
    if k.shape != h.shape or not np.isfinite(k).all() or np.any(k<0) or np.any(k*h>50):
        raise ValueError('One bounded nonnegative loss rate per original interval required')
    power, durations, rates, indices = [float(p[0])], [], [], [0]
    for i, duration in enumerate(h):
        if (p[i]<0<p[i+1]) or (p[i+1]<0<p[i]):
            first = float(duration*abs(p[i])/(abs(p[i])+abs(p[i+1])))
            durations.extend([first, float(duration-first)])
            rates.extend([float(k[i])]*2)
            power.extend([0., float(p[i+1])])
        else:
            durations.append(float(duration))
            rates.append(float(k[i]))
            power.append(float(p[i+1]))
        indices.append(len(power)-1)
    q = np.asarray(power)
    dc = charge_efficiency*np.maximum(q,0)+np.minimum(q,0)/discharge_efficiency-auxiliary_dc_mw
    audit = audit_ramp_inventory(dc, durations, initial_dc_mwh=initial_dc_mwh,
                                capacity_dc_mwh=capacity_dc_mwh, reserved_dc_mwh=reserved_dc_mwh,
                                loss_rate_per_hour=rates)
    return dict(audit=audit, net_ac_mw=power, net_dc_mw=dc.tolist(), hours=durations,
                boundary_elapsed_hours=np.r_[0,np.cumsum(durations)].tolist(),
                original_boundary_indices=indices)
