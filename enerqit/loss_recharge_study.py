"""Offline loss-aware recharge study executed by the existing QML Engineer."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

import numpy as np

from enerqit.benchmarking import environment
from enerqit.recharge import plan_recharge
from enerqit.standby import audit_standby_activation
from enerqit.storage_envelope import ActivationWindow


def run_loss_recharge_study(*, include_scaling: bool = True) -> dict:
    """Run four bounded registered tools; no network, LLM or quantum execution.

    Compare identical mandatory service and terminal obligations. The unaware
    schedule is audited under the full physics, not scored as a feasible saving.
    Analytic comparison is specific to the fixture with zero initial/reserved
    energy/auxiliaries, equal one-hour charging/service intervals and uniform k.
    Scaling times include LP construction, solve and audit; one run per size.
    """
    from energy_agents.quantum_ml import run_quantum_research_study

    raw = files('enerqit').joinpath('data/loss_recharge_20261210.json').read_bytes()
    data = json.loads(raw)
    a = data['inputs']

    def benchmark(_):
        unaware = plan_recharge(**dict(a, loss_rate_per_hour=[0]*4))
        aware = plan_recharge(**a)
        early = plan_recharge(**dict(a, charge_limit_mw=[3, 0, 0, 0]))
        signed = np.array(a['discharge_mw']) - unaware['charge_mw']
        window = ActivationWindow(tuple(signed), tuple(signed), tuple(a['hours']), 3, 1, 3, .9, .9)
        # Equal interval exposure cancels; early energy survives 49h, late 1h.
        early_q = float(np.exp(.01*49)/(.9*.9))
        late_q = float(np.exp(.01)/(.9*.9))
        analytic_cost = min(35*early_q, 50*late_q)
        return dict(
            loss_unaware=unaware, loss_aware=aware, early_only=early,
            tiny_loss_regression=plan_recharge(
                [0], [0], [1], [0], capacity_dc_mwh=1e6, initial_dc_mwh=1e6,
                discharge_limit_mw=0, loss_rate_per_hour=[1e-20]),
            unaware_under_losses=audit_standby_activation(
                window, signed, 0, a['auxiliary_dc_mw'], a['loss_rate_per_hour']),
            analytic_reference=dict(cost_eur=analytic_cost, early_charge_mw=early_q,
                                    late_charge_mw=late_q),
            objective_gap_eur=aware['cost_eur']-analytic_cost,
            feasible_timing_cost_reduction_eur=early['cost_eur']-aware['cost_eur'],
            economics='Synthetic purchase expense only. Infeasible baseline is not a saving. No service revenue, tariffs, degradation or realized cash benefit.',
            solver_class='Classical sparse continuous LP; analytic reference, no QUBO needed',
        )

    def sensitivity(_):
        result = dict(
            rate_per_hour={str(k): plan_recharge(**dict(a, loss_rate_per_hour=[k]*4))
                           for k in (0, .001, .005, .01, .02)},
            auxiliary_dc_mw={str(x): plan_recharge(**dict(a, auxiliary_dc_mw=[x]*4))
                             for x in (0, .002, .01)},
            reserved_dc_mwh={str(x): plan_recharge(**dict(a, reserved_dc_mwh=x))
                             for x in (0, .5, 1)},
            late_import_mw={str(x): plan_recharge(**dict(a, charge_limit_mw=[0, 0, x, 0]))
                            for x in (0, 1, 1.3, 3)},
            late_price_eur_mwh={str(x): plan_recharge(**dict(a, price_eur_mwh=[35, 0, x, 0]))
                                for x in (40, 50, 60, 70)},
            switch_rate_per_hour=float(np.log(50/35)/48),
            interpretation='Parameter sensitivity, not calibrated statistical uncertainty or robust dispatch',
        )
        if include_scaling:
            result['scaling'] = {}
            for n in (3, 24, 168, 8760):
                r = plan_recharge(**dict(a, discharge_mw=[0, 0, 1]*(n//3),
                                        charge_limit_mw=[3, 0, 0]*(n//3), hours=[1]*n,
                                        price_eur_mwh=[35, 0, 0]*(n//3),
                                        loss_rate_per_hour=[.001]*n, auxiliary_dc_mw=[0]*n))
                result['scaling'][str(n)] = {k: r[k] for k in ('status', 'runtime_s', 'variables', 'cost_eur')}
        return result

    r = run_quantum_research_study(
        dict(objective='Choose physically feasible recharge timing under standing losses',
             classification='synthetic'),
        dict(inspect_evidence=lambda _: data, benchmark_methods=benchmark,
             assess_sensitivity=sensitivity,
             prepare_handoff=lambda _: dict(
                 quantum_used=False, hybrid_used=False,
                 next_action='Measure time-dependent standing losses and DC auxiliaries, verify import rights and prospective service schedules before operational validation.',
                 limits='Constant-rate energy store only; no variable hydro head, thermal state, ramp, degradation, stochastic recourse or market accreditation. Independent human review outstanding.')),
    )
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(), environment=environment(),
             independent_test_seeds=list(range(12)),
             agent_commit='93aca7194007fde19afef86ab2a8c6f9b76568c4',
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__ == '__main__':
    path = Path('results/loss-recharge.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_loss_recharge_study(), indent=2, allow_nan=False)+'\n')
    print(path)
