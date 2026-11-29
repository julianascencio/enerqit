"""Independent matrix-exponential / LP references and physical edge cases."""

from itertools import product

import numpy as np
import pytest
from numpy.testing import assert_allclose
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import linprog

from enerqit.standby import audit_standby_activation, standby_energy_envelope
from enerqit.storage_envelope import ActivationWindow, initial_energy_envelope


def reference(case, aux, rate, reserve, target):
    # Every endpoint path, homogeneous continuous dynamics, then a scalar LP.
    rows, rhs = [], []
    for path in product(*zip(case.lower_mw, case.upper_mw)):
        slope, intercept = 1.0, 0.0
        for i, p in enumerate(path):
            u = -p/case.discharge_efficiency if p >= 0 else -p*case.charge_efficiency
            transition = expm(np.array([[-rate[i], u-aux[i]-rate[i]*reserve], [0., 0.]])*case.hours[i])
            slope, intercept = transition[0, 0]*slope, transition[0, 0]*intercept+transition[0, 1]
            minimum = target if i == len(path)-1 else 0
            rows.extend([[slope], [-slope]])
            rhs.extend([case.capacity_dc_mwh-intercept, intercept-minimum])
    bounds = [(0, case.capacity_dc_mwh)]
    low = linprog([1.], A_ub=rows, b_ub=rhs, bounds=bounds, method="highs")
    high = linprog([-1.], A_ub=rows, b_ub=rhs, bounds=bounds, method="highs")
    return low, high


@pytest.mark.parametrize("seed", range(8))
def test_all_paths_against_independent_lp(seed):
    rng = np.random.default_rng(seed)
    c = ActivationWindow(-rng.uniform(0, .4, 4), rng.uniform(0, .4, 4),
                         rng.uniform(.1, 2, 4), 1, 1, 4, .87, .93)
    aux, rate = rng.uniform(0, .03, 4), rng.uniform(0, .02, 4)
    expected_low, expected_high = reference(c, aux, rate, .5, .1)
    result = standby_energy_envelope(c, aux, rate, reserved_dc_mwh=.5, terminal_usable_dc_mwh=.1)
    assert expected_low.success and expected_high.success
    assert result["status"] == "feasible"
    assert_allclose([result["initial_lower_dc_mwh"], result["initial_upper_dc_mwh"]],
                    [expected_low.x[0], expected_high.x[0]], atol=1e-9)
    for start in (result["initial_lower_dc_mwh"], result["initial_upper_dc_mwh"]):
        for path in product(*zip(c.lower_mw, c.upper_mw)):
            audited = audit_standby_activation(c, path, start, aux, rate, reserved_dc_mwh=.5)
            assert audited["lower_violation_dc_mwh"] < 1e-9
            assert audited["upper_violation_dc_mwh"] < 1e-9
            assert audited["requested_usable_dc_mwh"][-1] >= .1-1e-9


def test_zero_loss_regression():
    c = ActivationWindow([-.5, 0], [0, 1], [1, .5], 1, 1, 2)
    a, b = initial_energy_envelope(c), standby_energy_envelope(c, [0, 0], [0, 0])
    for key in ("status", "initial_lower_dc_mwh", "initial_upper_dc_mwh"):
        assert a[key] == b[key]


def test_hand_idle_and_reserved_energy_loss():
    c = ActivationWindow([0], [0], [10], 0, 0, 10)
    r = standby_energy_envelope(c, [.02], [0], terminal_usable_dc_mwh=.1)
    assert r["initial_lower_dc_mwh"] == pytest.approx(.3)
    r = standby_energy_envelope(c, [0], [.01], reserved_dc_mwh=2, terminal_usable_dc_mwh=1)
    assert r["initial_lower_dc_mwh"] == pytest.approx(3*np.exp(.1)-2)


def test_requested_trajectory_against_ode():
    c = ActivationWindow([-1, 0], [-1, .5], [2, 3], 1, 1, 4)
    r = audit_standby_activation(c, [-1, .5], 1, [.02, .04], [.01, .02], reserved_dc_mwh=.5)
    s = 1.
    for i, p in enumerate([-1, .5]):
        u = -.9*p if p < 0 else -p/.9
        aux, rate = [.02, .04][i], [.01, .02][i]
        s = solve_ivp(lambda t, y: u-aux-rate*(y+.5), [0, c.hours[i]], [s],
                      rtol=1e-11, atol=1e-12).y[0, -1]
        assert s == pytest.approx(r["requested_usable_dc_mwh"][i+1], abs=1e-9)


def test_impossible_and_power_limits():
    c = ActivationWindow([1], [1], [2], 1, 1, 1)
    assert not reference(c, [0], [0], 0, 0)[0].success
    assert standby_energy_envelope(c, [0], [0])["status"] == "infeasible"
    c = ActivationWindow([0], [2], [.1], 1, 1, 10)
    assert not standby_energy_envelope(c, [0], [0])["power_feasible"]
    c = ActivationWindow([-2], [-1], [2], 2, 2, 1)
    assert standby_energy_envelope(c, [0], [0])["status"] == "infeasible"


@pytest.mark.parametrize("aux,rate,kw", [([-1],[0],{}), ([0],[float('nan')],{}),
    ([],[0],{}), ([0],[51],{}), ([0],[0],{"reserved_dc_mwh":True}),
    ([0],[0],{"terminal_usable_dc_mwh":2})])
def test_validation(aux, rate, kw):
    c = ActivationWindow([0], [0], [1], 0, 0, 1)
    with pytest.raises(ValueError):
        standby_energy_envelope(c, aux, rate, **kw)


def test_subdivision_and_small_rate():
    c = ActivationWindow([.2], [.4], [10], 1, 1, 10)
    d = ActivationWindow([.2]*100, [.4]*100, [.1]*100, 1, 1, 10)
    r = standby_energy_envelope(c, [.01], [.001])
    s = standby_energy_envelope(d, [.01]*100, [.001]*100)
    assert r["initial_lower_dc_mwh"] == pytest.approx(s["initial_lower_dc_mwh"], abs=1e-10)
    tiny = standby_energy_envelope(c, [.01], [1e-16])
    zero = standby_energy_envelope(c, [.01], [0])
    assert tiny["initial_lower_dc_mwh"] == pytest.approx(zero["initial_lower_dc_mwh"])


def test_agent_execution():
    pytest.importorskip("energy_agents.quantum_ml")
    from enerqit.standby_study import run_standby_study
    r = run_standby_study()
    assert r["success"] and not r["execution_authorized"]
    assert r["human_review_required"]
    b = r["reports"]["benchmark_methods"]
    assert b["nominal_request_audit"]["lower_violation_dc_mwh"] > .2
    assert b["prepared_request_audit"]["lower_violation_dc_mwh"] < 1e-9


def test_lp_baseline_and_zero_capacity():
    from enerqit.standby import standby_lp_reference
    for c in (ActivationWindow([0], [0], [1], 0, 0, 0),
              ActivationWindow([1], [1], [1], 1, 1, 0),
              ActivationWindow([-.5, 0], [.2, .5], [1, 2], 1, 1, 3)):
        n = len(c.hours)
        a = standby_energy_envelope(c, [0]*n, [0]*n)
        b = standby_lp_reference(c, [0]*n, [0]*n)
        assert a['status'] == b['status']
        if a['status'] == 'feasible':
            assert a['initial_lower_dc_mwh'] == pytest.approx(b['initial_lower_dc_mwh'])
            assert a['initial_upper_dc_mwh'] == pytest.approx(b['initial_upper_dc_mwh'])
