"""
Between-sample charging excursions
================================================================================

Context and assumptions
--------------------------------------------------------------------------------
CEN's `24 December 2026 preventive measures
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
provide seven-day-old context, not calibration. This advances the continuous-band
gap recorded on 29 December: endpoint-only checks cannot rule out hidden peaks.
A designer needs bounds on excess energy before clearing a charging request.

MIT synthetic assumptions: exact samples .8 MW at UTC2026-12-31T00:00Z and one
hour later; cap1MW; maximum absolute slew1.2MW/hour. These are not observations
or verified inverter limits. Rate and synchronized sample accuracy need evidence.

Reproduce offline after installation::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_slew_study
    MPLBACKEND=Agg python docs/examples/plot_charge_slew.py
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_slew_study import run_charge_slew_study

# %%
# Actual agent and reusable method
# ------------------------------------------------------------------------------
# The current QML Engineer calls four registered tools plus finish. EnerQit's
# audit_charge_slew intersects endpoint rate cones and the nonnegative floor,
# refines their breakpoints, then uses audit_charge_envelope for cap accounting.
r=run_charge_slew_study()
print('Agent commit:',r['agent_commit'],'fixture hash:',r['fixture_sha256'])
print('Actual tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']['slew']
assert b['sample_interpolation']['total_excess_ac_mwh']==0
assert np.allclose(b['excess_ac_mwh_bounds'],[0,2/15])
print('Excess AC MWh bounds:',b['excess_ac_mwh_bounds'])

# %%
# Independent reference and engineering decision
# ------------------------------------------------------------------------------
# The upper tent peaks at1.4MW halfway through the hour. Excess triangle has
# base2/3hour,height.4MW,area2/15ACMWh. Linear sample interpolation reports zero.
# Equal endpoint readings cannot clear the design: obtain a tighter validated
# slew limit or faster measurements. No actual penalty or revenue is inferred.
t=np.linspace(0,1,301)
upper=np.minimum(.8+1.2*t,.8+1.2*(1-t))
lower=np.maximum(0,np.maximum(.8-1.2*t,.8-1.2*(1-t)))
fig,ax=plt.subplots()
ax.fill_between(t,lower,upper,alpha=.3,label='Attainable rate band')
ax.axhline(.8,label='Sample interpolation')
ax.axhline(1,color='black',linestyle='--',label='Cap')
ax.set(xlabel='Elapsed UTC hours',ylabel='AC charging MW')
ax.legend()
fig.tight_layout()

# %%
# Sensitivity and validity
# ------------------------------------------------------------------------------
s=r['reports']['assess_sensitivity']
assert np.allclose([v['excess_ac_mwh_bounds'][1] for v in s.values()],[0,0,.05,2/15])
print('Slew sensitivity:',s)
# Lipschitz continuity implies endpoint cones. Their min/max are attainable
# envelopes with the declared global rate and exact samples. Other energy/SOC,
# thermal, correlation or commercial constraints may tighten these bounds.
# Eight seeded independent quadrature references, zero-rate and zero-power
# cases verify the implementation; incompatible samples are rejected.
# <=512 original intervals; >=1e-6hour refined segments required. Near-coincident
# breakpoints can be rejected rather than silently merged. No stochastic coverage,
# measured calibration, dispatch or grid-stability certification. Classical
# mathematics only; no quantum-inspired/hybrid/circuit/QPU run or advantage.
plt.show()
