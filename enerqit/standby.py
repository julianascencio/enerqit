"""Robust reserve envelopes with continuous standing loss and DC auxiliaries."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np

from enerqit.storage_envelope import ActivationWindow


def _retention_and_exposure(hours, loss_rate_per_hour):
    """Return exact constant-rate retention and forcing exposure in hours."""
    h = np.asarray(hours, float)
    rate = np.asarray(loss_rate_per_hour, float)
    if (rate.shape != h.shape or not np.isfinite(rate).all()
            or np.any(rate < 0) or np.any(rate > 1e6)):
        raise ValueError("Need aligned finite nonnegative loss rates <=1e6/hour")
    if np.any(h > 8760) or np.any(rate * h > 50):
        raise ValueError("Interval hours <=8760 and rate*hours <=50 required")
    retention = np.exp(-rate * h)
    phi = h.copy()
    nonzero = rate > 0
    phi[nonzero] = -np.expm1(-rate[nonzero] * h[nonzero]) / rate[nonzero]
    return retention, phi


def _coefficients(case, auxiliary_dc_mw, loss_rate_per_hour, reserved_dc_mwh):
    n = len(case.hours)
    aux = np.asarray(auxiliary_dc_mw, float)
    rate = np.asarray(loss_rate_per_hour, float)
    h = np.asarray(case.hours)
    if max(np.max(np.abs(case.lower_mw)), np.max(np.abs(case.upper_mw))) > 1e9:
        raise ValueError("Activation magnitude must be <=1e9 MW")
    if any(a.shape != (n,) or not np.isfinite(a).all() or np.any(a < 0)
           or np.any(a > 1e6) for a in (aux, rate)):
        raise ValueError("Need aligned finite nonnegative auxiliary MW and loss rates")
    if (isinstance(reserved_dc_mwh, (bool, np.bool_)) or not np.isscalar(reserved_dc_mwh)
            or not np.isfinite(reserved_dc_mwh) or not 0 <= reserved_dc_mwh <= 1e9):
        raise ValueError("Reserved physical DC energy must be finite and nonnegative")
    a, phi = _retention_and_exposure(h, rate)

    def increment(p):
        p = np.asarray(p)
        u = case.charge_efficiency * np.maximum(-p, 0) - np.maximum(p, 0) / case.discharge_efficiency
        return phi * (u - aux - rate * reserved_dc_mwh)

    low, high = increment(case.upper_mw), increment(case.lower_mw)
    if not np.isfinite(low).all() or not np.isfinite(high).all():
        raise ValueError("Energy arithmetic overflow; rescale inputs")
    return a, low, high, increment


def standby_energy_envelope(
    case: ActivationWindow,
    auxiliary_dc_mw: Sequence[float],
    loss_rate_per_hour: Sequence[float],
    *,
    reserved_dc_mwh: float = 0,
    terminal_usable_dc_mwh: float = 0,
) -> dict:
    """Find initial usable DC MWh guaranteeing every bounded activation path.

    Consecutive UTC elapsed intervals have constant signed AC requests (positive
    discharge), DC auxiliary draw and exponential loss rate k in 1/hour.
    With usable state s and inaccessible physical reserve R, total energy is s+R:
    ds/dt = eta_c*max(-p,0) - max(p,0)/eta_d - auxiliary - k*(s+R).
    Thus s_next = a*s+b, a=exp(-k*h), b=(u-auxiliary-k*R)*(1-a)/k.
    The k=0 limit uses h. Auxiliary loads are supplied on the DC side, not an
    additional AC service request. No DC current or thermal bound is modeled.

    A backward intersection of preimages of [L,U], using the maximum-discharge
    and maximum-charge paths, is necessary and sufficient for robust tracking.
    Intersect with [0, usable capacity] at EVERY boundary. Each continuous
    within-interval state is monotone, so boundary feasibility is sufficient.
    Terminal usable inventory is a lower bound, independent of physical reserve.
    Time and memory are O(n). No solver, probabilistic calibration or quantum run.
    Infeasible results have no admissible initial interval; no tolerance repairs.
    Activation magnitude <=1e9 MW, durations <=8760 h and k*h <=50 bound
    numerical amplification per interval.
    """
    start = perf_counter()
    a, low, high, _ = _coefficients(case, auxiliary_dc_mw, loss_rate_per_hour, reserved_dc_mwh)
    target = terminal_usable_dc_mwh
    if (isinstance(target, (bool, np.bool_)) or not np.isscalar(target)
            or not np.isfinite(target) or not 0 <= target <= case.capacity_dc_mwh):
        raise ValueError("Terminal usable inventory must lie inside usable capacity")
    power = min(case.lower_mw) >= -case.charge_mw and max(case.upper_mw) <= case.discharge_mw
    lower, upper = float(target), float(case.capacity_dc_mwh)
    for i in range(len(a) - 1, -1, -1):
        lower = max(0.0, (lower - low[i]) / a[i])
        upper = min(case.capacity_dc_mwh, (upper - high[i]) / a[i])
        if lower > upper:
            return dict(status="infeasible", initial_lower_dc_mwh=None,
                        initial_upper_dc_mwh=None, failed_boundary=i,
                        power_feasible=bool(power), runtime_s=perf_counter() - start)
    return dict(status="feasible" if power else "infeasible",
                initial_lower_dc_mwh=float(lower) if power else None,
                initial_upper_dc_mwh=float(upper) if power else None,
                failed_boundary=None, power_feasible=bool(power),
                runtime_s=perf_counter() - start)


def audit_standby_activation(
    case: ActivationWindow,
    activation_mw: Sequence[float],
    initial_usable_dc_mwh: float,
    auxiliary_dc_mw: Sequence[float],
    loss_rate_per_hour: Sequence[float],
    *,
    reserved_dc_mwh: float = 0,
) -> dict:
    """Audit requested (not clipped/delivered) trajectory under the same ODE.

    Negative usable states indicate impossible requests. Extrapolation beyond
    capacity is a diagnostic, not simulated physical delivery or unmet AC MWh.
    Returns usable boundary MWh and maximum lower/upper energy violations.
    """
    a, _, _, increment = _coefficients(case, auxiliary_dc_mw, loss_rate_per_hour, reserved_dc_mwh)
    p = np.asarray(activation_mw, float)
    s = initial_usable_dc_mwh
    if (p.shape != (len(case.hours),) or not np.isfinite(p).all()
            or np.any(p < case.lower_mw) or np.any(p > case.upper_mw)):
        raise ValueError("Requests must be inside declared interval bounds")
    if (isinstance(s, (bool, np.bool_)) or not np.isscalar(s)
            or not np.isfinite(s) or not 0 <= s <= case.capacity_dc_mwh):
        raise ValueError("Initial usable energy must lie inside capacity")
    states = [float(s)]
    for retention, b in zip(a, increment(p)):
        s = retention * s + b
        states.append(float(s))
    return dict(requested_usable_dc_mwh=states,
                lower_violation_dc_mwh=max(0.0, -min(states)),
                upper_violation_dc_mwh=max(0.0, max(states) - case.capacity_dc_mwh))


def standby_lp_reference(
    case: ActivationWindow,
    auxiliary_dc_mw: Sequence[float],
    loss_rate_per_hour: Sequence[float],
    *,
    reserved_dc_mwh: float = 0,
    terminal_usable_dc_mwh: float = 0,
) -> dict:
    """Classical LP reference using the same physical transition coefficients.

    Two extreme paths share one initial state. Minimize/maximize that initial
    inventory with explicit state bounds/equalities. At most 128 intervals;
    intended as a transparent small-instance baseline, not an independent physics
    oracle. Tests separately enumerate all paths using matrix exponentials.
    Returns the admissible initial interval and total time for both LP solves.
    """
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix

    start = perf_counter()
    n = len(case.hours)
    if n > 128:
        raise ValueError("LP reference is limited to 128 intervals")
    a, low, high, _ = _coefficients(case, auxiliary_dc_mw, loss_rate_per_hour, reserved_dc_mwh)
    target = terminal_usable_dc_mwh
    if (isinstance(target, (bool, np.bool_)) or not np.isscalar(target)
            or not np.isfinite(target) or not 0 <= target <= case.capacity_dc_mwh):
        raise ValueError("Terminal usable inventory must lie inside usable capacity")
    power = min(case.lower_mw) >= -case.charge_mw and max(case.upper_mw) <= case.discharge_mw
    eq = lil_matrix((2*n, 2*n+1))
    bounds = [(0, case.capacity_dc_mwh)]*(2*n+1)
    bounds[n] = bounds[2*n] = (target, case.capacity_dc_mwh)
    for path in range(2):
        for i in range(n):
            row, col = path*n+i, path*n+i+1
            eq[row, col] = 1
            eq[row, 0 if i == 0 else col-1] = -a[i]
    cost = np.zeros(2*n+1)
    cost[0] = 1
    kwargs = dict(A_eq=eq.tocsr(), b_eq=np.r_[low, high], bounds=bounds, method="highs")
    lower, upper = linprog(cost, **kwargs), linprog(-cost, **kwargs)
    for r in (lower, upper):
        if r.status not in (0, 2):
            raise RuntimeError(f"LP reference failed: {r.message}")
    feasible = power and lower.success and upper.success
    return dict(status="feasible" if feasible else "infeasible",
                initial_lower_dc_mwh=float(lower.x[0]) if feasible else None,
                initial_upper_dc_mwh=float(upper.x[0]) if feasible else None,
                variables=2*n+1, runtime_s=perf_counter()-start)
