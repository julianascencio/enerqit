"""
Charging-cap screening with interval-valued measurements
================================================================================

Context and decision
--------------------------------------------------------------------------------
Zelestra's `30 December 2026 announcement
<https://zelestra.energy/en/news/zelestra-axpo-three-hybrid-agreements-spain>`_
describes future hybrid solar/storage contracts, not calibrated operating data.
This example advances the measurement-noise gap recorded on 1 January. A storage
designer must reconcile uncertain samples with a justified continuous slew limit
before clearing charging power. No parameters below come from that announcement.

Offline inputs and installation
--------------------------------------------------------------------------------
The MIT synthetic fixture starts at 2027-01-02T00:00:00Z, with two one-hour
intervals, a 0.5 MW cap, lower samples [0,0,0] MW, upper samples [0.5,2,0.5] MW,
and absolute slew 0.5 MW/hour. Bounds permit all rate-consistent combinations;
this is not statistical independence or a constant calibration-bias model.

Install once (network required), then run offline::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_sample_bands_study
    MPLBACKEND=Agg python docs/examples/plot_charge_sample_bands.py
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_sample_bands_study import run_charge_sample_bands_study
from enerqit.charge_windows import audit_charge_ramps

# %%
# Actual role invocation and reusable API
# --------------------------------------------------------------------------------
# audit_charge_sample_bands propagates lower and upper cones in both directions.
# Monotonicity then gives attainable minimum and maximum power trajectories.
r=run_charge_sample_bands_study()
print('Agent:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']['bands']
assert b['tightened_upper_ac_mw']==[.5,1,.5]
assert np.allclose(b['excess_ac_mwh_bounds'],[0,.5])

# %%
# Benchmark and independent reference
# --------------------------------------------------------------------------------
# Interpolating raw upper samples gives 1.5 MWh excess, but violates the rate
# constraint. It is an assumption-based diagnostic, not a feasible dispatch.
naive=audit_charge_ramps([.5,2,.5],[1,1],[.5,.5],[])
assert np.isclose(naive['total_excess_ac_mwh'],1.5)
# The feasible maximum is a tent with base 2 hours and excess height 0.5 MW:
# area = 2 * 0.5 / 2 = 0.5 MWh. The zero lower trajectory is feasible.
print('Interpolation diagnostic:',naive['total_excess_ac_mwh'])
print('Sharp rate-consistent excess bounds:',b['excess_ac_mwh_bounds'])
t=np.linspace(0,2,301)
upper=np.minimum(.5+.5*t,.5+.5*(2-t))
fig,ax=plt.subplots()
ax.plot([0,1,2],[.5,2,.5],'o--',label='Raw upper sample interpolation')
ax.plot(t,upper,label='Rate-consistent upper envelope')
ax.axhline(.5,color='black',linestyle=':',label='Charging cap')
ax.set(xlabel='Elapsed UTC hours',ylabel='AC MW')
ax.legend()
fig.tight_layout()

# %%
# Sensitivity, economics and limits
# --------------------------------------------------------------------------------
s=r['reports']['assess_sensitivity']
values=[v['excess_ac_mwh_bounds'][1] for v in s.values()]
assert np.allclose(values,[0,.25,.5,1])
print('Rate sensitivity (0, 0.25, 0.5, 1 MW/hour):',values)
# No revenue, penalty or savings follow from these synthetic energy bounds.
# The decision is whether the evidence is sufficient to clear a proposed design;
# positive upper and zero lower bounds remain indeterminate. Calibrate accuracy
# and continuous rate, obtain licensed synchronized traces, and check SOC,
# thermal and commercial constraints. No probabilistic confidence is inferred.
# Classical integration only: no quantum-inspired, hybrid, circuit or QPU run.
plt.show()
