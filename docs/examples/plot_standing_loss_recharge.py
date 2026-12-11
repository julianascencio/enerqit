"""
When cheap early recharge becomes expensive
======================================================================

Context and decision
--------------------
On 4 December 2026, `Ofgem approved 16 long-duration storage projects
<https://www.ofgem.gov.uk/press-release/ofgem-gives-green-light-first-wave-long-duration-electricity-storage-projects>`_
subject to conditions and milestones. Approval is not commissioning. This example
advances the unresolved loss/recharge coupling backlog on 10 December; the source
is six days old, not new today. Neither the announcement nor its project totals
calibrate a storage device. The candidate comparison is recorded in
``research/loss-recharge-20261210.md``.

A storage operator must buy enough energy to deliver a known 1 MW, one-hour
service after a waiting period, ending with exactly zero usable inventory. Does
the cheaper early import window still minimize expense after standing losses?
The KPI is feasible purchase EUR with zero energy-bound violation. Service revenue
is excluded; price forecasts, taxes, fees, network rights and degradation require
separate evidence. This is a decision-support experiment, not dispatch authority.

Offline inputs and dependencies
-------------------------------
Install ``pip install -e '.[dev,docs]' -r requirements/agent-study.txt`` and run
``MPLBACKEND=Agg python docs/examples/plot_standing_loss_recharge.py``. The packaged
MIT fixture needs no credentials/network. Its UTC start and elapsed intervals
avoid DST ambiguity. All numbers are synthetic assumptions, including the high
1%/hour decay stress case; do not treat them as typical battery measurements.
"""

import hashlib
import json
from importlib.resources import files

import matplotlib.pyplot as plt
import numpy as np

from enerqit.loss_recharge_study import run_loss_recharge_study
from enerqit.recharge import plan_recharge

raw = files('enerqit').joinpath('data/loss_recharge_20261210.json').read_bytes()
fixture = json.loads(raw)
a = fixture['inputs']
# No interpolation or normalization: inputs already describe piecewise constants.
assert fixture['start_utc'].endswith('Z')
assert len(a['hours']) == len(a['discharge_mw']) == 4
print('Synthetic fixture SHA256:', hashlib.sha256(raw).hexdigest())

# %%
# Reusable numerical method
# -------------------------
# ``plan_recharge`` now uses exact continuous-loss transitions during charge,
# waiting and service. It enforces fixed import permissions, capacity, efficiency,
# initial/terminal inventory and disallows simultaneous charge/discharge.
# Losses on inaccessible physical reserved energy can also be funded. The sparse
# LP is convex and continuous; quantum-inspired encodings would add needless
# discretization here. No annealing, quantum circuit or physical QPU is executed.
solution = plan_recharge(**a)
assert solution['status'] == 'optimal'
print('Optimal charge MW:', solution['charge_mw'])
print('Feasible purchase EUR:', solution['cost_eur'])

# %%
# Actual agent execution and trace
# --------------------------------
# This invokes the existing generic QML Engineer with its scripted planner and
# four host-registered tools. The numerical implementation remains in EnerQit.
# Protocol success establishes tool execution, not independent review or LLM
# quality. ``python -m enerqit.loss_recharge_study`` exports the complete JSON.
result = run_loss_recharge_study()
assert result['success'] and not result['execution_authorized']
assert result['fixture_sha256'] == hashlib.sha256(raw).hexdigest()
print('Agent commit:', result['agent_commit'])
for entry in result['trace']:
    print(entry['tool'], entry['status'])
b = result['reports']['benchmark_methods']
assert abs(b['objective_gap_eur']) < 1e-7
# Numerical stress regression: inventory rounding must not erase the loss report.
# This tiny quantity has no claimed commercial significance; state precision is unchanged.
assert np.isclose(b['tiny_loss_regression']['standing_loss_dc_mwh'], 1e-14,
                  rtol=1e-12, atol=0)
