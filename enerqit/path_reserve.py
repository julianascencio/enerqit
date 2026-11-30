"""Finite complete-path reserve readiness; no probability or unseen-path guarantee."""
from collections.abc import Sequence
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from enerqit.storage_envelope import ActivationWindow


def _paths(case, paths):
    p = np.asarray(paths, float)
    if (p.ndim != 2 or p.shape[1] != len(case.hours) or p.shape[0] < 1
            or p.size > 1000000 or not np.isfinite(p).all()
            or np.any(p < case.lower_mw) or np.any(p > case.upper_mw)
            or np.any(abs(p) > 1e9) or max(case.hours) > 8760):
        raise ValueError('Need 1..1000000 finite in-bound path entries, MW <=1e9, hours <=8760')
    return p


def path_energy_envelope(case: ActivationWindow, paths_mw: Sequence[Sequence[float]]) -> dict:
    """Find one initial usable DC MWh interval serving every listed complete path.

    Rows are alternative trajectories, columns consecutive elapsed UTC intervals.
    Positive AC MW discharges, negative charges. All rows share one initial state;
    there is no state reset or future-dependent choice of initial inventory.
    The window supplies bounds, capacity, power and efficiency; its Cartesian
    uncertainty interpretation is REPLACED by these finite paths. No assertion
    about probabilities, interpolation between paths or missing paths is made.
    Existing no-standby/no-ramp physical conventions remain unchanged.

    Intersect all boundary inequalities 0 <= initial+cumulative_change <= capacity.
    Return the interval, minimum capacity ignoring power constraints, binding
    [path,boundary] indices, and timing. Boundary zero is initial. Complexity
    O(paths*intervals); at most one million entries. This is classical exact
    arithmetic up to floating-point error, not a new algorithm or quantum run.
    """
    start = perf_counter()
    p = _paths(case, paths_mw)
    change = np.asarray(case.hours)*(case.charge_efficiency*np.maximum(-p, 0)
                                    - np.maximum(p, 0)/case.discharge_efficiency)
    cumulative = np.column_stack((np.zeros(len(p)), np.cumsum(change, axis=1)))
    lower = float(-cumulative.min())
    upper = float(case.capacity_dc_mwh-cumulative.max())
    power = bool(p.min() >= -case.charge_mw and p.max() <= case.discharge_mw)
    feasible = power and lower <= upper
    return dict(status='feasible' if feasible else 'infeasible',
                initial_lower_dc_mwh=lower if feasible else None,
                initial_upper_dc_mwh=upper if feasible else None,
                required_capacity_dc_mwh=float(cumulative.max()-cumulative.min()),
                lower_binding=list(map(int, np.unravel_index(cumulative.argmin(), cumulative.shape))),
                upper_binding=list(map(int, np.unravel_index(cumulative.argmax(), cumulative.shape))),
                power_feasible=power, paths=len(p), runtime_s=perf_counter()-start)


def path_lp_reference(case: ActivationWindow, paths_mw: Sequence[Sequence[float]]) -> dict:
    """Independent explicit state LP for <=4096 path-interval entries.

    Each path has its own states and shares initial inventory. Two classical
    HiGHS solves minimize/maximize that inventory. No path probabilities needed.
    """
    start = perf_counter()
    p = _paths(case, paths_mw)
    if p.size > 4096:
        raise ValueError('LP reference limited to 4096 entries')
    if p.min() < -case.charge_mw or p.max() > case.discharge_mw:
        return dict(status='infeasible', runtime_s=perf_counter()-start)
    m, n = p.shape
    eq = lil_matrix((m*n, 1+m*n))
    rhs = []
    for j in range(m):
        for t in range(n):
            row = j*n+t
            eq[row, row+1] = 1
            eq[row, 0 if t == 0 else row] = -1
            v = p[j, t]
            rhs.append((-v*case.charge_efficiency if v < 0 else -v/case.discharge_efficiency)*case.hours[t])
    cost = np.zeros(1+m*n)
    cost[0] = 1
    r = [linprog(sign*cost, A_eq=eq.tocsr(), b_eq=rhs,
                 bounds=(0, case.capacity_dc_mwh), method='highs') for sign in (1, -1)]
    if any(x.status == 2 for x in r):
        return dict(status='infeasible', runtime_s=perf_counter()-start)
    if not all(x.success for x in r):
        raise RuntimeError('LP reference failed')
    return dict(status='feasible', initial_lower_dc_mwh=float(r[0].x[0]),
                initial_upper_dc_mwh=float(r[1].x[0]), runtime_s=perf_counter()-start)
