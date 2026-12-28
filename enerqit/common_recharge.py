"""Open-loop recharge across a finite set of mandatory service paths."""

from collections.abc import Sequence
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from enerqit.recharge import plan_recharge
from enerqit.standby import _retention_and_exposure, audit_standby_activation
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
    auxiliary_dc_mw: Sequence[float] | None = None,
    auxiliary_paths_dc_mw: Sequence[Sequence[float]] | None = None,
    loss_rate_per_hour: Sequence[float] | None = None,
    loss_rate_paths_per_hour: Sequence[Sequence[float]] | None = None,
    charge_step_limit_mw: Sequence[float] | None = None,
    previous_charge_mw: float = 0,
    reserved_dc_mwh: float = 0,
    charge_efficiency: float = 0.9,
    discharge_efficiency: float = 0.9,
) -> dict:
    """Minimize purchase EUR for ONE fixed AC charging schedule across all paths.

    Parameters follow :func:`enerqit.recharge.plan_recharge`: elapsed UTC hours,
    AC MW, usable DC MWh and EUR/AC MWh. Paths contain nonnegative mandatory
    discharge. Charging permission must be zero wherever ANY path discharges.
    Optional aligned auxiliary DC MW, continuous loss rate (1/hour), and
    inaccessible physical reserve DC MWh follow plan_recharge. These inputs are
    identical across paths by default. Alternatively auxiliary_paths_dc_mw
    supplies one aligned auxiliary row per service path, jointly specifying that
    scenario. It is mutually exclusive with auxiliary_dc_mw. Similarly,
    loss_rate_paths_per_hour supplies paired rate rows, mutually exclusive with
    loss_rate_per_hour. Reserve and efficiencies remain common. All declared scenario inventories must satisfy both bounds;
    largest auxiliaries alone need not protect against overflow in another path. Each path has
    its own inventory, but every path shares exactly the same charging controls.
    Exact constant-input transitions include losses during charge and service.
    Optional charge_step_limit_mw[t] bounds abs(q[t]-q[t-1]), with
    q[-1]=previous_charge_mw. Units are MW per boundary, NOT MW/hour.
    No post-horizon transition is imposed. These are discrete charging-setpoint
    limits, not continuous slew dynamics or limits on net discharge changes.
    Individual solutions relax these limits as well as common-control constraints.
    No probabilities, adaptive recourse or dispatch authority.
    Returns a finite-set guarantee only, not out-of-sample reliability.
    At most 64 paths and 4096 path-interval entries; sparse O(paths*intervals).
    Individual perfect-foresight solutions are reported as optimistic bounds.
    """
    start = perf_counter()
    p = np.asarray(paths_mw, float)
    if p.ndim != 2 or not 1 <= p.shape[0] <= 64 or not 1 <= p.size <= 4096:
        raise ValueError("Expected 1..64 paths and at most 4096 entries")
    if not np.isfinite(previous_charge_mw) or not 0 <= previous_charge_mw <= 1e6:
        raise ValueError("Previous charge must be finite within 0..1e6 MW")
    step = None if charge_step_limit_mw is None else np.asarray(charge_step_limit_mw, float)
    if step is None:
        if previous_charge_mw != 0:
            raise ValueError("Previous charge requires step limits")
    elif (step.shape != (p.shape[1],) or not np.isfinite(step).all()
          or np.any(step < 0) or np.any(step > 1e6)):
        raise ValueError("Step limits must be aligned finite MW within 0..1e6")
    if auxiliary_paths_dc_mw is not None:
        if auxiliary_dc_mw is not None:
            raise ValueError("Specify shared auxiliaries or per-path auxiliaries, not both")
        aux_paths = np.asarray(auxiliary_paths_dc_mw, float)
        if aux_paths.shape != p.shape:
            raise ValueError("Auxiliary paths must match service path shape")
    else:
        shared_aux = np.zeros(p.shape[1]) if auxiliary_dc_mw is None else np.asarray(auxiliary_dc_mw, float)
        if shared_aux.shape != (p.shape[1],):
            raise ValueError("Shared auxiliaries must be aligned")
        aux_paths = np.broadcast_to(shared_aux, p.shape)
    if loss_rate_paths_per_hour is not None:
        if loss_rate_per_hour is not None:
            raise ValueError("Specify shared loss rates or per-path rates, not both")
        rates = np.asarray(loss_rate_paths_per_hour, float)
        if rates.shape != p.shape:
            raise ValueError("Loss-rate paths must match service path shape")
    else:
        shared_rate = np.zeros(p.shape[1]) if loss_rate_per_hour is None else np.asarray(loss_rate_per_hour, float)
        if shared_rate.shape != (p.shape[1],):
            raise ValueError("Shared loss rates must be aligned")
        rates = np.broadcast_to(shared_rate, p.shape)
    kw = dict(
        capacity_dc_mwh=capacity_dc_mwh,
        initial_dc_mwh=initial_dc_mwh,
        discharge_limit_mw=discharge_limit_mw,
        terminal_dc_mwh=terminal_dc_mwh,
        charge_efficiency=charge_efficiency,
        discharge_efficiency=discharge_efficiency,
        reserved_dc_mwh=reserved_dc_mwh,
    )
    # Reuse the established input contract and single-path optimistic baseline.
    individual = [plan_recharge(row, charge_limit_mw, hours, price_eur_mwh,
                                auxiliary_dc_mw=aux_paths[j], loss_rate_per_hour=rates[j], **kw) for j, row in enumerate(p)]
    if any(r["status"] != "optimal" for r in individual):
        return dict(
            status="infeasible",
            reason="individual_path",
            individual=individual,
            runtime_s=perf_counter() - start,
        )
    c, h, price = [np.asarray(v, float) for v in (charge_limit_mw, hours, price_eur_mwh)]
    m, n = p.shape
    transitions = [_retention_and_exposure(h, rate) for rate in rates]
    retention = np.asarray([x[0] for x in transitions])
    phi = np.asarray([x[1] for x in transitions])
    count = n + m * (n + 1)
    eq = lil_matrix((m * n, count))
    bounds = list(zip(np.zeros(n), c))
    for j in range(m):
        bounds += [(initial_dc_mwh, initial_dc_mwh)] + [(0, capacity_dc_mwh)] * (n - 1)
        bounds += [(terminal_dc_mwh, capacity_dc_mwh)]
        for t in range(n):
            eq[j * n + t, t] = -phi[j, t] * charge_efficiency
            eq[j * n + t, n + j * (n + 1) + t] = -retention[j, t]
            eq[j * n + t, n + j * (n + 1) + t + 1] = 1
    ub = rhs = None
    if step is not None:
        ub = lil_matrix((2*n, count))
        rhs = np.repeat(step, 2)
        for t in range(n):
            ub[2*t, t], ub[2*t+1, t] = 1, -1
            if t:
                ub[2*t, t-1], ub[2*t+1, t-1] = -1, 1
            else:
                rhs[0] += previous_charge_mw
                rhs[1] -= previous_charge_mw
        ub = ub.tocsr()
    sol = linprog(
        np.r_[h * price, np.zeros(m * (n + 1))],
        A_eq=eq.tocsr(),
        A_ub=ub, b_ub=rhs,
        b_eq=(-(p / discharge_efficiency + aux_paths + rates * reserved_dc_mwh) * phi).ravel(),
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
    if step is not None and np.any(np.abs(np.diff(np.r_[previous_charge_mw, q])) > step + 1e-7):
        raise RuntimeError("Charging setpoint step audit failed")
    audits = []
    inventories = []
    for j, row in enumerate(p):
        aux = aux_paths[j]
        rate = rates[j]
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
        if np.any(aux) or np.any(rate):
            audit = audit_standby_activation(
                case, signed, initial_dc_mwh, aux, rate, reserved_dc_mwh=reserved_dc_mwh
            )
            states = np.asarray(audit["requested_usable_dc_mwh"])
            if max(audit["lower_violation_dc_mwh"], audit["upper_violation_dc_mwh"]) > 1e-7:
                raise RuntimeError("Common schedule loss-aware audit failed")
        else:
            audit = replay_activation(case, signed, initial_dc_mwh)
            states = np.asarray(audit["energy_dc_mwh"])
        if (
            audit.get("missed_discharge_ac_mwh", 0) > 1e-7
            or audit.get("missed_absorption_ac_mwh", 0) > 1e-7
            or states[-1] < terminal_dc_mwh - 1e-7
            or not np.allclose(states, sol.x[n + j * (n + 1) : n + (j + 1) * (n + 1)],
                               atol=1e-7, rtol=1e-9)
        ):
            raise RuntimeError("Common schedule physical audit failed")
        audits.append(audit)
        inventories.append(states.tolist())
    cost = float(q @ (h * price))
    if (np.any(q < -1e-7) or np.any(q > c + 1e-7)
            or not np.isclose(cost, sol.fun, atol=1e-7, rtol=1e-9)):
        raise RuntimeError("Common schedule purchase audit failed")
    return dict(
        status="optimal",
        charge_mw=q.tolist(),
        cost_eur=cost,
        purchase_ac_mwh=float(q @ h),
        energy_dc_mwh=inventories,
        individual=individual,
        audits=audits,
        variables=count,
        runtime_s=perf_counter() - start,
    )
