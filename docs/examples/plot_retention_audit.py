"""
Battery response under declared retention trajectories
==========================================================================

1. Evidence and operator decision
--------------------------------------------------------------------------
This advances uncertain retention retained on 21 December (one day old).
The `NJBPU 16 December award announcement
<https://www.nj.gov/bpu/newsroom/2026/approved/20261216.html>`_ remains storage
context, not battery calibration. Fresh 22 December coverage supplies no loss
measurements. Before committing a response, an engineer must check all declared
loss trajectories rather than choose the favorable one. This study covers only
finite supplied paths, not every possible loss rate or an adaptive policy.

2. Offline inputs and reproduction
--------------------------------------------------------------------------
MIT synthetic assumptions: two elapsed UTC hours starting 22 December 00:00Z,
1 usable DC MWh initially full, -.5 AC MW, unit directional efficiencies,
zero reserve/auxiliaries. Compare constant loss 0 and .1 per hour. The latter is
an intentionally severe stress assumption, not a typical battery estimate.
Instantaneous AC boundary power is linearly interpolated; positive charges.
Rates are interval-constant and each row remains a complete paired trajectory.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.retention_audit_study
    MPLBACKEND=Agg python docs/examples/plot_retention_audit.py

Installation needs network; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.retention_audit_study import run_retention_audit_study

# %%
# 3. Reusable API and actual agent invocation
# ------------------------------------------------------------------------
# audit_retention_paths reuses two capacity/SOC/efficiency corner audits for
# each loss row. The same prescribed response applies to every row. It returns
# all path reports and first worst floor/overflow row indices, zero-based.
# No cross-interval combinations, probabilities or continuum guarantee inferred.
# The unchanged generic QML Engineer executes four registered tools plus finish
# in scripted mode; protocol success is not independent scientific approval.
r=run_retention_audit_study()
b=r['reports']['benchmark_methods']
print('Agent:',r['agent_commit'],'fixture:',r['fixture_sha256'],'trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
d=b['discharge']
assert d['paths'][0]['robust_feasible'] and not d['declared_paths_feasible']

# %%
# 4. Analytic reference, ablation and business consequence
# ------------------------------------------------------------------------
# Zero loss ends at zero and passes. At k=.1, E(t)=6*exp(-.1*t)-5, giving
# E(2)=-.08761548 MWh. Depletion actually occurs at 10*log(6/5)=1.823216 h:
# remaining requested energy .5*(2-t)=.088392 AC MWh cannot be delivered.
# Post-depletion negative energy is diagnostic, not physical operation. The
# terminal deficit differs from undelivered energy because extrapolated losses
# no longer describe physical storage. No market price, penalty or savings claim.
assert np.isclose(d['lower_violation_dc_mwh'],5-6*np.exp(-.2))
print('Floor violation:',d['lower_violation_dc_mwh'])
print('Unavailable AC energy:',.5*(2-10*np.log(6/5)))
# For a separate +.1 MW response starting at .9 MWh, zero loss overflows by .1,
# while k=.1 remains below capacity. Different rows can govern different limits.
assert b['charge']['worst_overflow_path']==0
assert np.isclose(b['charge']['upper_violation_dc_mwh'],.1)
fig,ax=plt.subplots()
ax.bar(['Zero loss','Stress loss'],[p['lower_violation_dc_mwh'] for p in d['paths']])
ax.set_ylabel('Floor violation (DC MWh)')
fig.tight_layout()

# %%
# 5. Sensitivity, scaling and limitations
# ------------------------------------------------------------------------
# Five seeded independent ODE references include unequal intervals, paired rates,
# reserve, auxiliaries and signed ramps. Hand balances check both limits.
# Finite paths are crossed with the same capacity/SOC/efficiency rectangle;
# other parameter dependence is not represented. No measured validation.
s=r['reports']['assess_sensitivity']
print('Sensitivity and single timings:',s)
items=s['loss_rate']
fig,ax=plt.subplots()
ax.plot([float(k) for k in items],[v['lower_violation_dc_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Stress loss rate (1/h)',ylabel='Floor violation (DC MWh)')
fig.tight_layout()
# O(paths*intervals); at most 64 rows and 16384 original path-interval pairs.
# Single timings at 1/8/64 paths are not worst-case performance measurements.
# Classical physical auditing suffices; no quantum-inspired/hybrid/circuit/QPU
# execution. Next calibrate licensed retention trajectories and SOC/capacity,
# then assess unsampled rates, adaptive response and commercial accreditation.
plt.show()
