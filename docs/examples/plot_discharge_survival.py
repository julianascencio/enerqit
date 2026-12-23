"""
Battery discharge survival and unserved energy
============================================================================

1. Context and engineering question
----------------------------------------------------------------------------
`PJM's 22 December 2026 capacity-auction report
<https://insidelines.pjm.com/pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply/>`_
reports a projected reliability requirement shortfall for 2029/2030. Publication
and announcement dates are 22 December; delivery is future, not today's outage.
This motivates checking how long storage can supply a requested service. It does
not calibrate this battery, reproduce PJM accreditation or predict system outages.

2. Offline assumptions and reproduction
----------------------------------------------------------------------------
MIT synthetic inputs: two UTC hours from 23 December 2026 00:00Z; 1 usable DC
MWh; .5 AC MW discharge; unit efficiency; zero auxiliaries and reserve. Compare
zero loss with an intentionally severe .1/hour stress rate, not a typical battery
estimate. Requests are positive interval-constant discharge MW, not signed ramp
boundary samples. No recharge or recovery is allowed during the modeled horizon.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.discharge_survival_study
    MPLBACKEND=Agg python docs/examples/plot_discharge_survival.py

Installation needs network. The study/gallery execute offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.discharge_survival_study import run_discharge_survival_study

# %%
# 3. Reusable method and actual agent execution
# --------------------------------------------------------------------------
# discharge_survival reuses exact standing-loss retention/exposure. Before
# exhaustion E'=-p/eta-aux-k*(E+R). Within each interval the first zero occurs at
# log1p(k*E/d)/k, d=p/eta+aux+k*R, or E/d at zero loss. Pure exponential decay
# with no constant withdrawal has no finite zero. After exhaustion service stays
# off for the rest of the horizon; subsequent reserve/auxiliary dynamics are
# outside this model. Existing audit methods deliberately extrapolate diagnostic
# negative states; firm_service_power instead selects a sustainable constant MW.
# This method scores a prescribed varying request with an explicit shutdown rule.
r=run_discharge_survival_study()
b=r['reports']['benchmark_methods']
print('Agent:',r['agent_commit'],'fixture:',r['fixture_sha256'],'trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
# Same generic QML Engineer, four registered tools plus finish, scripted mode.
# This establishes execution, not independent review or dispatch authorization.

# %%
# 4. Analytic reference and economic interpretation
# --------------------------------------------------------------------------
# Lossless baseline completes the request exactly at exhaustion time 2 hours.
# Stress case E=6*exp(-.1*t)-5 reaches zero at 10*log(1.2)=1.823216 hours.
# Delivered energy is .911608 AC MWh; unserved request is .088392 AC MWh.
# Terminal extrapolated DC deficit .087615 MWh is a different quantity, because
# its post-depletion trajectory does not represent physical delivery. No tariff,
# penalty, revenue or realized savings is inferred; revise an unsupported service
# before a commitment, subject to measured validation and commercial review.
s=b['stress']
z=b['lossless']
assert np.isclose(s['first_exhaustion_hours'],10*np.log(1.2))
assert np.isclose(s['total_unserved_ac_mwh'],1-5*np.log(1.2))
assert z['total_unserved_ac_mwh']==0
print('Benchmarks:',b)
fig,ax=plt.subplots()
ax.bar(['Lossless','Stress'],[z['total_unserved_ac_mwh'],s['total_unserved_ac_mwh']])
ax.set_ylabel('Unserved requested AC energy (MWh)')
fig.tight_layout()

# %%
# 5. Sensitivity, verification and limits
# --------------------------------------------------------------------------
# Eight seeded independent solve_ivp event references include DC auxiliaries,
# reserve and efficiency. Tests also cover exact horizon exhaustion, multiple
# intervals, initially empty storage, pure decay and invalid bounds.
q=r['reports']['assess_sensitivity']
print('Sensitivity and single runtime measurements:',q)
items=q['loss_rate']
fig,ax=plt.subplots()
ax.plot([float(k) for k in items],[v['total_unserved_ac_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Loss rate (1/h)',ylabel='Unserved requested AC MWh')
fig.tight_layout()
# O(n), maximum 4096 intervals; single 1/64/4096 interval timings are not a
# worst-case performance estimate. No quantum-inspired, hybrid, circuit or QPU
# execution: classical physical calculations suffice. No calibrated observations,
# power/current/thermal limits, restart behavior or accreditation are modeled.
# Next validate synchronized licensed AC/DC/SOC and shutdown observations.
plt.show()
