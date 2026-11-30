import numpy as np
import pytest

from enerqit.path_reserve import path_energy_envelope, path_lp_reference
from enerqit.storage_envelope import ActivationWindow, replay_activation


@pytest.mark.parametrize('seed',range(8))
def test_independent_lp(seed):
    rng=np.random.default_rng(seed)
    paths=rng.uniform(-1,1,(5,4))
    c=ActivationWindow([-1]*4,[1]*4,[.5]*4,1,1,4,.87,.93)
    r=path_energy_envelope(c,paths)
    lp=path_lp_reference(c,paths)
    assert r['status']==lp['status']=='feasible'
    for key in ('initial_lower_dc_mwh','initial_upper_dc_mwh'):
        assert r[key]==pytest.approx(lp[key],abs=1e-9)
        for p in paths:
            audit=replay_activation(c,p,r[key])
            assert audit['missed_discharge_ac_mwh']<1e-9
            assert audit['missed_absorption_ac_mwh']<1e-9
    # Adding paths cannot enlarge the admissible initial interval.
    subset=path_energy_envelope(c,paths[:2])
    assert subset['initial_lower_dc_mwh']<=r['initial_lower_dc_mwh']
    assert subset['initial_upper_dc_mwh']>=r['initial_upper_dc_mwh']


def test_common_initial_not_per_path_reset():
    c=ActivationWindow([-1],[1],[1],1,1,1,1,1)
    assert path_energy_envelope(c,[[-1],[1]])['status']=='infeasible'
    assert path_lp_reference(c,[[-1],[1]])['status']=='infeasible'


def test_omitted_path_and_permutation():
    c=ActivationWindow([0,0],[1,1],[1,1],1,1,1.5)
    r=path_energy_envelope(c,[[1,0],[0,1]])
    assert r['required_capacity_dc_mwh']==pytest.approx(1/.9)
    assert path_energy_envelope(c,[[0,1],[1,0],[1,0]])['required_capacity_dc_mwh']==r['required_capacity_dc_mwh']
    assert path_energy_envelope(c,[[1,0],[0,1],[1,1]])['status']=='infeasible'
    assert replay_activation(c,[1,1],r['initial_lower_dc_mwh'])['missed_discharge_ac_mwh']==pytest.approx(1)


@pytest.mark.parametrize('paths',[[],[1,0],[[float('nan'),0]],[[2,0]],[[0]]])
def test_bad_paths(paths):
    with pytest.raises(ValueError):
        path_energy_envelope(ActivationWindow([0,0],[1,1],[1,1],1,1,2),paths)


def test_power_and_zero():
    c=ActivationWindow([0],[1],[1],0,0,0)
    assert path_energy_envelope(c,[[0]])['status']=='feasible'
    assert path_energy_envelope(c,[[1]])['status']=='infeasible'
    assert path_lp_reference(c,[[1]])['status']=='infeasible'


def test_agent():
    pytest.importorskip('energy_agents.quantum_ml')
    from enerqit.path_reserve_study import run_path_reserve_study
    r=run_path_reserve_study()
    assert r['success'] and r['human_review_required'] and not r['execution_authorized']
    assert r['reports']['benchmark_methods']['lp_gap_mwh']<1e-9
