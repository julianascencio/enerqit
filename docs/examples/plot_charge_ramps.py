"""
Continuous charging ramps: violations hidden by averages
==========================================================================

1. Context and question
--------------------------------------------------------------------------
`CEN's 24 December 2026 announcement
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
provides context for charging restrictions. This four-day-old source is not new
news or numerical calibration. We extend the prescribed-plan audit to continuous
linear ramps: does an interval-average check conceal excess near an endpoint?

2. Offline assumptions and reproduction
--------------------------------------------------------------------------
MIT synthetic fixture, UTC origin 2026-12-28T00:00Z. One elapsed hour, charge
ramps linearly from 0 to 2 AC MW against a 1 MW cap. Linear interpolation is a
declared assumption, not reconstruction of unobserved operational data.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_ramps_study
    MPLBACKEND=Agg python docs/examples/plot_charge_ramps.py

Installation uses network; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_ramps_study import run_charge_ramps_study

# %%
# 3. Reusable API and actual role
# ------------------------------------------------------------------------
# audit_charge_ramps accepts N+1 nonnegative AC MW boundary values for N UTC
# elapsed intervals. It reuses restriction endpoints, linearly interpolates
# boundary power and integrates positive excess using triangles/trapezoids.
# Overlapping caps use their minimum. No repair, clipping or dispatch occurs.
r=run_charge_ramps_study()
print('Agent:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Actual registered tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']
# Four registered tools plus finish through the existing generic QML Engineer.
# Scripted execution does not constitute independent review.

# %%
# 4. Same average, different restriction outcome
# ------------------------------------------------------------------------
assert b['average']['total_excess_ac_mwh']==0
assert b['flat']['total_excess_ac_mwh']==0
assert b['ramp']['total_excess_ac_mwh']==.25
assert b['ramp']['excess_duration_hours']==.5
assert b['ramp']['first_excess_hour']==.5
assert b['ramp']['peak_excess_supremum_ac_mw']==1
print('Benchmarks:',b)
t=np.linspace(0,1,201)
fig,ax=plt.subplots()
ax.plot(t,2*t,label='Linear ramp')
ax.axhline(1,label='Cap and average',color='black',linestyle='--')
ax.fill_between(t,1,2*t,where=t>.5,alpha=.3,label='Excess')
ax.set(xlabel='Elapsed UTC hours',ylabel='AC charging MW')
ax.legend()
fig.tight_layout()
# Independent triangular area: .5 hours * 1 MW / 2 = .25 MWh.
# Ramp and flat request each integrate to 1 AC MWh, so a hypothetical flat
# energy price gives equal purchase expense. That does not establish feasibility.
# This audit does not calculate actual stored energy or penalties/revenue.

# %%
# 5. Sensitivity, verification and limits
# ------------------------------------------------------------------------
s=r['reports']['assess_sensitivity']
assert np.allclose([v['total_excess_ac_mwh'] for v in s.values()],[.5625,.25,.0625,0])
print('Cap sensitivity:',s)
# Eight seeded independent adaptive-quadrature references cover multiple ramp
# intervals and overlapping restrictions. Tests check rising/falling/constant
# slopes, crossings at boundaries, no excess and malformed boundary arrays.
# Peak is a supremum, including limiting values at half-open window endpoints.
# First excess hour denotes the onset boundary, possibly a zero-excess crossing.
# Raw floating-point outputs have no hidden acceptance tolerance. No SOC, ramp-
# rate, thermal, voltage, grid stability or commercial certification is implied.
# Compiler bounds remain <=4096 intervals, <=128 restrictions and >=1e-6 h segments.
# Classical integration suffices: no quantum-inspired/hybrid/circuit/QPU run.
# Obtain licensed high-resolution traces before claiming observed linear ramps;
# independently validate timing and physical limits before operational use.
plt.show()
