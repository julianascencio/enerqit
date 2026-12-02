from itertools import product

import numpy as np
import pytest

from enerqit.recharge import plan_recharge


@pytest.mark.parametrize("seed", range(6))
def test_independent_integer_dispatch(seed):
    rng = np.random.default_rng(seed)
    prices = rng.integers(1, 10, 3).tolist()
    # Unit efficiency/integer inventory polytope: enumeration is an exact oracle.
    a = dict(
        discharge_mw=[0, 0, 1],
        charge_limit_mw=[3, 3, 0],
        hours=[1] * 3,
        price_eur_mwh=prices,
        capacity_dc_mwh=4,
        initial_dc_mwh=1,
        discharge_limit_mw=1,
        charge_efficiency=1,
        discharge_efficiency=1,
        auxiliary_dc_mw=[1] * 3,
    )
    costs = []
    for q in product(range(4), repeat=2):
        s = 1
        valid = True
        for i, x in enumerate((*q, 0)):
            s += x - a["discharge_mw"][i] - 1
            valid &= 0 <= s <= 4
        if valid:
            costs.append(sum(q[i] * prices[i] for i in range(2)))
    r = plan_recharge(**a)
    assert r["status"] == "optimal"
    assert r["cost_eur"] == pytest.approx(min(costs))
    assert r["auxiliary_dc_mwh"] == 3


def test_hand_losses_and_legacy():
    a = dict(
        discharge_mw=[0, 1],
        charge_limit_mw=[3, 0],
        hours=[1, 1],
        price_eur_mwh=[10, 20],
        capacity_dc_mwh=3,
        initial_dc_mwh=0.1,
        discharge_limit_mw=1,
    )
    r = plan_recharge(**a, auxiliary_dc_mw=[0.1, 0.1])
    assert r["purchase_ac_mwh"] == pytest.approx((1 / 0.9 + 0.2 - 0.1) / 0.9)
    assert r["energy_dc_mwh"][-1] == pytest.approx(0, abs=1e-9)
    zero = plan_recharge(**a, auxiliary_dc_mw=[0, 0])
    old = plan_recharge(**a)
    for k in ("cost_eur", "energy_dc_mwh", "audit"):
        assert zero[k] == old[k]
    assert (
        plan_recharge(
            **dict(a, initial_dc_mwh=0, charge_limit_mw=[0, 0]), auxiliary_dc_mw=[0.1, 0.1]
        )["status"]
        == "infeasible"
    )


@pytest.mark.parametrize("aux", [[-1, 0], [0], [float("nan"), 0], [1e7, 0]])
def test_invalid_auxiliary(aux):
    with pytest.raises(ValueError):
        plan_recharge(
            [0, 1],
            [2, 0],
            [1, 1],
            [1, 1],
            capacity_dc_mwh=2,
            initial_dc_mwh=0,
            discharge_limit_mw=1,
            auxiliary_dc_mw=aux,
        )


def test_agent():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.aux_recharge_study import run_aux_recharge_study

    r = run_aux_recharge_study()
    assert r["success"] and not r["execution_authorized"]
    b = r["reports"]["benchmark_methods"]
    assert b["nominal_under_auxiliary"]["lower_violation_dc_mwh"] == pytest.approx(0.15)
    assert b["auxiliary_aware"]["cost_eur"] > b["nominal"]["cost_eur"]
