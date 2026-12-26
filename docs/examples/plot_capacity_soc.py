"""
Battery response readiness with uncertain usable capacity
================================================================================================================

1. Context and decision
----------------------------------------------------------------------------------------------------------------
The `New Jersey BPU announcement of 16 December 2026
<https://www.nj.gov/bpu/newsroom/2026/approved/20261216.html>`_ reports 810 MW of
battery awards. Publication and award dates match; this is five-day-old context,
found after extending the 72-hour search to seven days. It does not supply usable
MWh, SOC measurements or calibration for these calculations. This example advances
usable-capacity uncertainty retained in the 20 December backlog, one day old.
It does not evaluate the awarded projects or reproduce their projected benefits.

A storage engineer must decide whether a prescribed one-hour response remains
within battery inventory limits when both usable capacity and starting SOC are
uncertain. Initial energy and the upper constraint share the SAME capacity.
Treating them independently can create impossible combinations and false alarms.

2. Offline inputs and reproduction
----------------------------------------------------------------------------------------------------------------
MIT-authored synthetic assumptions: UTC hour starting 21 December 2026 00:00Z;
constant -0.6 AC MW withdrawal; usable capacity [0.8,1.2] DC MWh; starting usable
SOC [0.75,0.85]; both constant directional efficiency ranges [0.8,1]. Losses,
reserve and auxiliaries are zero in this benchmark, but tested independently.
Positive AC MW charges; boundary samples are instantaneous, not interval means.
SOC is the fraction of usable capacity EXCLUDING reserve, not raw BMS SOC or a
percentage. Every capacity/SOC/efficiency combination is admitted, but initial
energy is always SOC times its own capacity. No probabilities are assumed.

Install and execute::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.capacity_soc_study
    MPLBACKEND=Agg python docs/examples/plot_capacity_soc.py

Installation needs network. The study and gallery run offline without credentials.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.capacity_soc_study import run_capacity_soc_study

# %%
# 3. Reusable method and actual role execution
# --------------------------------------------------------------------------------------------------------------
# audit_capacity_soc_box reuses the sign-aware AC ramp conversion and continuous
# inventory extrema. For fixed losses, reserve, auxiliaries and response,
# E(t)=a(t)*s*C+b(t), where 0<a<=1. E grows with C,s; E-C has derivative a*s-1<=0
# in C. Both worst violations use MINIMUM capacity: low SOC/efficiencies for the
# floor, high SOC/efficiencies for overflow. The overflow witness bounds the
# margin E-C, not absolute energy across capacities. This is a physical ordering
# argument, not a sampling-based guarantee, optimizer or control policy.
# The unchanged generic QML role executes four registered tools plus finish in
# scripted mode. Its trace proves tool execution, not independent review.
r=run_capacity_soc_study()
b=r['reports']['benchmark_methods']
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
print('Benchmarks:',b)
assert r['success'] and not r['execution_authorized']
assert b['nominal']['robust_feasible'] and not b['coupled']['robust_feasible']

# %%
# 4. Actual results, independent balances and commercial interpretation
# --------------------------------------------------------------------------------------------------------------
# Nominal C=1, s=.8 starts at .8 DC MWh and ends at .05 at eta_d=.8: it passes.
# At C=.8, s=.75 the initial energy is .6; required DC energy is .6/.8=.75,
# producing a .15 MWh deficit. Available AC energy is .6*.8=.48 MWh, so .12 of
# the requested .6 AC MWh cannot be delivered. Negative inventory is an audit
# diagnostic, never physical delivery. No price, tariff, penalty or realized
# savings is modeled. A commitment needs measured calibration and market review.
# A separate +.2 MW charge with C=.8, s=.85 reaches .88 DC MWh: .08 overflow.
# Classical physical propagation solves these checks; no quantum-inspired,
# hybrid, circuit or hardware execution is useful or claimed here.
assert np.isclose(b['coupled']['lower_violation_dc_mwh'],.15)
assert np.isclose(b['overflow']['upper_violation_dc_mwh'],.08)
fig,ax=plt.subplots(figsize=(7,4))
ax.bar(['Nominal discharge','Capacity/SOC discharge','Capacity/SOC charge'],
       [0,b['coupled']['lower_violation_dc_mwh'],b['overflow']['upper_violation_dc_mwh']])
ax.set_ylabel('Inventory violation (DC MWh)')
fig.tight_layout()

# %%
# 5. Correlation ablation, sensitivity and scaling
# --------------------------------------------------------------------------------------------------------------
# In an idle lossless battery at s=.8, each admissible capacity is feasible.
# Incorrectly crossing initial energy .8*1.2=.96 with a DIFFERENT capacity .8
# suggests .16 MWh excess. The coupled model correctly reports zero violation.
# The existing independent-initial-energy API rejects that cross-pair at input;
# this new API represents the physically consistent family instead.
assert b['idle']['robust_feasible']
print('Independent capacity/energy cross-pair false excess:',
      b['hand_reference']['false_independent_idle_excess_dc_mwh'])
s=r['reports']['assess_sensitivity']
print('Sensitivity and scaling:',s)
items=s['capacity_lower_bound']
fig,ax=plt.subplots(figsize=(6,4))
ax.plot([float(k) for k in items],
        [v['lower_violation_dc_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Minimum usable capacity (DC MWh)',ylabel='Worst floor violation (DC MWh)')
fig.tight_layout()
# Two O(n) audits; at most 2048 original intervals and 4096 refined intervals.
# Single timings at 1/64/2048 idle intervals are not worst-case performance.
# Eight seeded independent ODE references include mixed/interior points,
# unequal intervals, loss, fixed reserve and auxiliaries. Hand balances cover
# both limits and an interior dip missed by endpoint-only checking.

# %%
# 6. Limits and next practical action
# --------------------------------------------------------------------------------------------------------------
# Fixed usable capacity within a response; fixed absolute reserve; no capacity-
# dependent power, loss, auxiliary demand or efficiency. Capacity degradation
# during delivery, uncertain retention, adaptive control, thermal/current limits
# and nonrectangular parameter dependence are excluded. Capacity/SOC bounds must
# be calibrated at commitment time. Raw BMS SOC requires an explicit validated
# conversion; the API does not infer one. Next obtain licensed capacity tests and
# synchronized AC/DC/BMS observations. No EDI connector or field data is used.
# AI-authored reference tests are not independent human scientific approval.
plt.show()
