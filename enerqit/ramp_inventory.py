"""Continuous inventory audit for piecewise-linear net DC power, without dispatch."""

from collections.abc import Sequence
from math import exp, expm1
from time import perf_counter

import numpy as np
from scipy.optimize import brentq


def audit_ramp_inventory(
    net_dc_mw: Sequence[float],
    hours: Sequence[float],
    *,
    initial_dc_mwh: float,
    capacity_dc_mwh: float,
    loss_rate_per_hour: Sequence[float] | None = None,
    reserved_dc_mwh: float = 0,
) -> dict:
    """Audit all extrema of usable energy under linearly interpolated DC power.

    ``net_dc_mw`` has n+1 instantaneous boundary values: positive injects energy,
    negative withdraws it. ``hours`` has n positive elapsed UTC durations. These
    are NOT interval means or raw AC setpoints. Conversion and auxiliaries must
    already be accounted for by the caller in the DC forcing. Within interval i,
    dE/dt = u0 + (u1-u0)*t/h - k*(E+R). k is constant per interval; inaccessible
    reserve R loses energy too. Capacity and initial energy exclude R.

    Reports boundary energies, interval extrema and their elapsed times (hours
    from the beginning of each interval), lower/upper violations and an endpoint
    ablation. No clipping, replenishment, optimizer or equipment command occurs.
    Feasible means both modeled violations <= 1e-8 DC MWh; it is not certification.
    Inputs: 1..4096 intervals, 1e-6..8760 h, abs(MW), MWh, k <=1e6,
    k*h <=50. Computation/storage are O(n), with at most one bounded root per
    interval. Extrapolated negative inventory is diagnostic, not physical delivery.
    """
    start = perf_counter()
    u, h = np.asarray(net_dc_mw, float), np.asarray(hours, float)
    if (h.ndim != 1 or not 1 <= h.size <= 4096 or u.shape != (h.size + 1,)
            or not np.isfinite(u).all() or not np.isfinite(h).all()
            or np.any(abs(u) > 1e6) or np.any(h < 1e-6) or np.any(h > 8760)):
        raise ValueError('Finite boundary DC MW and bounded positive interval hours required')
    k = np.zeros_like(h) if loss_rate_per_hour is None else np.asarray(loss_rate_per_hour, float)
    if (k.shape != h.shape or not np.isfinite(k).all() or np.any(k < 0)
            or np.any(k > 1e6) or np.any(k*h > 50)):
        raise ValueError('One finite nonnegative bounded loss rate per interval required')
    for value in (initial_dc_mwh, capacity_dc_mwh, reserved_dc_mwh):
        if (isinstance(value, (bool, np.bool_)) or not np.isscalar(value)
                or not np.isfinite(value) or not 0 <= value <= 1e6):
            raise ValueError('Finite nonnegative bounded DC MWh values required')
    if initial_dc_mwh > capacity_dc_mwh:
        raise ValueError('Initial usable inventory exceeds usable capacity')

    boundaries = [float(initial_dc_mwh)]
    minima, maxima, min_times, max_times = [], [], [], []
    for i, duration in enumerate(h):
        rate, slope, e0 = float(k[i]), float((u[i+1]-u[i])/duration), boundaries[-1]
        v0 = float(u[i]) - rate*(e0+reserved_dc_mwh)

        def state(t: float) -> float:
            x = rate*t
            phi = t if rate == 0 else -expm1(-x)/rate
            # Avoid cancellation in (t-phi)/rate as k -> 0.
            psi = (t*t*(.5-x/6+x*x/24-x**3/120+x**4/720)
                   if x < 1e-3 else (t-phi)/rate)
            return e0*exp(-x) + (float(u[i])-rate*reserved_dc_mwh)*phi + slope*psi

        def velocity(t: float) -> float:
            phi = t if rate == 0 else -expm1(-rate*t)/rate
            return v0*exp(-rate*t)+slope*phi

        end = state(float(duration))
        values, times = [e0, end], [0., float(duration)]
        vend = velocity(float(duration))
        # v' = b-k*v: v is monotone or constant, hence E has at most one
        # interior stationary point. Endpoint roots are already included.
        if (v0 < 0 < vend) or (vend < 0 < v0):
            fraction = brentq(lambda z: velocity(z*duration), 0., 1., xtol=1e-14)
            t = float(fraction*duration)
            values.append(state(t))
            times.append(t)
        low, high = int(np.argmin(values)), int(np.argmax(values))
        minima.append(float(values[low]))
        maxima.append(float(values[high]))
        min_times.append(times[low])
        max_times.append(times[high])
        boundaries.append(float(end))
    lower, upper = max(0., -min(minima)), max(0., max(maxima)-capacity_dc_mwh)
    endpoint_lower = max(0., -min(boundaries))
    endpoint_upper = max(0., max(boundaries)-capacity_dc_mwh)
    return dict(boundary_dc_mwh=boundaries, minimum_dc_mwh=minima,
                maximum_dc_mwh=maxima, minimum_at_hours=min_times,
                maximum_at_hours=max_times, lower_violation_dc_mwh=lower,
                upper_violation_dc_mwh=upper, feasible=lower <= 1e-8 and upper <= 1e-8,
                endpoint_lower_violation_dc_mwh=endpoint_lower,
                endpoint_upper_violation_dc_mwh=endpoint_upper,
                endpoint_feasible=endpoint_lower <= 1e-8 and endpoint_upper <= 1e-8,
                feasibility_tolerance_dc_mwh=1e-8, runtime_s=perf_counter()-start)
