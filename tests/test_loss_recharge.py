"""Independent continuous-physics/vertex references for recharge with losses."""

from itertools import combinations

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from enerqit.recharge import plan_recharge


def independent_vertices(a):
    """Eliminate states with matrix exponentials, enumerate 2-D feasible vertices.

    Does not call the production transition helper, audit, or LP solver.
    """
    m = 2
    constant, response = a['initial_dc_mwh'], np.zeros(m)
    rows, rhs = [], []
    for i, h in enumerate(a['hours']):
        k = a['loss_rate_per_hour'][i]
        forcing = -a['discharge_mw'][i] / a['discharge_efficiency']
        forcing -= a['auxiliary_dc_mw'][i] + k * a['reserved_dc_mwh']
        transition = expm(np.array([[-k, 1.0], [0, 0]]) * h)
        constant = transition[0, 0] * constant + transition[0, 1] * forcing
        response = transition[0, 0] * response
        if i < m:
            response[i] += transition[0, 1] * a['charge_efficiency']
        lower = a['terminal_dc_mwh'] if i == len(a['hours']) - 1 else 0
        upper = a['terminal_max_dc_mwh'] if i == len(a['hours']) - 1 else a['capacity_dc_mwh']
        rows.extend([response.copy(), -response.copy()])
        rhs.extend([upper - constant, constant - lower])
    for i in range(m):
        unit = np.eye(m)[i]
        rows.extend([unit, -unit])
        rhs.extend([a['charge_limit_mw'][i], 0])
    matrix, bound = np.array(rows), np.array(rhs)
    objective = np.array(a['hours'][:m]) * a['price_eur_mwh'][:m]
    costs = []
    for idx in combinations(range(len(rows)), m):
        block = matrix[list(idx)]
        if abs(np.linalg.det(block)) < 1e-12:
            continue
        q = np.linalg.solve(block, bound[list(idx)])
        if np.all(matrix @ q <= bound + 1e-9):
            costs.append(float(objective @ q))
    return min(costs) if costs else None


@pytest.mark.parametrize('seed', range(12))
def test_independent_vertices_and_ode(seed):
    rng = np.random.default_rng(seed)
    a = dict(discharge_mw=[0, 0, 0.4], charge_limit_mw=[2, 2, 0],
             hours=rng.uniform(0.3, 2, 3).tolist(), price_eur_mwh=rng.uniform(-30, 80, 3).tolist(),
             capacity_dc_mwh=3, initial_dc_mwh=0.7, discharge_limit_mw=1,
             terminal_dc_mwh=0.2, terminal_max_dc_mwh=0.8,
             charge_efficiency=0.85, discharge_efficiency=0.9,
             auxiliary_dc_mw=rng.uniform(0, 0.03, 3).tolist(),
             loss_rate_per_hour=rng.uniform(0, 0.2, 3).tolist(), reserved_dc_mwh=0.3,
             allow_negative_prices=True)
    expected = independent_vertices(a)
    r = plan_recharge(**a)
    assert expected is not None and r['status'] == 'optimal'
    assert r['cost_eur'] == pytest.approx(expected, abs=1e-7)
    state, loss = a['initial_dc_mwh'], 0
    for i, h in enumerate(a['hours']):
        k = a['loss_rate_per_hour'][i]
        u = 0.85 * r['charge_mw'][i] - a['discharge_mw'][i] / 0.9 - a['auxiliary_dc_mw'][i]
        sol = solve_ivp(lambda t, y: [u-k*(y[0]+0.3), k*(y[0]+0.3)],
                        [0, h], [state, 0], rtol=1e-11, atol=1e-12, dense_output=True)
        trajectory = sol.sol(np.linspace(0, h, 31))[0]
        assert min(trajectory) >= -1e-8 and max(trajectory) <= 3 + 1e-8
        state = sol.y[0, -1]
        loss += sol.y[1, -1]
        assert state == pytest.approx(r['energy_dc_mwh'][i+1], abs=1e-8)
    assert loss == pytest.approx(r['standing_loss_dc_mwh'], abs=1e-8)


def base_case():
    return dict(discharge_mw=[0, 1], charge_limit_mw=[4, 0], hours=[2, 1],
                price_eur_mwh=[20, 100], capacity_dc_mwh=4, initial_dc_mwh=0,
                discharge_limit_mw=1, charge_efficiency=1, discharge_efficiency=1)


