from itertools import product

import numpy as np
import pytest

from enerqit.shared_import import plan_shared_import


def asset():
    return dict(
        discharge_mw=[0, 0, 1],
        charge_limit_mw=[1, 1, 0],
        capacity_dc_mwh=1,
        initial_dc_mwh=0,
        discharge_limit_mw=1,
        charge_efficiency=1,
        discharge_efficiency=1,
    )


@pytest.mark.parametrize("seed", range(6))
def test_integer_enumeration(seed):
    price = np.random.default_rng(seed).integers(1, 20, 3)
    costs = []
    for bits in product(range(2), repeat=4):
        q = np.array(bits).reshape(2, 2)
        if np.all(q.sum(axis=1) == 1) and np.all(q.sum(axis=0) <= 1):
            costs.append(q.sum(axis=0) @ price[:2])
    r = plan_shared_import([asset(), asset()], [1] * 3, price, [1, 1, 0])
    assert r["cost_eur"] == pytest.approx(min(costs))
    assert max(r["site_charge_mw"]) <= 1 + 1e-9


def test_capacity_and_independent_overload():
    r = plan_shared_import([asset(), asset()], [1] * 3, [1, 10, 10], [1, 1, 0])
    assert r["cost_eur"] == pytest.approx(11)
    assert sum(x["cost_eur"] for x in r["individual"]) == pytest.approx(2)
    assert (
        plan_shared_import([asset(), asset()], [1] * 3, [1, 10, 10], [0.4, 0.4, 0])["reason"]
        == "shared_import"
    )
    assert plan_shared_import([asset()], [1] * 3, [1, 10, 10], [1, 1, 0])[
        "cost_eur"
    ] == pytest.approx(1)


def test_conversion_and_hours():
    a = dict(
        asset(),
        charge_limit_mw=[2, 2, 0],
        capacity_dc_mwh=2,
        charge_efficiency=0.8,
        discharge_efficiency=0.9,
    )
    r = plan_shared_import([a], [0.5, 0.5, 1], [1, 1, 1], [2, 2, 0])
    assert r["cost_eur"] == pytest.approx(1 / 0.8 / 0.9)


@pytest.mark.parametrize("cap", [[-1, 1, 0], [1], [float("nan"), 1, 0], [1e7, 1, 0]])
def test_bad_cap(cap):
    with pytest.raises(ValueError):
        plan_shared_import([asset()], [1] * 3, [1] * 3, cap)


def test_agent():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.shared_import_study import run_shared_import_study

    r = run_shared_import_study()
    assert r["success"] and r["human_review_required"] and not r["execution_authorized"]
