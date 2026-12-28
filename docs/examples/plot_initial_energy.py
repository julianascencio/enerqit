"""
Battery readiness with uncertain starting energy
================================================================================================================

1. Evidence and operator decision
----------------------------------------------------------------------------------------------------------------
This advances initial-energy uncertainty retained on 19 December, one day old.
The `IEA Renewables 2026 report <https://www.iea.org/reports/renewables-2026>`_
remains dated 6 November; a fresh search timestamp is not a new publication.
The `ENTSO-E winter outlook <https://www.entsoe.eu/outlooks/seasonal/>`_ supplies
adequacy context, and `CBRE's 16 December commentary
<https://www.cbre.com/insights/reports/countries-seek-more-grid-flexibility-solutions>`_
supplies market context. None calibrates this battery or validates its SOC sensor.

Before accepting a service, a storage engineer needs the entire declared range
of initial usable energy and directional efficiencies to respect inventory limits.
A point estimate of starting energy can pass when the joint uncertainty box fails.

2. Offline inputs and reproduction
----------------------------------------------------------------------------------------------------------------
MIT-authored synthetic assumptions: one elapsed UTC hour starting 20 December
2026 00:00Z; constant -0.8 AC MW withdrawal; usable capacity 2 DC MWh; initial
usable energy [0.9,1.1] DC MWh, point estimate 1; both efficiency ranges [0.8,1].
Reserve, losses and auxiliary demand are zero in this fixture. Positive AC MW
charges. Boundary power is instantaneous, not an hourly mean. Initial energy is
usable DC MWh, NOT SOC percent; any conversion from a sensor must be justified
upstream with usable capacity and reserve. Bounds are engineered assumptions,
not calibrated confidence intervals or independent random distributions.

Install and execute::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.initial_energy_study
    MPLBACKEND=Agg python docs/examples/plot_initial_energy.py

Installation needs network; the ordinary study and gallery run offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.initial_energy_study import run_initial_energy_study

# %%
# 3. Reusable API and actual agent invocation
# --------------------------------------------------------------------------------------------------------------
# audit_efficiency_box accepts exactly one of initial_dc_mwh (existing scalar)
# or initial_dc_mwh_bounds=[lower,upper]. Bounds must lie within usable capacity.
# Initial inventory has positive coefficient exp(-integral(k dt)). Combining its
# lower/upper endpoints with the corresponding efficiency corners therefore
# bounds every trajectory in the joint rectangular set. Lower corner controls
# floor, upper corner capacity. This is a fixed-response audit, not a controller.
# The unchanged generic QML role executes four registered tools plus finish in
# scripted mode, without LLM planning or hardware commands.
r=run_initial_energy_study()
b=r['reports']['benchmark_methods']
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
print('Benchmarks:',b)
assert r['success'] and not r['execution_authorized']
assert b['nominal']['robust_feasible'] and not b['joint']['robust_feasible']

# %%
# 4. Independent analytic reference and business interpretation
# --------------------------------------------------------------------------------------------------------------
# At minimum discharge efficiency .8, the service withdraws .8/.8=1 DC MWh.
# Starting at the point estimate 1 just passes; starting at .9 reaches -.1.
# Negative inventory diagnoses an impossible request, never physical delivery.
# A separate +.8 MW charging case with 1.8 MWh capacity starts as high as 1.1;
# at unit charge efficiency it reaches 1.9, exceeding capacity by .1 MWh.
# These errors matter before a flexibility commitment, but no tariff, penalty,
# realized revenue or savings is modeled. Classical physical propagation suffices;
# no quantum-inspired, hybrid, circuit or hardware method was executed.
assert np.isclose(b['joint']['lower_violation_dc_mwh'],.1)
assert np.isclose(b['overflow']['upper_violation_dc_mwh'],.1)
fig,ax=plt.subplots(figsize=(7,4))
ax.bar(['Point estimate','Joint lower bound'],[0,-.1])
ax.axhline(0,color='black')
ax.set_ylabel('Worst terminal usable energy (DC MWh)')
fig.tight_layout()

# %%
# 5. Sensitivity, reference tests and practical limits
# --------------------------------------------------------------------------------------------------------------
# Eight seeded independent AC ODE references include mixed/interior triples of
# initial energy and efficiencies, unequal durations, reserve, losses and
# auxiliaries. Hand energy balances check both limits. Degenerate bounds reproduce
# the scalar API; both/neither inputs, malformed intervals and out-of-capacity
# values are rejected. The ordering argument covers the continuum; sampling
# alone would not prove it. A rectangle may be conservative if combinations
# are physically correlated; no such dependence is inferred from this fixture.
s=r['reports']['assess_sensitivity']
print('Sensitivity and scaling:',s)
items=s['half_width']
fig,ax=plt.subplots(figsize=(6,4))
ax.plot([float(k) for k in items],[v['lower_violation_dc_mwh'] for v in items.values()],'o-')
ax.set(xlabel='Initial-energy half-width (DC MWh)',ylabel='Worst floor violation (DC MWh)')
fig.tight_layout()
# Two O(n) audits; 2048 original intervals maximum. Scaling records one timing
# for 1/64/2048 zero-power intervals, not a worst-case or speedup benchmark.
# The declared initial range must be valid at commitment time. Next calibrate
# synchronized AC/DC energy and sensor uncertainty. Retention/usable-capacity
# uncertainty, state-dependent efficiency, adaptive control, thermal/current
# limits and commercial accreditation remain outstanding. No field certification.
plt.show()
