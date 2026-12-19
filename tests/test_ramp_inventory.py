"""Independent continuous ODE and hand-integral references."""

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from enerqit.ramp_inventory import audit_ramp_inventory


def test_hidden_floor_and_overflow():
    for initial, power, key, time_key in ((.1, [-1, 1], 'minimum', 'minimum'),
                                         (.9, [1, -1], 'maximum', 'maximum')):
        r = audit_ramp_inventory(power, [1], initial_dc_mwh=initial, capacity_dc_mwh=1)
        assert r['endpoint_feasible'] and not r['feasible']
        assert r[f'{key}_dc_mwh'] == pytest.approx([-.15 if initial == .1 else 1.15])
        assert r[f'{time_key}_at_hours'] == pytest.approx([.5])
        assert r['boundary_dc_mwh'] == pytest.approx([initial, initial])


@pytest.mark.parametrize('rate', [0, 1e-14, 1e-7, 1e-3, .3, 5])
@pytest.mark.parametrize('seed', range(4))
def test_independent_ode_extrema(rate, seed):
    rng = np.random.default_rng(seed)
    h = rng.uniform(.2, 1.7, 5)
    u = rng.uniform(-2, 2, 6)
    rates = rate*rng.uniform(.5, 1.5, 5)
    r = audit_ramp_inventory(u, h, initial_dc_mwh=.5, capacity_dc_mwh=2,
                            loss_rate_per_hour=rates, reserved_dc_mwh=.2)
    e = .5
    for i in range(5):
        b = (u[i+1]-u[i])/h[i]
        def ode(t, y):
            return [u[i]+b*t-rates[i]*(y[0]+.2)]
        def turning(t, y):
            return ode(t, y)[0]
        sol = solve_ivp(ode, (0, h[i]), [e], method='DOP853', rtol=2e-12,
                        atol=2e-13, events=turning, dense_output=True, max_step=h[i]/20)
        assert sol.success
        times = [0, h[i], *sol.t_events[0]]
        values = sol.sol(times)[0]
        assert r['minimum_dc_mwh'][i] == pytest.approx(min(values), abs=2e-9)
        assert r['maximum_dc_mwh'][i] == pytest.approx(max(values), abs=2e-9)
        assert r['boundary_dc_mwh'][i+1] == pytest.approx(sol.y[0, -1], abs=2e-9)
        e = sol.y[0, -1]


def test_constant_forcing_reserve_and_balance():
    r = audit_ramp_inventory([.2]*3, [1, 2], initial_dc_mwh=.5,
                            capacity_dc_mwh=1, reserved_dc_mwh=.1,
                            loss_rate_per_hour=[.2, .2])
    expected = .9-.4*np.exp(-.2*np.array([0, 1, 3]))
    assert r['boundary_dc_mwh'] == pytest.approx(expected)
    assert r['minimum_at_hours'] == [0, 0]
    assert r['maximum_at_hours'] == [1, 2]
    assert r['feasible']


def test_touch_and_zero_capacity():
    r = audit_ramp_inventory([-1, 1], [1], initial_dc_mwh=.25, capacity_dc_mwh=1)
    assert r['feasible'] and r['minimum_dc_mwh'] == pytest.approx([0])
    r = audit_ramp_inventory([0, 0], [1], initial_dc_mwh=0, capacity_dc_mwh=0)
    assert r['feasible'] and r['minimum_at_hours'] == [0]


def test_maximum_interval_count():
    r = audit_ramp_inventory(np.zeros(4097), np.ones(4096),
                            initial_dc_mwh=1, capacity_dc_mwh=1)
    assert r['feasible'] and len(r['minimum_dc_mwh']) == 4096


@pytest.mark.parametrize('change', [dict(net_dc_mw=[0]), dict(net_dc_mw=[0, np.nan]),
    dict(net_dc_mw=[0, 1e7]), dict(hours=[0]), dict(hours=[-1]), dict(hours=[np.inf]),
    dict(hours=[[1]]), dict(loss_rate_per_hour=[-1]), dict(loss_rate_per_hour=[]),
    dict(loss_rate_per_hour=[51]), dict(loss_rate_per_hour=[np.nan]),
    dict(initial_dc_mwh=2), dict(initial_dc_mwh=True), dict(capacity_dc_mwh=-1),
    dict(reserved_dc_mwh=np.inf), dict(hours=[]), dict(hours=[1]*4097)])
def test_validation(change):
    args = dict(net_dc_mw=[-1, 1], hours=[1], initial_dc_mwh=.1, capacity_dc_mwh=1)
    args.update(change)
    with pytest.raises(ValueError):
        audit_ramp_inventory(**args)


def test_registered_agent_study():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.ramp_inventory_study import run_ramp_inventory_study
    r = run_ramp_inventory_study()
    assert r['success'] and not r['execution_authorized']
    assert len(r['trace']) == 5
    b = r['reports']['benchmark_methods']
    assert b['floor']['endpoint_feasible'] and not b['floor']['feasible']
    assert b['floor']['lower_violation_dc_mwh'] == pytest.approx(.15)


def test_large_decay_and_initial_stationary():
    r = audit_ramp_inventory([0, 0], [1], initial_dc_mwh=1,
                            capacity_dc_mwh=1, loss_rate_per_hour=[50])
    assert r['boundary_dc_mwh'][-1] == pytest.approx(np.exp(-50), rel=1e-12, abs=1e-30)
    r = audit_ramp_inventory([1, 2], [1], initial_dc_mwh=1,
                            capacity_dc_mwh=2, loss_rate_per_hour=[1])
    assert r['minimum_dc_mwh'] == [1]
    assert r['minimum_at_hours'] == [0]
