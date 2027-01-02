"""
Common sensor bias and hidden charging excursions
================================================================================

Context and question
--------------------------------------------------------------------------------
This advances the measurement-accuracy gap recorded on 31 December 2026. CEN's
`24 December 2026 preventive measures
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
are eight-day-old backlog context, not fresh news or sensor calibration.
A storage designer must distinguish reported endpoint power from true power.

Data and reproduction
--------------------------------------------------------------------------------
MIT synthetic assumptions: reported 0.8 MW at UTC 2027-01-01T00:00Z and one hour
later; cap 1 MW; absolute slew 1.2 MW/hour. A single constant additive calibration
bias lies in [-0.1, 0.1] MW across the entire horizon. These are not observations or
OEM accuracy specifications. Drifting bias and independent noise are excluded.

Run after installation::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_bias_study
    MPLBACKEND=Agg python docs/examples/plot_charge_bias.py

Installation is networked; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_bias_study import run_charge_bias_study

# %%
# Actual role and reusable API
# ------------------------------------------------------------------------------
# audit_charge_bias evaluates lower/upper constant shifts with audit_charge_slew.
# Constant shifts preserve slew. Monotonicity and attainable endpoint-cone paths
# give sharp excess bounds within this declared model. No sample clipping occurs.
r=run_charge_bias_study()
print('Agent commit:',r['agent_commit'],'fixture hash:',r['fixture_sha256'])
print('Actual tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']['bias']
assert np.allclose(b['reported_reference']['excess_ac_mwh_bounds'],[0,2/15])
assert np.allclose(b['excess_ac_mwh_bounds'],[0,5/24])
print('Common-bias excess bounds:',b['excess_ac_mwh_bounds'])

# %%
# Independent reference and figure
# ------------------------------------------------------------------------------
# Upper bias raises endpoint power to 0.9 MW, upper tent peak to 1.5 MW.
# Excess triangle base 5/6 hour, height 0.5 MW gives 5/24 AC MWh. Ignoring bias gives
# 2/15 MWh upper excess; endpoint interpolation alone reports zero.
# The 0.075 MWh increase in possible excess is not realized cost or penalty.
t=np.linspace(0,1,301)
fig,ax=plt.subplots()
ax.plot(t,np.minimum(.8+1.2*t,.8+1.2*(1-t)),label='Zero-bias upper path')
ax.plot(t,np.minimum(.9+1.2*t,.9+1.2*(1-t)),label='Upper-bias upper path')
ax.axhline(1,color='black',linestyle='--',label='Cap')
ax.set(xlabel='Elapsed UTC hours',ylabel='AC charging MW')
ax.legend()
fig.tight_layout()

# %%
# Sensitivity and limits
# ------------------------------------------------------------------------------
s=r['reports']['assess_sensitivity']
assert np.allclose([v['excess_ac_mwh_bounds'][1] for v in s.values()],
                  [2/15,.16875,5/24,.3])
print('Bias half-width sensitivity:',s)
# Eight seeded independent direct-cone quadratures verify bounds. Zero-bias
# identity, zero-slew and invalid shifted-power cases are tested. Bounds are
# conditional, not probabilistic confidence. Exact timing, common bias and slew
# require evidence. Coupled SOC/energy/thermal constraints may tighten bounds.
# Three bounded slew audits; no quantum-inspired/hybrid/circuit/QPU run.
# Next practical action: obtain traceable calibration and synchronized traces
# before clearing an uncertain design. No dispatch or commercial certification.
plt.show()
