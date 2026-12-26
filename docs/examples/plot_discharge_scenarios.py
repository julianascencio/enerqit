"""
Battery design: paired discharge scenarios
==========================================================================

1. Context and decision
--------------------------------------------------------------------------
`JLL's 21 December 2026 announcement
<https://www.jll.com/en-uk/newsroom/axpo-acquires-99-mw-ready-to-build-cappeln-battery-storage-project>`_
provides context for treating MW and MWh separately. This four-day-old source
motivates advancing the 24 December backlog, not a new Christmas Day event.
A designer needs to know whether a fixed service request survives several joint
energy and output-limit assumptions. No announced project is calibrated here.

2. Offline data and reproduction
--------------------------------------------------------------------------
MIT-authored synthetic fixture, UTC start 2026-12-25T00:00:00Z: 1 AC MW for
one hour. Three joint cases have (initial DC MWh, AC MW limit) equal to
(1,1), (.5,1), (2,.4). Unit efficiency, no auxiliary load or standing loss.
These are assumptions, not operating observations or scenario probabilities.

Run after installation::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.discharge_scenarios_study
    MPLBACKEND=Agg python docs/examples/plot_discharge_scenarios.py

Installation uses network; execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.discharge_scenarios_study import run_discharge_scenarios_study

# %%
# 3. Reusable method and actual role invocation
# ------------------------------------------------------------------------
# DischargeScenario keeps each row's initial inventory, efficiency, losses,
# auxiliaries, reserve and cap trajectory together. audit_discharge_scenarios
# reuses discharge_survival for every row and reports the maximum total
# unserved AC MWh with its first attaining index. No cross-row/time mixing.
r=run_discharge_scenarios_study()
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Actual registered tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']
# The generic QML Engineer executes four registered tools plus finish, scripted.
# This is protocol execution, not independent review or an LLM-generated score.

# %%
# 4. Baseline, stress outcomes and business interpretation
# ------------------------------------------------------------------------
assert b['nominal']['worst_unserved_ac_mwh']==0
s=b['paired']
assert np.isclose(s['worst_unserved_ac_mwh'],.6)
assert s['worst_scenario_index']==2
v=[x['total_unserved_ac_mwh'] for x in s['scenarios']]
assert np.allclose(v,[0,.5,.6])
print('Results:',b)
fig,ax=plt.subplots()
ax.bar(['Nominal','Low energy','Low output power'],v)
ax.set_ylabel('Unserved AC energy (MWh)')
fig.tight_layout()
# Nominal screening alone misses both adverse cases. The energy-limited case
# exhausts at .5 hours, while the power-limited case retains 1.6 DC MWh.
# Converter capacity and stored energy need different procurement responses.
# No costs, probabilities, expected unserved energy or realized revenue estimated.

# %%
# 5. Sensitivity, scaling and independent references
# ------------------------------------------------------------------------
print('Leave-one-out sensitivity and timings:',r['reports']['assess_sensitivity'])
# Removing the power-limited row lowers worst shortfall from .6 to .5 MWh.
# Removing either other row leaves .6. These are sample-set effects, not confidence
# intervals. Eight seeded zero-loss cumulative-energy references are independent
# of the core event formula. Existing core ODE tests cover nonzero losses.
# 1/16/64-row timing samples are single measurements, not speedup evidence.

# %%
# 6. Limits and next step
# ------------------------------------------------------------------------
# Finite enumeration only: <=64 scenarios and <=16384 scenario-interval pairs.
# No unsampled continuum guarantee, thermal model, adaptive policy or recharge.
# Each scenario independently latches off at exhaustion. A row is a joint
# trajectory, not permission to combine interval-wise extremes from other rows.
# Classical physical integration suffices; no quantum-inspired/hybrid/QPU run.
# Obtain licensed joint AC/DC/BMS observations and review scenario coverage before
# using the result for procurement. AI-authored tests are not independent review.
plt.show()