print('Analytically integrated tiny loss DC MWh:',
      b['tiny_loss_regression']['standing_loss_dc_mwh'])
assert abs(b['loss_aware']['cost_eur'] - solution['cost_eur']) < 1e-7

# %%
# Benchmark and physical audit
# ----------------------------
# The loss-unaware plan appears to cost EUR43.21 but its requested inventory
# reaches -0.42827 DC MWh under the full physics: it is infeasible. Negative states
# are diagnostics, not physically delivered energy or directly measured AC shortfall.
# A feasible early-only schedule costs EUR70.53. The optimum charges late for
# EUR62.35, reducing that feasible comparator's expense by EUR8.18 (11.60%).
# These are scenario costs, not realized savings. An independent analytic solution
# yields the same optimum; tests additionally enumerate vertices using matrix
# exponentials and integrate the continuous ODE on 12 fixed seeded cases.
names = ['Ignore losses\n(infeasible)', 'Early only\n(feasible)', 'Optimize timing\n(feasible)']
rows = [b['loss_unaware'], b['early_only'], b['loss_aware']]
fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout='constrained')
axes[0].bar(names, [r['cost_eur'] for r in rows], color=['#bb4444', '#b48a39', '#237c6b'])
axes[0].set_ylabel('Synthetic purchase expense (EUR)')
times = np.r_[0, np.cumsum(a['hours'])]
axes[1].plot(times, b['unaware_under_losses']['requested_usable_dc_mwh'], 'o--',
             label='Unaware request: infeasible', color='#bb4444')
axes[1].plot(times, b['early_only']['energy_dc_mwh'], 'o-', label='Early only')
axes[1].plot(times, b['loss_aware']['energy_dc_mwh'], 'o-', label='Optimal timing')
axes[1].axhline(0, color='black', linewidth=.7)
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Usable DC inventory (MWh)')
axes[1].legend(fontsize=8)
# Markers are exact boundaries; connecting straight lines are visual guides,
# not the exponential within-interval trajectories.

# %%
# Sensitivity, scaling and next action
# ------------------------------------
# Equal one-hour charge/service exposure cancels analytically. Early-only charge
# is exp(49*k)/(eta_c*eta_d); late charge is exp(k)/(eta_c*eta_d). The crossover
# k=log(50/35)/48 is 0.00743/hour. Rates below it favor early charging in this
# specific uncongested fixture. Capacity/import restrictions can change that.
# These are parameter stress cases, not probabilities or out-of-sample guarantees.
s = result['reports']['assess_sensitivity']
rates = list(map(float, s['rate_per_hour']))
late_fraction = [r['charge_mw'][2] / sum(r['charge_mw']) for r in s['rate_per_hour'].values()]
fig2, ax = plt.subplots(figsize=(6, 3.5), layout='constrained')
ax.plot(rates, late_fraction, 'o', label='Computed scenarios')
k_switch = s['switch_rate_per_hour']
ax.plot([0, k_switch, k_switch, max(rates)], [0, 0, 1, 1], ':',
        color='gray', label='Analytic preference; tie at crossover')
ax.set(xlabel='Continuous loss rate (1/hour)', ylabel='Fraction charged in late window', ylim=(-.05, 1.05))
ax.legend()
print('Feasible timing expense reduction EUR:', b['feasible_timing_cost_reduction_eur'])
print('Analytic objective gap EUR:', b['objective_gap_eur'])
print('Scaling (construction + solve + audit):', s['scaling'])
# Stored results include auxiliary/reserved-energy, price and import sensitivities,
# versions and one timing per size through 8760 intervals (17521 variables).
# Runtime is machine-dependent; sparse O(n) storage is not an O(n) solver-time claim.
# Next: measure usable inventory, self-discharge and auxiliaries, verify commercial
# import rights, then replay prospective service/price information. No thermal,
# ramp, variable hydro-head, aging, field calibration or market accreditation.
plt.show()