def test_analytic_loss_during_charging_and_physical_reserve():
    a = base_case()
    r = plan_recharge(**a, loss_rate_per_hour=[0.1, 0.1], reserved_dc_mwh=0.5,
                      terminal_dc_mwh=0.2, terminal_max_dc_mwh=0.2)
    # Solve (s+R)'=-k(s+R)+q-d analytically over charge then discharge.
    q = (0.7 + 10*(1-np.exp(-0.1))-0.5*np.exp(-0.3)) / (10*(1-np.exp(-0.2))*np.exp(-0.1))
    assert r['charge_mw'][0] == pytest.approx(q)
    assert r['energy_dc_mwh'][-1] == pytest.approx(0.2)
    assert r['cost_eur'] == pytest.approx(q * 2 * 20)


def test_zero_loss_backward_compatibility_and_tiny_rate():
    a = base_case()
    old = plan_recharge(**a)
    zero = plan_recharge(**a, loss_rate_per_hour=[0, 0], reserved_dc_mwh=1)
    for key in ('charge_mw', 'energy_dc_mwh', 'audit', 'cost_eur'):
        assert old[key] == zero[key]
    tiny = plan_recharge(**a, loss_rate_per_hour=[1e-15, 1e-15])
    assert tiny['cost_eur'] == pytest.approx(old['cost_eur'], abs=1e-10)


def test_losses_can_make_service_infeasible():
    a = dict(base_case(), charge_limit_mw=[0.5, 0])
    assert plan_recharge(**a)['status'] == 'optimal'
    assert plan_recharge(**a, loss_rate_per_hour=[0.1, 0.1])['status'] == 'infeasible'


@pytest.mark.parametrize('rate', [[0], [-1, 0], [np.nan, 0], [np.inf, 0], [26, 0], [[0, 0]]])
def test_invalid_rates(rate):
    with pytest.raises(ValueError):
        plan_recharge(**base_case(), loss_rate_per_hour=rate)


@pytest.mark.parametrize('reserve', [-1, True, np.inf, 1e7, [1]])
def test_invalid_reserve(reserve):
    with pytest.raises(ValueError):
        plan_recharge(**base_case(), reserved_dc_mwh=reserve)


def test_invalid_terminal_not_hidden_by_power_infeasibility():
    with pytest.raises(ValueError):
        plan_recharge(**dict(base_case(), discharge_limit_mw=0), terminal_max_dc_mwh=-1)


def test_agent_loss_recharge():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.loss_recharge_study import run_loss_recharge_study
    r = run_loss_recharge_study(include_scaling=False)
    assert r['success'] and not r['execution_authorized']
    assert len(r['trace']) == 5
    b = r['reports']['benchmark_methods']
    assert b['unaware_under_losses']['lower_violation_dc_mwh'] > 0.1
    assert b['loss_aware']['cost_eur'] < b['early_only']['cost_eur']


@pytest.mark.parametrize("rate", [0, 1e-20, 1e-12, 0.000099, 0.000101, 0.1])
def test_standing_loss_against_decimal_integral(rate):
    from decimal import Decimal, localcontext
    with localcontext() as ctx:
        ctx.prec = 70
        k = Decimal(str(rate))
        expected = float(Decimal(1000000) * (1 - (-k).exp()))
    r = plan_recharge([0], [0], [1], [0], capacity_dc_mwh=1e6,
                      initial_dc_mwh=1e6, discharge_limit_mw=0,
                      loss_rate_per_hour=[rate])
    assert r["standing_loss_dc_mwh"] == pytest.approx(expected, rel=1e-12, abs=1e-28)


@pytest.mark.parametrize("rate", [1e-20, 1e-12, 0.000099, 0.000101, 0.1])
def test_forced_loss_against_decimal_integral(rate):
    from decimal import Decimal, localcontext
    # An idle inverter with a constant DC auxiliary draw tests the forcing term.
    r = plan_recharge([0], [0], [1], [0], capacity_dc_mwh=2,
                      initial_dc_mwh=2, discharge_limit_mw=0,
                      auxiliary_dc_mw=[1], loss_rate_per_hour=[rate])
    with localcontext() as ctx:
        ctx.prec = 70
        k = Decimal(str(rate))
        decay = 1 - (-k).exp()
        expected = float(2 * decay - (1 - decay/k))
    assert r["standing_loss_dc_mwh"] == pytest.approx(expected, rel=1e-10, abs=1e-28)
