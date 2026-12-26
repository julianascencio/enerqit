"""Minimum-cost recharge between mandatory battery service intervals."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from enerqit.standby import _retention_and_exposure, audit_standby_activation
from enerqit.storage_envelope import ActivationWindow, replay_activation


def plan_recharge(
    discharge_mw: Sequence[float],
    charge_limit_mw: Sequence[float],
    hours: Sequence[float],
    price_eur_mwh: Sequence[float],
    *,
    capacity_dc_mwh: float,
    initial_dc_mwh: float,
    discharge_limit_mw: float,
    terminal_dc_mwh: float = 0,
    allow_negative_prices: bool = False,
    terminal_max_dc_mwh: float | None = None,
    auxiliary_dc_mw: Sequence[float] | None = None,
    loss_rate_per_hour: Sequence[float] | None = None,
    reserved_dc_mwh: float = 0,
    charge_efficiency: float = 0.9,
    discharge_efficiency: float = 0.9,
) -> dict:
    """Minimize recharge purchase EUR while exactly delivering mandatory AC MW.

    Consecutive piecewise-constant UTC intervals, elapsed hours. Usable DC MWh
    exclude minimum SOC and other reservations. Import limits must be zero in
    every positive-discharge interval: split mixed intervals explicitly. All
    costs are nonnegative by default. Explicit allow_negative_prices=True admits
    bounded signed purchase EUR/MWh; negative cost is a modeled purchase credit.
    Terminal inventory is a lower bound, not a value credited as revenue. Optional
    terminal_max_dc_mwh adds an upper bound (default capacity). Equal terminal
    bounds enforce an exact inventory obligation. No sale/salvage credit is used.
    Returns optimal/infeasible status, AC charging MW, DC states, purchase MWh,
    cost EUR and an independent replay audit. Perfect foresight; no startup,
    ramp, degradation, network model or dispatch authorization.
    Optional auxiliary_dc_mw is aligned nonnegative DC consumption in every
    interval, including idle/charging/service intervals. It consumes inventory
    independently of inverter AC service power. None means zero (legacy model).
    Auxiliary-aware audit reports an unclipped requested trajectory, validated
    feasible before returning; the legacy zero-auxiliary audit is unchanged.
    Optional loss_rate_per_hour is a continuous exponential decay rate k (1/hour),
    not a per-interval lost fraction. With inaccessible physical DC reserve R,
    ds/dt = eta_c*q - d/eta_d - auxiliary - k*(s+R). Exact transitions are
    s_next = exp(-k*h)*s + phi*(eta_c*q-d/eta_d-auxiliary-k*R), where
    phi = -expm1(-k*h)/k (h at k=0). Loss applies during charging too.
    Constant inputs make each within-interval state monotone, so endpoints suffice.
    None means zero losses; R is excluded from usable capacity/initial/terminal
    inventory but its losses must be replenished. Rates <=1e6/hour and k*h<=50.
    Return standing_loss_dc_mwh by analytic integration, avoiding cancellation
    in subtraction of large inventory totals. State/LP precision is unchanged.
    Bounds: 1..8760 intervals, powers/energy <=1e6, durations 1e-6..8760 hours,
    absolute prices <=1e7 EUR/MWh, efficiencies .01..1. Sparse O(n) LP.
    """
    start = perf_counter()
    if type(allow_negative_prices) is not bool:
        raise ValueError("allow_negative_prices must be bool")
    d, c, h, price = [
        np.asarray(x, float) for x in (discharge_mw, charge_limit_mw, hours, price_eur_mwh)
    ]
    if (
        d.ndim != 1
        or not 1 <= d.size <= 8760
        or any(x.shape != d.shape or not np.isfinite(x).all() for x in (c, h, price, d))
        or np.any(d < 0)
        or np.any(c < 0)
        or np.any(d > 1e6)
        or np.any(c > 1e6)
        or np.any(h < 1e-6)
        or np.any(h > 8760)
        or (not allow_negative_prices and np.any(price < 0))
        or np.any(np.abs(price) > 1e7)
        or np.any((d > 0) & (c > 0))
    ):
        raise ValueError("Invalid aligned service, recharge, hour or price inputs")
    aux = np.zeros_like(d) if auxiliary_dc_mw is None else np.asarray(auxiliary_dc_mw, float)
    if aux.shape != d.shape or not np.isfinite(aux).all() or np.any(aux < 0) or np.any(aux > 1e6):
        raise ValueError("Auxiliary DC MW must be aligned, finite and in [0, 1e6]")
    rate = np.zeros_like(d) if loss_rate_per_hour is None else np.asarray(loss_rate_per_hour, float)
    retention, phi = _retention_and_exposure(h, rate)
    for v in (capacity_dc_mwh, initial_dc_mwh, terminal_dc_mwh, discharge_limit_mw,
              reserved_dc_mwh):
        if (
            isinstance(v, (bool, np.bool_))
            or not np.isscalar(v)
            or not np.isfinite(v)
            or not 0 <= v <= 1e6
        ):
            raise ValueError("Invalid usable DC energy or discharge bound")
    for v in (charge_efficiency, discharge_efficiency):
        if (
            isinstance(v, (bool, np.bool_))
            or not np.isscalar(v)
            or not np.isfinite(v)
            or not 0.01 <= v <= 1
        ):
            raise ValueError("Efficiency must be in .01..1")
    if max(initial_dc_mwh, terminal_dc_mwh) > capacity_dc_mwh:
        raise ValueError("Inventory outside usable capacity")
    terminal_max = capacity_dc_mwh if terminal_max_dc_mwh is None else terminal_max_dc_mwh
    if (
        isinstance(terminal_max, (bool, np.bool_))
        or not np.isscalar(terminal_max)
        or not np.isfinite(terminal_max)
        or not terminal_dc_mwh <= terminal_max <= capacity_dc_mwh
    ):
        raise ValueError("Invalid terminal inventory upper bound")
    if np.any(d > discharge_limit_mw):
        return {
            "status": "infeasible",
            "reason": "discharge_power",
            "runtime_s": perf_counter() - start,
        }
    n = len(d)
    a = lil_matrix((n, 2 * n + 1))
    for t in range(n):
        a[t, t] = -phi[t] * charge_efficiency
        a[t, n + t] = -retention[t]
        a[t, n + t + 1] = 1
    bounds = list(zip(np.zeros(n), c)) + [(initial_dc_mwh, initial_dc_mwh)]
    bounds += [(0, capacity_dc_mwh)] * (n - 1) + [(terminal_dc_mwh, terminal_max)]
    sol = linprog(
        np.r_[h * price, np.zeros(n + 1)],
        A_eq=a.tocsr(),
        b_eq=-(d / discharge_efficiency + aux + rate * reserved_dc_mwh) * phi,
        bounds=bounds,
        method="highs",
    )
    if sol.status == 2:
        return {
            "status": "infeasible",
            "reason": "energy_or_recharge",
            "runtime_s": perf_counter() - start,
        }
    if not sol.success:
        raise RuntimeError(sol.message)
    q = sol.x[:n]
    signed = d - q
    case = ActivationWindow(
        tuple(signed),
        tuple(signed),
        tuple(h),
        float(c.max()),
        discharge_limit_mw,
        capacity_dc_mwh,
        charge_efficiency,
        discharge_efficiency,
    )
    if np.any(aux) or np.any(rate):
        replay = audit_standby_activation(
            case, signed, initial_dc_mwh, aux, rate, reserved_dc_mwh=reserved_dc_mwh
        )
        states = np.asarray(replay["requested_usable_dc_mwh"])
        if max(replay["lower_violation_dc_mwh"], replay["upper_violation_dc_mwh"]) > 1e-7:
            raise RuntimeError("Auxiliary energy feasibility audit failed")
    else:
        replay = replay_activation(case, signed, initial_dc_mwh)
        states = np.asarray(replay["energy_dc_mwh"])
    cost = float(q @ (h * price))
    if (
        np.any(q < -1e-7)
        or np.any(q > c + 1e-7)
        or replay.get("missed_discharge_ac_mwh", 0) > 1e-7
        or replay.get("missed_absorption_ac_mwh", 0) > 1e-7
        or states[-1] < terminal_dc_mwh - 1e-7
        or states[-1] > terminal_max + 1e-7
        or not np.allclose(states, sol.x[n:], atol=1e-7, rtol=1e-9)
        or not np.isclose(cost, sol.fun, atol=1e-7, rtol=1e-9)
    ):
        raise RuntimeError("Independent activation or accounting audit failed")
    # Integrate k*(s+R) directly rather than subtracting large inventory totals.
    # For constant forcing u, loss=(s+R)*(1-exp(-x))+u*h*(1-phi/h).
    # The second factor needs a Taylor expansion near zero to avoid cancellation.
    x = rate * h
    forcing = charge_efficiency * q - d / discharge_efficiency - aux
    factor = np.zeros(n)
    small = (x > 0) & (x < 1e-4)
    z = x[small]
    factor[small] = z * (0.5 + z * (-1/6 + z * (1/24 - z/120)))
    other = x >= 1e-4
    factor[other] = 1 + np.expm1(-x[other]) / x[other]
    standing_loss = float(np.sum(
        (states[:-1] + reserved_dc_mwh) * (-np.expm1(-x)) + forcing * h * factor
    ))
    if standing_loss < -1e-7:
        raise RuntimeError("Negative standing-loss energy in mass balance")
    return {
        "status": "optimal",
        "charge_mw": q.tolist(),
        "energy_dc_mwh": states.tolist(),
        "purchase_ac_mwh": float(q @ h),
        "cost_eur": cost,
        "audit": replay,
        "auxiliary_dc_mwh": float(aux @ h),
        "standing_loss_dc_mwh": standing_loss,
        "variables": 2 * n + 1,
        "runtime_s": perf_counter() - start,
    }
