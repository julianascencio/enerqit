"""
Recharge planning with partial-interval restrictions
==========================================================================

1. Context and decision
--------------------------------------------------------------------------
`Chile's grid operator announced preventive measures on 24 December 2026
<https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/>`_
including possible charging limitations. This is motivation, not calibration:
no numeric cap or exact implementation date is inferred. We study how declared
restrictions affect a designer's recharge feasibility and purchase expense.

2. Synthetic offline inputs
--------------------------------------------------------------------------
Three elapsed UTC hours from 2026-12-26T00:00Z. First two permit 1 AC MW
charging, third requires 1 AC MW discharge. Capacity 1 DC MWh, initially empty,
unit efficiencies, no losses/auxiliaries. Prices 20/80/0 EUR/MWh are assumptions.
A declared zero-charge restriction covers elapsed hours [.5,1). None of these
numbers describes a Chilean asset, market price, stability requirement or tariff.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.charge_windows_study
    MPLBACKEND=Agg python docs/examples/plot_charge_windows.py

Installation is networked; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.charge_windows_study import run_charge_windows_study

# %%
# 3. Reusable method and actual agent invocation
# ------------------------------------------------------------------------
# compile_charge_windows splits the time grid at every declared restriction
# endpoint. Overlapping limits take the minimum; half-open endpoints do not
# restrict the next interval. Parent indices repeat interval-constant discharge,
# prices and other coefficients for the existing plan_recharge LP.
# It also supplies conservative unsplit caps for an hourly implementation.
r=run_charge_windows_study()
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Actual registered tool trace:',r['trace'])
assert r['success'] and not r['execution_authorized']
b=r['reports']['benchmark_methods']
# Four registered tools plus finish execute through the existing generic QML
# Engineer. Scripted execution is not independent review or operational authority.

# %%
# 4. Classical baseline, exact partition and conservative alternative
# ------------------------------------------------------------------------
costs=[b[k]['cost_eur'] for k in ('unrestricted','refined','conservative')]
assert np.allclose(costs,[20,50,80])
print('Results:',b)
fig,ax=plt.subplots()
ax.bar(['Ignores restriction','Exact partition','Conservative hourly'],costs)
ax.set_ylabel('Synthetic purchase expense (EUR)')
fig.tight_layout()
# Independent reference: .5 MWh cheap + .5 MWh expensive = 50 EUR.
# Conservative hourly cap suppresses the entire cheap hour: 80 EUR.
# Ignoring the window costs 20 EUR but violates it, so is not a feasible saving.
# Averaging the first-hour cap to .5 MW would still permit charging during the
# prohibited half hour. Splitting avoids that false feasibility claim.
# Exact refinement saves 30 synthetic EUR versus a feasible coarse plan, not
# realized revenue. Both feasible methods deliver the same 1 MWh obligation.

# %%
# 5. Sensitivity, validation and limits
# ------------------------------------------------------------------------
print('Restriction-start sensitivity:',r['reports']['assess_sensitivity'])
# Start times 0/.25/.5/.75 leave 1/1.25/1.5/1.75 MWh total import headroom.
# Headroom is not deliverable energy; efficiencies, losses and capacity still
# belong in the physical solver. Eight seeded independent minute-grid integrals
# check overlapping cap headroom. Tests cover half-open boundaries and malformed
# restrictions. <=4096 original intervals and <=128 windows; tiny subintervals
# below 1e-6 h fail explicitly rather than silently rounding away a restriction.
# No power-system stability model, grid-forming verification, adaptive policy,
# measured calibration or accreditation. Classical LP suffices; no quantum-
# inspired, hybrid, circuit or QPU execution. Next acquire actual authorized
# cap windows and validate timing with the operator before operational use.
plt.show()
