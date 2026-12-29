"""
Charging uncertainty: a nominal pass is not a robust pass
================================================================================

Context and decision
--------------------------------------------------------------------------------
CEN's `24 December 2026 preventive measures
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
provide five-day-old context, not numerical calibration. A storage designer needs
to distinguish a certain violation from an ambiguous cap audit when power is
uncertain. This advances the measurement-validation gap recorded on 28 December.

Offline data and reproduction
--------------------------------------------------------------------------------
The MIT synthetic fixture starts at 2026-12-29T00:00Z. Over one elapsed hour,
nominal power ramps 0 to 1 MW; lower/upper envelopes end at .8/1.2 MW. The cap
is 1 MW. These are assumptions, not sensor specifications or observed traces.
Containment must hold between samples as well as at the endpoints.

Install and run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_envelope_study
    MPLBACKEND=Agg python docs/examples/plot_charge_envelope.py

Installation is networked; study and gallery execution are offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_envelope_study import run_charge_envelope_study

# %%
# Actual role invocation and reusable methods
# -------------------------------------------
# The same QML Engineer executes four registered tools plus finish. Numerical
# implementation lives in audit_charge_envelope, which integrates both ordered
# linear envelopes using audit_charge_ramps. Monotonicity of positive excess
# proves these bounds; no optimizer or sampling approximation is needed.
r=run_charge_envelope_study()
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Actual tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']
assert b['nominal']['total_excess_ac_mwh']==0
assert b['envelope']['outcome']=='indeterminate'
assert np.allclose(b['envelope']['excess_ac_mwh_bounds'],[0,1/60])
print('Results:',b)

# %%
# Independent reference and figure
# --------------------------------
# Upper ramp crosses the cap at 5/6 hour. Its excess triangle is
# (1/6 hour)*(0.2 MW)/2 = 1/60 MWh. Lower envelope never exceeds the cap.
# Nominal zero is insufficient evidence to clear this uncertain design.
t=np.linspace(0,1,201)
fig,ax=plt.subplots()
ax.fill_between(t,.8*t,1.2*t,alpha=.3,label='Declared pointwise band')
ax.plot(t,t,label='Nominal')
ax.axhline(1,color='black',linestyle='--',label='Cap')
ax.set(xlabel='Elapsed UTC hours',ylabel='AC charging MW')
ax.legend()
fig.tight_layout()

# %%
# Sensitivity, economics and limits
# ---------------------------------
# Widths 0/.1/.2/.4 MW at the last endpoint give upper excess
# 0/.00454545/.01666667/.05714286 MWh. More uncertainty changes the screening
# decision even though the nominal plan is unchanged. No probability of failure,
# actual penalty, realized savings or stored-energy benefit is estimated.
s=r['reports']['assess_sensitivity']
assert np.allclose([v['excess_ac_mwh_bounds'][1] for v in s.values()],
                  [0,1/220,1/60,2/35])
print('Sensitivity:',s)
# Eight seeded independent quadrature tests verify sharp extrema and containment
# of interior trajectories with overlapping restrictions. Sharpness assumes every
# trajectory within the band is admissible: energy/ramp/correlation constraints
# may tighten it. Endpoint accuracy alone cannot justify between-sample coverage.
# No SOC, thermal, voltage or stability certification; no equipment control.
# Classical integration only: no quantum-inspired, hybrid, circuit or QPU run.
# Next action: obtain licensed synchronized traces and a justified continuous
# error band, then independently review physical and commercial constraints.
plt.show()
