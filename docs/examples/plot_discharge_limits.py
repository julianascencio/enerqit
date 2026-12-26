"""
Battery design screening: output power versus stored energy
============================================================================

1. Evidence and decision
----------------------------------------------------------------------------
`JLL's 21 December 2026 Cappeln announcement
<https://www.jll.com/en-uk/newsroom/axpo-acquires-99-mw-ready-to-build-cappeln-battery-storage-project>`_
reports separate power and storage-energy ratings for a ready-to-build project.
The 24 December secondary story is not a new transaction today. This motivates
screening MW and MWh separately; no project calibration or performance evaluation
is claimed. We advance the power-limit gap retained on 23 December, one day old.

A designer must distinguish inadequate converter/output power from insufficient
usable energy before deciding whether more MWh would solve a service shortfall.

2. Offline assumptions and reproduction
----------------------------------------------------------------------------
MIT synthetic inputs: one elapsed UTC hour starting 24 December 2026 00:00Z,
1 AC MW request, 2 initial usable DC MWh, unit efficiency, no losses or auxiliary
loads. Compare unlimited output with a declared .4 MW output cap. These inputs
are not derived from the announced project. Requests and caps are interval-
constant positive AC discharge MW, not signed ramp boundary samples.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.discharge_limits_study
    MPLBACKEND=Agg python docs/examples/plot_discharge_limits.py

Installation needs network; ordinary study/gallery execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.discharge_limits_study import run_discharge_limits_study

# %%
# 3. Reusable API and actual registered agent
# --------------------------------------------------------------------------
# discharge_survival now accepts optional aligned discharge_limit_ac_mw.
# Before exhaustion, actual power is min(request, cap); this power also enters
# the energy ODE, so clipping can delay exhaustion. None preserves prior behavior.
# Once exhausted, service stays off for the rest of the horizon. Output caps
# are declared inputs, not inferred thermal/current limits or dispatch commands.
r=run_discharge_limits_study()
b=r['reports']['benchmark_methods']
print('Agent:',r['agent_commit'],'fixture:',r['fixture_sha256'],'trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
# The unchanged generic QML Engineer executes four registered tools plus finish
# in scripted mode. This proves execution, not independent human review.

# %%
# 4. Actual balances and engineering implication
# --------------------------------------------------------------------------
# Unlimited baseline supplies 1 AC MWh. With .4 MW cap, only .4 AC MWh is
# supplied, .6 is unserved, and 1.6 DC MWh remains. More stored energy alone
# cannot cure this power-limited case. No cost, tariff or realized revenue claim.
a=b['unlimited']
c=b['limited']
assert a['total_unserved_ac_mwh']==0
assert np.isclose(c['total_unserved_ac_mwh'],.6)
assert c['total_exhaustion_unserved_ac_mwh']==0
assert np.isclose(c['usable_boundary_dc_mwh'][-1],1.6)
print('Benchmarks:',b)
fig,ax=plt.subplots()
ax.bar(['Unlimited output','0.4 MW cap'],[a['total_delivered_ac_mwh'],c['total_delivered_ac_mwh']])
ax.set_ylabel('Delivered AC energy (MWh)')
fig.tight_layout()

# %%
# 5. Both limits: an explicit accounting convention
# --------------------------------------------------------------------------
# Separate two-hour case: .5 initial MWh, 1 MW request, .5 MW cap. Exhaustion
# occurs after one hour. Requested 2 = delivered .5 + total shortfall 1.5 MWh.
# Apply power clipping FIRST over the whole horizon: (request-cap)*hours=1 MWh;
# remaining capped request minus delivery gives .5 MWh exhaustion shortfall.
# These sum without double counting even after shutdown. This convention is
# not unique causal attribution or a settlement rule; the order is explicit.
j=b['combined']
assert j['first_exhaustion_hours']==1
assert j['total_power_limited_unserved_ac_mwh']==1
assert j['total_exhaustion_unserved_ac_mwh']==.5
assert j['total_unserved_ac_mwh']==1.5

# %%
# 6. Sensitivity, independent references and limits
# --------------------------------------------------------------------------
s=r['reports']['assess_sensitivity']
print('Sensitivity and single runtime measurements:',s)
items=s['power_limit']
fig,ax=plt.subplots()
ax.plot([float(k) for k in items],[v['total_unserved_ac_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Output cap (AC MW)',ylabel='Unserved requested AC MWh')
fig.tight_layout()
# Eight seeded independent event-ODE references include efficiency, auxiliaries,
# reserve and losses. Tests check changing/zero limits, conservation, decomposition,
# backward compatibility and malformed limits. O(n), maximum 4096 intervals;
# single 1/64/4096 timings are not worst-case performance or a speedup claim.
# Classical physical calculations suffice; no quantum-inspired/hybrid/circuit/QPU
# execution. No measured calibration, AC voltage/current/thermal model, recharge,
# restart or commercial accreditation. Post-shutdown reserve dynamics remain
# outside this model. Next obtain licensed converter ratings and test traces
# to calibrate output limits before using the screening result for design.
plt.show()
