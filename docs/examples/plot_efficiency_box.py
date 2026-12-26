"""
Battery flexibility under directional efficiency uncertainty
====================================================================

1. Evidence and operator decision
--------------------------------------------------------------------
This advances efficiency uncertainty retained on 18 December, one day old.
`CBRE's 16 December market commentary
<https://www.cbre.com/insights/reports/countries-seek-more-grid-flexibility-solutions>`_
provides storage/grid-access context, not converter calibration or a verified
legal interpretation. The `IEA Renewables 2026 report
<https://www.iea.org/reports/renewables-2026>`_ remains dated 6 November; a fresh
search timestamp does not make it new news. No article supplies our inputs.

A storage engineer asks whether one prescribed AC response remains inside energy
bounds for EVERY constant charge/discharge efficiency pair in a declared box.
A nominal pass is not enough. This is a feasibility audit, not dispatch planning.

2. Offline assumptions and reproduction
--------------------------------------------------------------------
MIT-authored synthetic values: UTC hour starting 19 December 2026 00:00Z,
instantaneous AC endpoints [-1,+1] MW, initial usable energy .3 DC MWh,
capacity 1, efficiency bounds [.8,1] in both directions. Positive AC MW charges.
Nominal efficiencies .9; zero reserve, auxiliaries and losses in the main case.
These are boundary samples, not means. Bounds are assumptions, not confidence
intervals; no probability or real-world coverage is inferred.

Install and run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.efficiency_box_study
    MPLBACKEND=Agg python docs/examples/plot_efficiency_box.py

Installation needs network; ordinary study/gallery execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.efficiency_box_study import run_efficiency_box_study

# %%
# 3. Reusable envelope and actual registered agent run
# --------------------------------------------------------------------------------------------------------------
# audit_efficiency_box reuses sign-aware AC conversion and continuous inventory
# extrema. DC forcing increases with both directional efficiencies. The inventory
# ODE has a positive propagation kernel, so all-low and all-high corners bound
# the entire continuum pointwise. Lower corner controls the floor, upper corner
# capacity. Mixed corners cannot exceed either envelope. This applies to the
# same AC response and same losses/reserve/initial inventory in every scenario;
# it does not cover adaptive dispatch or state-dependent efficiency.
# The generic QML Engineer executes four registered tools plus finish in scripted
# mode; no LLM, physical controller or new role is involved.
r=run_efficiency_box_study()
b=r['reports']['benchmark_methods']
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
print('Benchmarks:',b)
assert r['success'] and not r['execution_authorized']
assert b['nominal']['audit']['feasible']
assert not b['envelope']['robust_feasible']

# %%
# 4. Independent analytic benchmark and decision
# --------------------------------------------------------------------------------------------------------------
# The negative half-ramp removes .25/eta_d MWh. At nominal .9, the minimum is
# .3-.25/.9 = .022222 MWh. At lower bound .8 it is -.0125, rejecting the box.
# Separately, a +1 MW constant charge from .1 MWh ends at .9 for eta=.8 but
# 1.1 for eta=1: checking only the least efficient corner misses a capacity breach.
# Negative inventory is an infeasibility diagnostic, never delivered energy.
# This prevents overconfident commitments within the declared model; it does not
# quantify tariffs, penalties, realized revenue or savings. Classical methods
# suffice; no quantum-inspired, hybrid, circuit or hardware execution is forced.
assert np.isclose(b['envelope']['lower_violation_dc_mwh'],.0125)
assert np.isclose(b['overflow']['upper_violation_dc_mwh'],.1)
fig,ax=plt.subplots(figsize=(7,4))
ax.bar(['Nominal minimum','Box minimum'],[.3-.25/.9,-.0125])
ax.axhline(0,color='black')
ax.set_ylabel('Minimum usable DC MWh')
fig.tight_layout()

# %%
# 5. Sensitivity, independent validation, resource limits and next action
# --------------------------------------------------------------------------------------------------------------
# Eight seeded independent AC ODE references include mixed corners and sampled
# interior pairs, unequal durations, reserve, auxiliaries and standing losses.
# Analytic counterexamples separately test both energy limits. Sampling supports
# implementation checks; the ordering argument, not sampling, covers the box.
# Unit-efficiency/zero-width bounds are ablations. The boundary for this floor
# case is eta_d >= .25/.3 = 5/6. The declared box is not a probability model.
s=r['reports']['assess_sensitivity']
print('Sensitivity:',s)
items=s['lower_efficiency']
fig,ax=plt.subplots(figsize=(6,4))
ax.plot([float(k) for k in items],[v['lower_violation_dc_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Lower efficiency bound',ylabel='Worst floor violation DC MWh')
fig.tight_layout()
# Two O(n) audits, at most 2048 original intervals and 4096 refined segments.
# Scaling times cover 1/64/2048 zero-power intervals, one timing per size; not
# worst-case root-solving performance or a speedup claim. All magnitude/time
# limits of audit_ac_ramp apply, including rejection of sub-resolution crossings.
# Next validate bounds with synchronized AC/DC measurements. Uncertain retention,
# SOC, adaptive control, nonlinear efficiency and current/thermal limits remain
# unprocessed; these results do not authorize deployment or certify equipment.
plt.show()
