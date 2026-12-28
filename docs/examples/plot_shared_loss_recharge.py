"""
Allocate shared charging capacity under different storage losses
======================================================================

1. Context and precise decision
----------------------------------------------------------------------
`ERCOT public notices <https://www.ercot.com/services/comm/mkt_notices/notices>`_
show operational notices and cancellations dated 11–12 December 2026. They do
not reveal the network models or asset parameters needed to simulate those events.
This example instead advances the shared-import loss-coupling backlog recorded
10 December (three days old), not a reconstructed ERCOT operation.

A portfolio engineer must meet two simultaneous known discharge obligations
behind a shared gross import cap. Which battery should get scarce late charging
when their standing losses differ? Independently optimized batteries can violate
the connection limit. Export cannot offset gross charging in this model.

2. Offline inputs, dependencies and preprocessing
----------------------------------------------------------------------
All numbers are MIT-authored synthetic assumptions; no observations are copied.
Three one-hour UTC intervals start 13 December 2026 00:00Z. Each battery delivers
1 AC MW in the final hour, starts empty, has 3 usable DC MWh and unit conversion
efficiency. Initial/terminal minimum are zero. Continuous loss rates 0.1 and
0.01/hour are deliberately high stresses, not typical battery calibration.
Prices are 1 EUR/AC MWh; gross import caps are [3,1,0] MW. No sale/salvage credit.

Run from the checkout::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.shared_loss_study
    MPLBACKEND=Agg python docs/examples/plot_shared_loss_recharge.py

Installing dependencies needs network access; execution then stays offline.
There is no LLM, credential, hardware or paid quantum integration.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.shared_loss_study import run_shared_loss_study

# %%
# 3. Reusable method and actual agent invocation
# ----------------------------------------------------------------------
# plan_shared_import accepts per-asset rates, auxiliaries and physical reserve.
# States obey s_next=exp(-k*h)*s+phi*(eta_c*q-d/eta_d-aux-k*R), with
# phi=(1-exp(-k*h))/k, h at k=0. R is inaccessible but its losses are funded.
# Each battery has independent states; all charge controls share a gross cap.
# Constant forcing makes within-interval states monotone; endpoints suffice.
# The generic QML Engineer executes four registered tools plus finish using its
# scripted planner. Numerical methods remain reusable in enerqit.shared_import.
r = run_shared_loss_study()
b = r['reports']['benchmark_methods']
shared = b['shared']
print('Agent commit:', r['agent_commit'], 'fixture SHA256:', r['fixture_sha256'])
print('Actual tool trace:', r['trace'])
assert r['success'] and not r['execution_authorized']
assert np.isclose(b['gap_eur'], 0, atol=1e-8)

# %%
# 4. Independent analytic benchmark and economic interpretation
# ----------------------------------------------------------------------
# Equal one-hour charge/service exposures cancel in the terminal equation:
# q_early*exp(-2k)+q_late*exp(-k)>=1. One late MW saves exp(k)-1 early purchase
# cost, so the high-loss battery receives the available late MW first. The
# resulting early charges are exp(.2)-exp(.1) and exp(.02); capacity is slack.
# Coordinated expense EUR2.136433 matches this reference. Feasible early-only
# expense is EUR2.241604. The EUR0.105171 difference is conditional modeled
# purchase reduction, not realized savings. Independent expense EUR2.115221 is
# infeasible: simultaneous late imports exceed the cap by 1.115221 MW.
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(['Independent\n(infeasible)', 'Coordinated', 'Early only'],
            [b['independent_cost_eur'], shared['cost_eur'], b['early_only']['cost_eur']],
            color=['tomato', 'steelblue', 'gray'])
axes[0].set_ylabel('Synthetic purchase EUR')
for j, state in enumerate(shared['energy_dc_mwh']):
    axes[1].plot(range(4), state, marker='o', label=f'Battery {j+1}')
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Usable DC MWh')
axes[1].legend()
fig.tight_layout()
# Lines connect boundary points, not the exact exponential trajectory.
print('Benchmark:', {k:b[k] for k in ('analytic_cost_eur','gap_eur','independent_cap_violation_mw')})

# %%
# 5. Sensitivity, scaling and independent scientific tests
# ----------------------------------------------------------------------
# Sweep only the late cap, keeping obligations/physics fixed. Early-only is the
# zero-late-cap ablation. Scaling repeats the pair for 2/8/32 assets, reporting
# construction + individual baselines + joint solve + audits (one local run).
# Eight seeded two-interval cases independently use matrix exponentials to derive
# required charge and the exact shared feasibility threshold. ODE integration
# checks interior states with nonunit efficiencies, unequal durations, auxiliary
# consumption and reserve losses. Legacy/None inputs and invalid physics are tested.
s = r['reports']['assess_sensitivity']
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot([float(k) for k in s['late_cap']], [v['cost_eur'] for v in s['late_cap'].values()], 'o-')
ax.set(xlabel='Late gross import cap (AC MW)', ylabel='Coordinated purchase EUR')
fig.tight_layout()
print('Scaling:', s['scaling'])

# %%
# 6. Limits and practical next action
# ----------------------------------------------------------------------
# This is a deterministic energy-store calculation, not a network/security study.
# No internal transfers, net connection accounting, uncertain paths, degradation,
# thermal/ramp/current limits or variable hydro head. Gross import permissions and
# meter boundaries must be verified before field use. Calibrate measured losses,
# auxiliaries and simultaneous obligations, then independently review/validate.
# Classical continuous LP is sufficient: no quantum-inspired, hybrid or QPU run,
# and no quantum advantage or probabilistic reliability claim.
plt.show()
