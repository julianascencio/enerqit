"""
Recharge with discrete charging-step limits
============================================================================

1. Context and decision
----------------------------------------------------------------------------
`NIB's 14 December financing announcement
<https://www.nib.int/news/nib-finances-battery-energy-storage-systems-in-denmark>`_
and its `loan record dated 11 December
<https://www.nib.int/loan/bmedf-aps-86829>`_ concern a Danish battery portfolio.
They provide investment context, not controller limits or price calibration.
This example advances the ramping backlog retained on 15 December, one day old.

A storage engineer asks how much charging-setpoint restrictions change the least
purchase cost for a mandatory service commitment. The restriction here is a
finite difference in charging MW at interval boundaries. It is NOT continuous
slew dynamics, a grid-code ramp certificate, or a bound on net discharge changes.

2. Offline inputs, alignment and reproduction
----------------------------------------------------------------------------
All numbers are MIT-authored synthetic assumptions. Three one-hour UTC intervals
start 16 December 2026 00:00Z. Mandatory service is [0,0,1] AC MW, charging
permission [2,2,0] MW, price [10,100,0] EUR/MWh, usable capacity 2 DC MWh,
initial energy zero, unit efficiencies and zero standing loss/auxiliaries.
Previous charging setpoint is zero. Each boundary permits at most 0.5 MW change.
No observed plant data, statistical fitting or empirical probabilities are used.

Install and execute::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_steps_study
    MPLBACKEND=Agg python docs/examples/plot_charge_steps.py

Dependency installation needs network access; the ordinary study then runs offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_steps_study import run_charge_steps_study

# %%
# 3. Reusable API and actual agent invocation
# --------------------------------------------------------------------------
# plan_common_recharge accepts charge_step_limit_mw and previous_charge_mw.
# Limit[t] bounds abs(q[t]-q[t-1]), with the supplied previous value for t=0.
# Limits are MW per boundary; unequal interval durations DO NOT rescale them.
# No post-horizon shutdown is imposed. The common vector is constrained across
# every service/auxiliary/loss scenario. Individual optima relax step restrictions
# as well as common-control restrictions and are optimistic lower bounds.
# The generic QML Engineer executes four registered tools plus finish using
# scripted planning; neither an LLM nor a physical controller runs.
r=run_charge_steps_study()
b=r['reports']['benchmark_methods']
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
assert r['success'] and not r['execution_authorized']

# %%
# 4. Independent reference and economic comparison
# --------------------------------------------------------------------------
# The final charging value is zero by permission. Therefore q0<=0.5 and
# q1<=0.5. Energy delivery requires q0+q1>=1, forcing [0.5,0.5,0] and EUR55.
# Without restrictions [1,0,0] costs EUR10, but violates the declared limits by
# 0.5 MW. Limits of 0.49 make the service infeasible; 0.75 gives EUR32.50.
# The EUR45 difference is additional modeled purchase, not realized savings,
# expected cost, revenue or an estimate for the announced NIB portfolio.
assert abs(b['gap_eur'])<1e-8
assert b['infeasible']['status']=='infeasible'
assert np.isclose(b['unconstrained_step_violation_mw'],.5)
fig,axs=plt.subplots(1,2,figsize=(10,4))
for key in ('unconstrained','constrained'):
    axs[0].step(range(3),b[key]['charge_mw'],where='mid',label=key)
axs[0].set(xlabel='UTC interval index',ylabel='Charging AC MW')
axs[0].legend()
axs[1].bar(['Unrestricted\n(violates limit)','Step-limited'],[10,b['constrained']['cost_eur']])
axs[1].set_ylabel('Synthetic purchase EUR')
fig.tight_layout()
print('Benchmarks:',b)

# %%
# 5. Sensitivity, independent validation and next action
# --------------------------------------------------------------------------
# Eight seeded references enumerate all vertices of a two-variable feasible
# polygon, without an LP solver, including nonunit efficiency, unequal duration,
# previous charging and infeasibility. Tests also cover loss-scenario coupling,
# single-interval horizon semantics and malformed inputs. Step-size ablation
# includes zero, infeasible and inactive bounds. Scaling duplicates 1/8/64 paths;
# one timing per size includes baseline and audit work, not a speedup claim.
s=r['reports']['assess_sensitivity']
print('Sensitivity and scaling:',s)
valid=[(float(k),v['cost_eur']) for k,v in s['step'].items() if v['status']=='optimal']
fig,ax=plt.subplots(figsize=(6,4))
ax.plot(np.array(valid)[:,0],np.array(valid)[:,1],'o-')
ax.set(xlabel='Allowed charging change (MW per boundary)',ylabel='Purchase EUR')
fig.tight_layout()
# Classical sparse LP suffices; no quantum-inspired/hybrid/QPU method executed.
# Next obtain controller-specific limits and validate continuous net-power
# response, thermal/current limits and import rights separately. Finite-difference
# feasibility alone cannot certify equipment or grid-code compliance.
plt.show()
