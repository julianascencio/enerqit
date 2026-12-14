"""
Recharge when auxiliary demand is uncertain
======================================================================

1. Context and decision
----------------------------------------------------------------------
`Alight's 10 December 2026 announcement
<https://www.alight-energy.com/alight-adds-30-mw-battery-to-solar-park-in-finland/>`_
reports battery construction at Eurajoki, targeting operation in Q4 2027.
Coverage dated 13 December is not a new commissioning event. The announcement
provides storage/grid context, not auxiliary-load calibration.

This advances the uncertain-auxiliaries backlog recorded 2 December (12 days old).
An engineer commits one charging vector before learning the auxiliary-consumption
path. High consumption risks depletion; low consumption can leave too much stored
energy. Can the SAME schedule satisfy both inventory bounds for every scenario?

2. Offline inputs and reproduction
----------------------------------------------------------------------
All numbers are MIT-authored synthetic assumptions, not Eurajoki observations.
Two one-hour UTC intervals start 14 December 2026 00:00Z. Both alternatives require
[0,1] AC MW service. Auxiliary alternatives are [0,0] and [.1,.1] DC MW, paired
with the corresponding service rows. There are no empirical probabilities.
Usable capacity is 1.3 DC MWh, initial/terminal minimum zero, import permission
[2,0] AC MW, price [40,40] EUR/AC MWh. Unit efficiencies and zero standing loss
isolate this uncertainty; tests also exercise nonunit efficiency/losses/reserve.

Install and execute from the checkout::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.auxiliary_paths_study
    MPLBACKEND=Agg python docs/examples/plot_auxiliary_paths.py

Dependency installation needs network access. The ordinary study/gallery then
runs offline without credentials, LLM or paid quantum jobs.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.auxiliary_paths_study import run_auxiliary_paths_study

# %%
# 3. Reusable API, preprocessing and actual agent trace
# ----------------------------------------------------------------------
# plan_common_recharge(..., auxiliary_paths_dc_mw=...) accepts one aligned DC
# auxiliary row per AC service path, mutually exclusive with shared auxiliary_dc_mw.
# Rows describe joint alternatives, NOT independently sampled marginal bounds.
# Preprocessing is explicit alignment of consecutive UTC intervals; no ML fitting.
# Every scenario has its own inventory but shares exactly the same charging vector.
# Fixed loss rates/reserve remain common. The existing generic QML Engineer calls
# four registered tools plus finish with scripted planning; this is not dispatch.
r = run_auxiliary_paths_study()
b = r['reports']['benchmark_methods']
print('Agent commit:', r['agent_commit'], 'fixture SHA256:', r['fixture_sha256'])
print('Actual tool trace:', r['trace'])
assert r['success'] and not r['execution_authorized']
assert abs(b['gap_eur']) < 1e-8

# %%
# 4. Benchmark and independent hand calculation
# ----------------------------------------------------------------------
# High-auxiliary terminal energy is q - .1 - 1 - .1, so q>=1.2 MW.
# Low-auxiliary peak energy is q, so q<=capacity. With capacity 1.3, the optimum
# q=1.2 costs EUR48; nominal zero-auxiliary q=1 costs EUR40 but leaves a requested
# energy-floor violation of .2 DC MWh under high auxiliaries. This is not a
# measurement of unserved AC energy. EUR8 is extra modeled purchase for a finite-
# scenario guarantee, not an expected cost or realized saving.
# At capacity 1.1, each scenario remains individually feasible, but no common
# schedule exists: q>=1.2 and q<=1.1 conflict. Checking only high auxiliaries
# would miss overflow in the low-consumption scenario.
assert b['tight_capacity']['reason'] == 'no_common_schedule'
assert np.isclose(b['nominal_high_aux_audit']['lower_violation_dc_mwh'], .2)
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(['Nominal\n(infeasible)', 'Both scenarios'],
            [b['nominal']['cost_eur'], b['robust']['cost_eur']], color=['tomato','steelblue'])
axes[0].set_ylabel('Synthetic purchase EUR')
for j, state in enumerate(b['robust']['energy_dc_mwh']):
    axes[1].plot(range(3), state, marker='o', label=f'Auxiliary scenario {j+1}')
axes[1].axhline(1.3, color='black', linestyle=':', label='Capacity')
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Usable DC MWh')
axes[1].legend()
fig.tight_layout()
print('Cost and reference:', b['robust']['cost_eur'], b['analytic_cost_eur'])

# %%
# 5. Sensitivity, scaling and independent scientific evidence
# ----------------------------------------------------------------------
# Sweeps expose capacity and high-auxiliary thresholds, including infeasible
# outcomes. Zero auxiliary is the ablation. Eight seeded references independently
# eliminate states with matrix exponentials, intersect lower AND upper feasible
# intervals, and verify feasible trajectories by continuous ODE integration.
# Scaling uses 2/8/64 scenarios and two intervals, timing baseline construction,
# joint solve and audits. Single local runs are not hardware-independent speedups.
s = r['reports']['assess_sensitivity']
print('Capacity sweep:', s['capacity'])
print('Auxiliary sweep:', s['high_aux'])
print('Scaling:', s['scaling'])
fig, ax = plt.subplots(figsize=(6, 4))
valid = [(float(k), v['cost_eur']) for k,v in s['high_aux'].items() if v['status']=='optimal']
ax.plot([x for x,y in valid], [y for x,y in valid], 'o-')
ax.set(xlabel='High-scenario auxiliary DC MW', ylabel='Common purchase EUR',
       title='Feasible sampled cases only; 0.2 MW is infeasible')
fig.tight_layout()

# %%
# 6. Limits and practical next action
# ----------------------------------------------------------------------
# Only declared joint scenarios are guaranteed. No probability estimates, adaptive
# recourse, arbitrary cross-combinations, thermal/ramp/current constraints or
# market accreditation. Conversion, loss rates and reserve remain known/common.
# Classical continuous LP is sufficient; no quantum-inspired/hybrid/QPU method
# was run. No revenue or measured asset performance is claimed. Next measure DC
# auxiliaries, approve joint scenarios and commitment timing, verify import rights,
# and perform independent scientific review and prospective field validation.
plt.show()
