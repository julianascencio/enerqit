"""
Audit charging plans without averaging away violations
==========================================================================

1. Context and question
--------------------------------------------------------------------------
`CEN's 24 December 2026 announcement
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
provides context for declared battery charging restrictions. We advance the
one-day-old audit gap; this is not a new announcement or Chilean calibration.
Can an existing hourly charging plan exceed a restriction despite matching its
hourly average? Quantify excess MW, MWh, duration and first affected time.

2. Offline assumptions and reproduction
--------------------------------------------------------------------------
MIT synthetic fixture, UTC origin 2026-12-27T00:00Z. Two charging hours followed
by a 1 MWh discharge obligation; initial energy zero, capacity 1 DC MWh, unit
efficiencies, no losses/auxiliaries. Prices 20/80/0 EUR/MWh; a declared zero-charge
window [.5,1)h. These are assumptions, not tariffs or actual operator limits.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_audit_study
    MPLBACKEND=Agg python docs/examples/plot_charge_audit.py

Installation is networked; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_audit_study import run_charge_audit_study

# %%
# 3. Reusable audit and actual registered role
# ------------------------------------------------------------------------
# audit_charge_windows reuses the endpoint compiler and maps prescribed charge
# onto its subintervals. Integrate max(charge-minimum_cap,0) once, even where
# restrictions overlap. It never clips, repairs or executes the schedule.
r=run_charge_audit_study()
print('Agent:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Actual registered tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']
# Four registered tools plus finish through the existing generic QML Engineer;
# scripted execution, not independent review or operational authorization.

# %%
# 4. Actual outcomes and independent reference
# ------------------------------------------------------------------------
keys=['unrestricted','averaged','refined']
excess=[b[k]['total_excess_ac_mwh'] for k in keys]
assert np.allclose(excess,[.5,.25,0])
assert b['averaged']['peak_excess_ac_mw']==.5
assert b['averaged']['excess_duration_hours']==.5
assert b['averaged']['first_excess_hour']==.5
assert np.isclose(b['refined_plan']['cost_eur'],50)
print('Benchmarks:',b)
fig,ax=plt.subplots()
ax.bar(keys,excess)
ax.set_ylabel('Charging above declared cap (AC MWh)')
fig.tight_layout()
# Independent reference: .5 MW during prohibited .5 h = .25 MWh excess.
# Averaged and refined plans each buy .5 MWh cheap and .5 MWh expensive for
# 50 synthetic EUR, but only the refined plan respects the exact window.
# Unrestricted 20 EUR plan exceeds the cap by .5 MWh. Cost alone cannot establish
# feasibility; no penalty rate, realized savings or service revenue estimated.

# %%
# 5. Sensitivity, validation and limits
# ------------------------------------------------------------------------
print('First-hour charging sensitivity:',r['reports']['assess_sensitivity'])
# First-hour powers 0/.25/.5/.75/1 MW yield 0/.125/.25/.375/.5 MWh excess.
# Eight seeded independent minute-grid integrals test overlapping restrictions.
# Tests cover base caps, half-open endpoints, no violation and invalid schedules.
# Returns raw floating-point diagnostics without acceptance tolerance. A zero
# excess does not certify SOC/energy, ramp, stability or commercial feasibility.
# Compiler bounds remain <=4096 intervals, <=128 restrictions, >=1e-6 h segments.
# No probabilities, thermal model, grid-forming verification, dispatch or quantum
# execution. Next obtain licensed synchronized schedules and authorized windows,
# then independently review timing and physical feasibility before operational use.
plt.show()
