"""
Loss-aware recharge before the service path is known
======================================================================

1. News, backlog and the operator's decision
----------------------------------------------------------------------
`NESO's 10 December 2026 connection announcement
<https://www.neso.energy/first-energy-projects-hook-electricity-grid-major-reform-britains-connections-process-delivers>`_
reports first exports from new projects after connections reform. The publication
and announcement dates coincide; the completed plant rating is not its measured
export on that day. This is grid context, not battery calibration.

This example advances the common-path loss-coupling gap recorded 10 December
(two days old). A storage engineer commits charging before learning which of two
mandatory service paths occurs. Can one affordable schedule respect capacity,
losses, auxiliaries and terminal inventory in every declared path? Separate
perfect-foresight optimizations cannot answer that question.

2. Offline reproduction and data boundaries
----------------------------------------------------------------------
All inputs below are authored MIT synthetic stress assumptions. No third-party
observations, customer contracts, or article text are redistributed. Four
one-hour UTC intervals start 12 December 2026 00:00Z. Continuous decay of 2%/hour
is intentionally high, not a typical battery estimate. News supplies no parameter
calibration or statistical path probabilities.

Install and execute from the checkout::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.common_loss_study
    MPLBACKEND=Agg python docs/examples/plot_common_loss_recharge.py

Installation fetches the pinned optional agent package. Once installed, the
study/gallery run offline; no credentials, LLM or paid quantum jobs are needed.
"""
import json
from importlib.resources import files

import matplotlib.pyplot as plt
import numpy as np

from enerqit.common_loss_study import run_common_loss_study

# %%
# 3. Preprocess and inspect aligned physical quantities
# ----------------------------------------------------------------------
# The service alternatives are [0,1,0,0] and [0,0,0,2] AC MW. They are NOT
# simultaneous obligations. Import permissions are [3,0,3,0] AC MW. Usable
# capacity is 3 DC MWh; initial 0, terminal minimum .1, inaccessible reserve .2.
# Both efficiencies are .9; auxiliaries consume .01 DC MW in every interval.
# Prices [10,10,1,1] are EUR/AC MWh. No sale/salvage credit is assigned to surplus.
# Elapsed UTC durations avoid timezone/DST ambiguity. No learned preprocessing.
data = json.loads(files('enerqit').joinpath('data/common_loss_20261212.json').read_text())
a = data['inputs']
times = np.r_[0, np.cumsum(a['hours'])]
assert np.asarray(data['paths_mw']).shape == (2, len(a['hours']))

# %%
# 4. Reusable method and actual agent/tool trace
# ----------------------------------------------------------------------
# enerqit.common_recharge.plan_common_recharge uses a single q_t for all paths,
# plus separate inventory constraints. The exact transition is
# s_next = exp(-k*h)*s + phi*(eta_c*q-d/eta_d-aux-k*R),
# phi = (1-exp(-k*h))/k, with phi=h at k=0. Constant-input states are monotone
# within intervals, so endpoint bounds enforce continuous inventory feasibility.
# The existing generic QML Engineer calls four bounded research tools then finish.
# Its scripted planner and registered callbacks are real; no autonomous dispatch.
r = run_common_loss_study()
b = r['reports']['benchmark_methods']
common = b['common']
print('Agent commit:', r['agent_commit'], 'fixture SHA256:', r['fixture_sha256'])
print('Tool trace:', r['trace'])
assert r['success'] and not r['execution_authorized']
assert np.isclose(common['cost_eur'], b['analytic_cost_eur'], atol=1e-8, rtol=0)

# %%
# 5. Benchmark, independent reference and economic meaning
# ----------------------------------------------------------------------
# The hand reference sets path A's floor after hour 2 and path B's terminal
# floor to equality. At these prices earlier energy costs more per retained
# terminal MWh, so minimum early charge and cheap late recharge are optimal;
# remaining capacity bounds are slack. Tests use a separate matrix-exponential
# polygon enumeration on 12 nonuniform random cases plus continuous ODE replay.
# The common purchase costs EUR14.3641. Path-specific oracles cost EUR13.0553 and
# EUR2.9792, requiring advance path knowledge. Do NOT average them as expected cost.
# Ignoring BOTH losses and auxiliaries costs EUR13.6914, but breaches the energy
# floor by .04923/.04262 DC MWh under full physics. These are requested-trajectory
# violations, not measured unserved AC energy. Its apparent saving is infeasible.
labels = ['Path A oracle', 'Path B oracle', 'Common', 'Unaware (infeasible)']
costs = [x['cost_eur'] for x in common['individual']] + [common['cost_eur'], b['unaware']['cost_eur']]
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].bar(labels, costs, color=['gray', 'gray', 'steelblue', 'tomato'])
axes[0].tick_params(axis='x', labelrotation=25)
axes[0].set_ylabel('Synthetic purchase EUR')
for j, state in enumerate(common['energy_dc_mwh']):
    axes[1].plot(times, state, marker='o', label=f'Common, path {j+1}')
axes[1].axhline(a['capacity_dc_mwh'], color='black', linestyle=':', label='Capacity')
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Usable DC MWh')
axes[1].legend()
fig.tight_layout()
print(dict(common_cost_eur=common['cost_eur'], oracle_cost_eur=costs[:2],
           analytical_gap_eur=b['analytic_gap_eur'],
           unaware_floor_violations_dc_mwh=[x['lower_violation_dc_mwh'] for x in b['unaware_audits']]))
# Lines connect boundary values only, not the exact exponential trajectories.

# %%
# 6. Sensitivity, ablation and bounded scaling
# ----------------------------------------------------------------------
# Capacity 2 DC MWh is insufficient; 2.4 and above pass these declared paths.
# Sweep loss rates and auxiliaries independently. These are engineering scenarios,
# not uncertainty confidence intervals. The rate-zero case retains auxiliaries;
# the auxiliary-zero case retains proportional losses. No solver tuning/ML split.
s = r['reports']['assess_sensitivity']
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
for ax, name, unit in zip(axes, ['loss_rate_per_hour', 'auxiliary_dc_mw'],
                          ['Continuous loss rate (1/hour)', 'Auxiliary DC MW']):
    cases = s[name]
    ax.plot([float(k) for k in cases], [v['cost_eur'] for v in cases.values()], 'o-')
    ax.set(xlabel=unit, ylabel='Common purchase EUR')
fig.tight_layout()
print('Capacity status:', {k:v['status'] for k,v in s['capacity_dc_mwh'].items()})
print('Scaling (construction, individual baselines, solve, audits):', s['scaling'])
# Maximum benchmark is 16 paths x 256 intervals = 4096 entries, 4368 variables.
# Runtime is one local run per size, not a hardware-independent performance claim.

# %%
# 7. Limits and next practical action
# ----------------------------------------------------------------------
# The guarantee covers only the declared paths. Rates, auxiliaries and prices
# are known and identical across paths. No adaptive information sets, unseen-path
# reliability, export revenue, tariffs, degradation, thermal dynamics, ramp/current
# limits, variable hydro head or shared connection are represented. Perfect-
# foresight baselines are information-relaxed bounds, not deployable policies.
# Classical LP solves this continuous model; quantum-inspired/hybrid/QPU methods
# were not run and no quantum advantage is claimed. Next: obtain operator-approved
# paths and commitment timing, verify import rights and calibrate measured losses,
# then perform independent review and prospective asset validation.
plt.show()
