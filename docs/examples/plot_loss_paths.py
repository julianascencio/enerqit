"""
Recharge under uncertain retention
==================================

1. Context and engineering decision
----------------------------------------------------------------------------
The `IEA flexibility chapter <https://www.iea.org/reports/electricity-2026/flexibility>`_
provides general storage/flexibility context, not battery calibration or a new
15 December announcement. The `14 December NESO report
<https://www.neso.energy/document/391601/download>`_ separates next-day forecasts
from previous-day market summaries; neither supplies asset retention measurements.
This advances the parameter-uncertainty backlog retained on 14 December.

A storage engineer commits charging before the effective loss path is known.
The decision minimizes purchase EUR while preserving inventory bounds for every
specified joint service/loss scenario. No dispatch or accreditation is authorized.

2. Offline inputs and reproduction
----------------------------------------------------------------------------
All inputs are MIT-authored synthetic assumptions. Two one-hour intervals start
15 December 2026 00:00 UTC. Each scenario requires [0,1] AC MW discharge. Charging
permission is [2,0] MW, price 40 EUR/MWh, usable capacity 1.5 DC MWh, initial and
terminal-minimum energy zero. Efficiencies are one; auxiliaries and reserve zero.
Loss alternatives are [0,0] and [.1,.1] per hour. This high rate is a stress case,
NOT typical battery self-discharge. No empirical probabilities or data fitting.

Install and run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.loss_paths_study
    MPLBACKEND=Agg python docs/examples/plot_loss_paths.py

Installation needs network access; the study and gallery then run offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.loss_paths_study import run_loss_paths_study

# %%
# 3. Reusable method and actual role invocation
# ----------------------------------------------------------------------------
# plan_common_recharge(..., loss_rate_paths_per_hour=...) pairs each rate row
# with its service and optional auxiliary row. Shared loss_rate_per_hour is
# mutually exclusive. Rates are constant within each aligned interval, in 1/hour;
# controls remain identical across paths. No arbitrary marginal combinations
# or adaptive recourse are implied. Reserve/efficiencies remain common.
# The generic QML Engineer executes four registered tools plus finish using
# scripted planning. It is an actual bounded tool run, not LLM or QPU execution.
r=run_loss_paths_study()
b=r['reports']['benchmark_methods']
print('Agent:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
assert r['success'] and not r['execution_authorized']

# %%
# 4. Independent reference and business interpretation
# ----------------------------------------------------------------------------
# With k=.1/hour and one-hour intervals, phi=(1-exp(-k))/k. Terminal
# energy is exp(-k)*phi*q-phi; thus q>=exp(k). Zero-loss peak energy is q,
# hence capacity must also be >=exp(k). Cost is 40*exp(.1), about EUR44.21.
# Nominal EUR40 charging violates the high-loss floor. At capacity 1.08,
# each path separately is feasible but their common feasible set is empty.
# The extra EUR4.21 is modeled purchase for a finite-scenario guarantee, not
# realized savings, expected cost or a revenue forecast.
assert abs(b['gap_eur'])<1e-8
assert b['tight_capacity']['reason']=='no_common_schedule'
print('Reference/optimized EUR:',b['analytic_cost_eur'],b['robust']['cost_eur'])
print('Nominal floor violation DC MWh:',b['nominal_high_aux_audit']['lower_violation_dc_mwh'])
fig,axs=plt.subplots(1,2,figsize=(10,4))
axs[0].bar(['Nominal\n(infeasible)','Both paths'],[b['nominal']['cost_eur'],b['robust']['cost_eur']])
axs[0].set_ylabel('Synthetic purchase EUR')
for j,e in enumerate(b['robust']['energy_dc_mwh']):
    axs[1].plot(range(3),e,'o-',label=f'Loss scenario {j+1}')
axs[1].set(xlabel='Elapsed UTC hours',ylabel='Usable DC MWh')
axs[1].legend()
fig.tight_layout()

# %%
# 5. Sensitivity, scaling and limitations
# ----------------------------------------------------------------------------
# Capacity and rate sweeps include a zero-rate ablation; scaling uses 2/8/64
# declared scenarios, two intervals, one timing per size, including individual
# baselines and audits. Eight seeded independent affine intersections use matrix
# exponentials, nonunit efficiency, reserve, variable durations and auxiliaries;
# continuous ODE replay checks interior trajectories and endpoints.
# All methods are classical LP/reference calculations. No quantum-inspired or
# hybrid advantage claim. Guarantees cover declared paired paths only, not
# unseen rates or arbitrary parameter uncertainty. Thermal/ramp/current limits
# and measured calibration remain pending. Next obtain loss measurements and
# independently approve scenarios, charging rights and commitment timing.
s=r['reports']['assess_sensitivity']
print('Capacity:',s['capacity'],'scaling:',s['scaling'])
fig,ax=plt.subplots(figsize=(6,4))
vals=[(float(k),v['cost_eur']) for k,v in s['high_rate'].items() if v['status']=='optimal']
ax.plot(np.array(vals)[:,0],np.array(vals)[:,1],'o-')
ax.set(xlabel='High-path loss rate (1/hour)',ylabel='Modeled purchase EUR')
fig.tight_layout()
plt.show()
