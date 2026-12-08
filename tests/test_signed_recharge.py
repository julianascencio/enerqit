from itertools import product

import numpy as np
import pytest

from enerqit.recharge import plan_recharge


def args():
    return dict(
        discharge_mw=[0, 0, 1],
        charge_limit_mw=[2, 2, 0],
        hours=[1] * 3,
        price_eur_mwh=[-20, 10, 10],
        capacity_dc_mwh=2,
        initial_dc_mwh=0,
        discharge_limit_mw=1,
        charge_efficiency=1,
        discharge_efficiency=1,
    )


@pytest.mark.parametrize("seed", range(8))
def test_exact_integer_reference(seed):
    a = args()
    a["price_eur_mwh"] = np.random.default_rng(seed).integers(-20, 21, 3)
    for terminal in (0, 1, 2):
        costs = []
        for q in product(range(3), repeat=2):
            states = np.cumsum([q[0], q[1], -1])
            if np.all((states >= 0) & (states <= 2)) and states[-1] <= terminal:
                costs.append(np.dot(q, a["price_eur_mwh"][:2]))
        r = plan_recharge(**a, allow_negative_prices=True, terminal_max_dc_mwh=terminal)
        assert r["cost_eur"] == pytest.approx(min(costs))


def test_terminal_and_opt_in():
    a = args()
    with pytest.raises(ValueError):
        plan_recharge(**a)
    loose = plan_recharge(**a, allow_negative_prices=True)
    exact = plan_recharge(**a, allow_negative_prices=True, terminal_max_dc_mwh=0)
    assert loose["cost_eur"] == pytest.approx(-40)
    assert exact["cost_eur"] == pytest.approx(-20)
    assert loose["energy_dc_mwh"][-1] == pytest.approx(1)
    a["price_eur_mwh"] = [1, 10, 10]
    assert (
        plan_recharge(**a)["cost_eur"]
        == plan_recharge(**a, allow_negative_prices=True)["cost_eur"]
    )


@pytest.mark.parametrize("value", [-1, 3, float("nan"), True])
def test_bad_terminal(value):
    with pytest.raises(ValueError):
        plan_recharge(**args(), allow_negative_prices=True, terminal_max_dc_mwh=value)


def test_losses_and_duration():
    a = args()
    a.update(hours=[0.5, 0.5, 1], charge_efficiency=0.8, discharge_efficiency=0.9)
    r = plan_recharge(**a, allow_negative_prices=True, terminal_max_dc_mwh=0)
    assert r["purchase_ac_mwh"] == pytest.approx(1 / 0.8 / 0.9)
    assert abs(r["energy_dc_mwh"][-1]) < 1e-8


def test_agent():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.signed_recharge_study import run_signed_recharge_study

    r = run_signed_recharge_study()
    assert r["success"] and r["human_review_required"] and not r["execution_authorized"]


def test_terminal_obligation_cannot_dispose_initial_inventory():
    a = args()
    a.update(initial_dc_mwh=2, discharge_mw=[0, 0, 0])
    assert plan_recharge(**a, allow_negative_prices=True)["status"] == "optimal"
    assert plan_recharge(
        **a, allow_negative_prices=True, terminal_max_dc_mwh=0
    )["status"] == "infeasible"
