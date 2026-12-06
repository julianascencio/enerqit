import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from enerqit.firm_duration import firm_service_power


def arguments():
    return dict(
        hours=[24, 8],
        service=[False, True],
        auxiliary_dc_mw=[0.02, 0.02],
        loss_rate_per_hour=[0.001, 0.001],
        capacity_dc_mwh=8,
        initial_dc_mwh=8,
        discharge_limit_mw=1,
        discharge_efficiency=0.9,
    )


@pytest.mark.parametrize("seed", range(8))
def test_independent_ode_root(seed):
    rng = np.random.default_rng(seed)
    a = arguments()
    a.update(
        loss_rate_per_hour=list(rng.uniform(0, 0.003, 2)),
        auxiliary_dc_mw=list(rng.uniform(0, 0.03, 2)),
    )

    def end(power):
        s = 8
        for h, on, k, aux in zip(
            a["hours"], a["service"], a["loss_rate_per_hour"], a["auxiliary_dc_mw"]
        ):
            s = solve_ivp(
                lambda t, y: -k * y - aux - on * power / 0.9, [0, h], [s], rtol=1e-11, atol=1e-12
            ).y[0, -1]
        return s

    expected = min(1, brentq(end, 0, 2))
    r = firm_service_power(**a)
    assert r["firm_ac_mw"] == pytest.approx(expected, abs=1e-9)
    assert end(r["firm_ac_mw"]) >= -1e-8


def test_lossless_and_impossible():
    a = arguments()
    a.update(auxiliary_dc_mw=[0, 0], loss_rate_per_hour=[0, 0])
    assert firm_service_power(**a)["firm_ac_mw"] == pytest.approx(0.9)
    a["auxiliary_dc_mw"] = [1, 1]
    assert firm_service_power(**a)["status"] == "infeasible"


def test_terminal_and_reserved():
    a = arguments()
    x = firm_service_power(**a)["firm_ac_mw"]
    assert firm_service_power(**a, terminal_dc_mwh=1)["firm_ac_mw"] < x
    assert firm_service_power(**a, reserved_dc_mwh=1)["firm_ac_mw"] < x


@pytest.mark.parametrize("bad", [[0, 1], [False, False], [True]])
def test_bad_mask(bad):
    a = arguments()
    a["service"] = bad
    with pytest.raises(ValueError):
        firm_service_power(**a)


def test_agent():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.firm_duration_study import run_firm_duration_study

    r = run_firm_duration_study()
    assert r["success"] and r["human_review_required"] and not r["execution_authorized"]
