"""Recharge independent battery inventories behind a shared gross import cap."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from enerqit.recharge import plan_recharge
from enerqit.standby import _retention_and_exposure, audit_standby_activation
from enerqit.storage_envelope import ActivationWindow, replay_activation


def plan_shared_import(
    assets: Sequence[dict],
    hours: Sequence[float],
    price_eur_mwh: Sequence[float],
    site_import_mw: Sequence[float],
) -> dict:
    """Minimize purchase EUR for simultaneous known asset service obligations.

    Each asset is a plan_recharge keyword dictionary excluding hours/prices.
    AC MW and usable DC MWh; consecutive elapsed UTC hours and EUR/AC MWh.
    Sum of gross charging MW cannot exceed the site cap. Export from another
    battery does NOT offset this cap: no internal energy sharing is modeled.
    All paths are known, not alternative scenarios. Bounds: 1..32 assets,
    at most 4096 asset-interval entries; existing recharge validation applies.
    Optional per-asset auxiliary_dc_mw, loss_rate_per_hour and reserved_dc_mwh
    follow plan_recharge. Rates are continuous 1/hour; reserve is inaccessible
    physical DC MWh excluded from usable inventory, but its losses are funded.
    Exact transitions include losses during charge/service. Known deterministic
    inputs only; no negative prices, network flows, internal sharing or dispatch.
    """
    start = perf_counter()
    if not isinstance(assets, (list, tuple)) or not 1 <= len(assets) <= 32:
        raise ValueError("Expected 1..32 asset dictionaries")
    h, price, cap = [np.asarray(v, float) for v in (hours, price_eur_mwh, site_import_mw)]
    if (
        h.ndim != 1
        or not 1 <= h.size * len(assets) <= 4096
        or cap.shape != h.shape
        or not np.isfinite(cap).all()
        or np.any(cap < 0)
        or np.any(cap > 1e6)
    ):
        raise ValueError("Invalid aligned shared import cap")
    allowed = {
        "discharge_mw",
        "charge_limit_mw",
        "capacity_dc_mwh",
        "initial_dc_mwh",
        "discharge_limit_mw",
        "terminal_dc_mwh",
        "charge_efficiency",
        "discharge_efficiency",
        "auxiliary_dc_mw", "loss_rate_per_hour", "reserved_dc_mwh",
    }
    if any(not isinstance(a, dict) or set(a) - allowed for a in assets):
        raise ValueError("Invalid asset keys")
    individual = [plan_recharge(hours=h, price_eur_mwh=price, **a) for a in assets]
    if any(r["status"] != "optimal" for r in individual):
        return dict(
            status="infeasible",
            reason="individual_asset",
            individual=individual,
            runtime_s=perf_counter() - start,
        )
    m, n = len(assets), len(h)
    width = 2 * n + 1
    eq = lil_matrix((m * n, m * width))
    ub = lil_matrix((n, m * width))
    bounds = []
    rhs = []
    objective = np.zeros(m * width)
    for j, a in enumerate(assets):
        base = j * width
        c = np.asarray(a["charge_limit_mw"])
        d = np.asarray(a["discharge_mw"])
        ec = a.get("charge_efficiency", 0.9)
        ed = a.get("discharge_efficiency", 0.9)
        objective[base : base + n] = h * price
        bounds += list(zip(np.zeros(n), c)) + [(a["initial_dc_mwh"], a["initial_dc_mwh"])]
        bounds += [(0, a["capacity_dc_mwh"])] * (n - 1) + [
            (a.get("terminal_dc_mwh", 0), a["capacity_dc_mwh"])
        ]
        aux = np.zeros(n) if a.get("auxiliary_dc_mw") is None else np.asarray(a["auxiliary_dc_mw"], float)
        rate = np.zeros(n) if a.get("loss_rate_per_hour") is None else np.asarray(a["loss_rate_per_hour"], float)
        retention, phi = _retention_and_exposure(h, rate)
        rhs.extend(-(d / ed + aux + rate * a.get("reserved_dc_mwh", 0)) * phi)
        for t in range(n):
            eq[j * n + t, base + t] = -phi[t] * ec
            eq[j * n + t, base + n + t] = -retention[t]
            eq[j * n + t, base + n + t + 1] = 1
            ub[t, base + t] = 1
    sol = linprog(
        objective,
        A_eq=eq.tocsr(),
        b_eq=rhs,
        A_ub=ub.tocsr(),
        b_ub=cap,
        bounds=bounds,
        method="highs",
    )
    if sol.status == 2:
        return dict(
            status="infeasible",
            reason="shared_import",
            individual=individual,
            runtime_s=perf_counter() - start,
        )
    if not sol.success:
        raise RuntimeError(sol.message)
    schedules = []
    audits = []
    inventories = []
    for j, a in enumerate(assets):
        q = sol.x[j * width : j * width + n]
        signed = np.asarray(a["discharge_mw"]) - q
        case = ActivationWindow(
            signed,
            signed,
            h,
            max(a["charge_limit_mw"]),
            a["discharge_limit_mw"],
            a["capacity_dc_mwh"],
            a.get("charge_efficiency", 0.9),
            a.get("discharge_efficiency", 0.9),
        )
        aux = np.zeros(n) if a.get("auxiliary_dc_mw") is None else np.asarray(a["auxiliary_dc_mw"], float)
        rate = np.zeros(n) if a.get("loss_rate_per_hour") is None else np.asarray(a["loss_rate_per_hour"], float)
        if np.any(aux) or np.any(rate):
            audit = audit_standby_activation(case, signed, a["initial_dc_mwh"], aux, rate,
                                             reserved_dc_mwh=a.get("reserved_dc_mwh", 0))
            states = np.asarray(audit["requested_usable_dc_mwh"])
            if max(audit["lower_violation_dc_mwh"], audit["upper_violation_dc_mwh"]) > 1e-7:
                raise RuntimeError("Asset loss-aware audit failed")
        else:
            audit = replay_activation(case, signed, a["initial_dc_mwh"])
            states = np.asarray(audit["energy_dc_mwh"])
        if (
            audit.get("missed_discharge_ac_mwh", 0) > 1e-7
            or audit.get("missed_absorption_ac_mwh", 0) > 1e-7
            or states[-1] < a.get("terminal_dc_mwh", 0) - 1e-7
            or not np.allclose(states, sol.x[j * width + n : (j + 1) * width], atol=1e-7, rtol=1e-9)
        ):
            raise RuntimeError("Asset physical replay failed")
        if np.any(q < -1e-7) or np.any(q > np.asarray(a["charge_limit_mw"]) + 1e-7):
            raise RuntimeError("Asset charge bounds failed")
        inventories.append(states.tolist())
        schedules.append(q.tolist())
        audits.append(audit)
    total = np.sum(schedules, axis=0)
    if np.any(total > cap + 1e-7):
        raise RuntimeError("Shared import audit failed")
    if not np.isclose(total @ (h * price), sol.fun, atol=1e-7, rtol=1e-9):
        raise RuntimeError("Purchase accounting failed")
    return dict(
        status="optimal",
        energy_dc_mwh=inventories,
        purchase_ac_mwh=float(total @ h),
        charge_mw=schedules,
        site_charge_mw=total.tolist(),
        cost_eur=float(total @ (h * price)),
        individual=individual,
        audits=audits,
        variables=m * width,
        runtime_s=perf_counter() - start,
    )
