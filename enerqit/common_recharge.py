"""Open-loop recharge across a finite set of mandatory service paths."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from enerqit.recharge import plan_recharge
from enerqit.storage_envelope import ActivationWindow, replay_activation


def plan_common_recharge(
    paths_mw: Sequence[Sequence[float]],
    charge_limit_mw: Sequence[float],
    hours: Sequence[float],
    price_eur_mwh: Sequence[float],
    *,
    capacity_dc_mwh: float,
    initial_dc_mwh: float,
    discharge_limit_mw: float,
    terminal_dc_mwh: float = 0,
    charge_efficiency: float = 0.9,
    discharge_efficiency: float = 0.9,
) -> dict:
    """Minimize purchase EUR for ONE fixed AC charging schedule across all paths.

    Parameters follow :func:`enerqit.recharge.plan_recharge`: elapsed UTC hours,
    AC MW, usable DC MWh and EUR/AC MWh. Paths contain nonnegative mandatory
    discharge. Charging permission must be zero wherever ANY path discharges.
    No probabilities, adaptive recourse, standby losses or dispatch authority.
    Returns a finite-set guarantee only, not out-of-sample reliability.
    At most 64 paths and 4096 path-interval entries; sparse O(paths*intervals).
    Individual perfect-foresight solutions are reported as optimistic bounds.
    """
    start = perf_counter()
    p = np.asarray(paths_mw, float)
    if p.ndim != 2 or not 1 <= p.shape[0] <= 64 or not 1 <= p.size <= 4096:
        raise ValueError("Expected 1..64 paths and at most 4096 entries")
    kw = dict(
        capacity_dc_mwh=capacity_dc_mwh,
        initial_dc_mwh=initial_dc_mwh,
        discharge_limit_mw=discharge_limit_mw,
        terminal_dc_mwh=terminal_dc_mwh,
        charge_efficiency=charge_efficiency,
        discharge_efficiency=discharge_efficiency,
    )
    # Reuse the established input contract and single-path optimistic baseline.
    individual = [plan_recharge(row, charge_limit_mw, hours, price_eur_mwh, **kw) for row in p]
    if any(r["status"] != "optimal" for r in individual):
        return dict(
            status="infeasible",
            reason="individual_path",
            individual=individual,
            runtime_s=perf_counter() - start,
        )
    c, h, price = [np.asarray(v, float) for v in (charge_limit_mw, hours, price_eur_mwh)]
    m, n = p.shape
    count = n + m * (n + 1)
    eq = lil_matrix((m * n, count))
    bounds = list(zip(np.zeros(n), c))
    for j in range(m):
        bounds += [(initial_dc_mwh, initial_dc_mwh)] + [(0, capacity_dc_mwh)] * (n - 1)
        bounds += [(terminal_dc_mwh, capacity_dc_mwh)]
        for t in range(n):
            eq[j * n + t, t] = -h[t] * charge_efficiency
            eq[j * n + t, n + j * (n + 1) + t] = -1
            eq[j * n + t, n + j * (n + 1) + t + 1] = 1
    sol = linprog(
        np.r_[h * price, np.zeros(m * (n + 1))],
        A_eq=eq.tocsr(),
        b_eq=(-p * h / discharge_efficiency).ravel(),
        bounds=bounds,
        method="highs",
    )
    if sol.status == 2:
        return dict(
            status="infeasible",
            reason="no_common_schedule",
            individual=individual,
            runtime_s=perf_counter() - start,
        )
    if not sol.success:
        raise RuntimeError(sol.message)
    q = sol.x[:n]
    audits = []
    for j, row in enumerate(p):
        signed = row - q
        case = ActivationWindow(
            signed,
            signed,
            h,
            float(c.max()),
            discharge_limit_mw,
            capacity_dc_mwh,
            charge_efficiency,
            discharge_efficiency,
        )
        audit = replay_activation(case, signed, initial_dc_mwh)
        states = np.asarray(audit["energy_dc_mwh"])
        if (
            audit["missed_discharge_ac_mwh"] > 1e-7
            or audit["missed_absorption_ac_mwh"] > 1e-7
            or states[-1] < terminal_dc_mwh - 1e-7
            or not np.allclose(states, sol.x[n + j * (n + 1) : n + (j + 1) * (n + 1)], atol=1e-7)
        ):
            raise RuntimeError("Common schedule physical audit failed")
        audits.append(audit)
    return dict(
        status="optimal",
        charge_mw=q.tolist(),
        cost_eur=float(q @ (h * price)),
        individual=individual,
        audits=audits,
        variables=count,
        runtime_s=perf_counter() - start,
    )
