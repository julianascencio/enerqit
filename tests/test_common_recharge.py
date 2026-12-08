from itertools import product

import numpy as np
import pytest

from enerqit.common_recharge import plan_common_recharge


def args():
    return dict(
        charge_limit_mw=[2, 0, 2, 0],
        hours=[1] * 4,
        price_eur_mwh=[10, 10, 1, 1],
        capacity_dc_mwh=2,
        initial_dc_mwh=0,
        discharge_limit_mw=2,
        charge_efficiency=1,
        discharge_efficiency=1,
    )


@pytest.mark.parametrize("seed", range(6))
def test_integer_oracle(seed):
    a = args()
    a["price_eur_mwh"] = np.random.default_rng(seed).integers(1, 20, 4)
    paths = [[0, 1, 0, 0], [0, 0, 0, 2]]
    feasible = []
    for first, last in product(range(3), repeat=2):
        q = np.array([first, 0, last, 0])
        states = np.cumsum(q - np.array(paths), axis=1)
        if np.all((states >= 0) & (states <= 2)):
            feasible.append(q @ a["price_eur_mwh"])
    r = plan_common_recharge(paths, **a)
    assert r["cost_eur"] == pytest.approx(min(feasible))
    assert all(x["missed_discharge_ac_mwh"] < 1e-9 for x in r["audits"])


def test_information_and_infeasibility():
    r = plan_common_recharge([[0, 1, 0, 0], [0, 0, 0, 2]], **args())
    assert r["cost_eur"] == pytest.approx(11)
    assert [x["cost_eur"] for x in r["individual"]] == pytest.approx([10, 2])
    # Both individually feasible, but one common purchase cannot fit both inventories.
    a = dict(args(), capacity_dc_mwh=1)
    r = plan_common_recharge([[0, 0, 0, 0], [0, 1, 0, 1]], **a)
    assert r["reason"] == "no_common_schedule"


def test_single_duplicate_and_efficiency():
    a = dict(args(), charge_efficiency=0.8, discharge_efficiency=0.9)
    r = plan_common_recharge([[0, 1, 0, 0]], **a)
    assert r["cost_eur"] == pytest.approx(10 / 0.8 / 0.9)
    assert plan_common_recharge([[0, 1, 0, 0]] * 2, **a)["cost_eur"] == pytest.approx(
        r["cost_eur"]
    )


@pytest.mark.parametrize(
    "p", [[], [1, 2], [[0, float("nan"), 0, 0]], [[0, -1, 0, 0]], [[0, 1]], [[0, 1, 0, 0]] * 65]
)
def test_invalid(p):
    with pytest.raises(ValueError):
        plan_common_recharge(p, **args())


def test_agent():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.common_recharge_study import run_common_recharge_study

    r = run_common_recharge_study()
    assert r["success"] and r["human_review_required"] and not r["execution_authorized"]
