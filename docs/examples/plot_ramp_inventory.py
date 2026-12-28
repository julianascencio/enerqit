"""
Continuous battery inventory between power samples
============================================================================

1. Context and operator decision
----------------------------------------------------------------------------
`Fraunhofer FIT's OpenAIFlex announcement, 16 December 2026
<https://www.fit.fraunhofer.de/en/press/26-12-16_New-European-initiative-to-develop-open-source-AI-for-integrating-flexibility-into-power-grids-from-Europe-to-South-America.html>`_
concerns open-source AI support for distribution-grid flexibility. The project
began in September 2026. This is context, not a dataset, calibration, partnership
or implemented OpenAIFlex integration. The continuous-response backlog was
retained on 16 December, one day before this study.

A storage engineer must decide whether a proposed trajectory respects energy
limits throughout an interval before committing flexibility. Boundary checks
can miss an interior energy minimum or maximum. This audit resolves that gap
under a declared interpolation and loss model; field validation remains needed.

2. Offline inputs and preprocessing
----------------------------------------------------------------------------
All inputs are MIT-authored synthetic assumptions. UTC interval 17 December
2026 00:00 to 01:00, usable capacity 1 DC MWh, initial energy 0.1 DC MWh,
instantaneous NET DC power endpoints [-1,+1] MW. Positive power injects energy.
Power varies linearly; no standing losses or reserve in the main case.

These are boundary samples, NOT hourly means. The caller must convert measured
AC flows and account for auxiliaries before forming net DC forcing. Raw AC ramps
with different charge/discharge efficiencies generally need splitting at sign
changes. No automatic interpolation, converter calibration or controller fit is
inferred from a news article. No observation or third-party dataset is copied.

Install and run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.ramp_inventory_study
    MPLBACKEND=Agg python docs/examples/plot_ramp_inventory.py

Installation needs network access; ordinary study/gallery execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.ramp_inventory import audit_ramp_inventory
from enerqit.ramp_inventory_study import run_ramp_inventory_study

# %%
# 3. Reusable API and actual agent trace
# --------------------------------------------------------------------------
# audit_ramp_inventory propagates dE/dt=u(t)-k*(E+R), where E is usable DC MWh,
# R is inaccessible reserve DC MWh, k is interval-constant loss per hour and u
# is linear net DC MW. It evaluates endpoints and any interior derivative root.
# Since v'=b-k*v, the derivative v is monotone or constant; at most one root
# exists per interval. Stable exponential/series terms handle k approaching zero.
# This extends the earlier power-shortage ramp audit to battery inventory;
# charging-step optimization still assumes piecewise-constant setpoints.
# The generic QML role calls four registered tools plus finish, using scripted
# planning. This is actual tool execution, without an LLM or equipment command.
r = run_ramp_inventory_study()
b = r['reports']['benchmark_methods']
print('Agent commit:', r['agent_commit'], 'fixture SHA256:', r['fixture_sha256'])
print('Trace:', r['trace'])
assert r['success'] and not r['execution_authorized']
assert b['floor']['endpoint_feasible'] and not b['floor']['feasible']

# %%
# 4. Independent hand reference and baseline comparison
# --------------------------------------------------------------------------
# With k=0, E(t)=0.1-t+t^2. Endpoints equal 0.1; the minimum at t=0.5 is -0.15.
# The mirrored case E(t)=0.9+t-t^2 reaches 1.15, violating capacity by 0.15.
# Negative inventory here is an unphysical extrapolation reported to reject the
# requested trajectory, never a claim that the battery can deliver it.
# Endpoint-only auditing passes both cases; the continuous audit rejects both.
# Classical integration suffices. No quantum-inspired/hybrid or QPU benchmark is
# applicable, and no quantum advantage or realized economic benefit is claimed.
assert abs(b['minimum_error_dc_mwh']) < 1e-12
print('Benchmarks:', b)
t = np.linspace(0, 1, 201)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(t, .1-t+t*t, label='Floor case')
ax.plot(t, .9+t-t*t, label='Capacity case')
ax.axhspan(0, 1, alpha=.12, color='green', label='Allowed inventory')
ax.scatter([0, 1, 0, 1], [.1, .1, .9, .9], label='Boundary samples')
ax.set(xlabel='Hours after 2026-12-17 00:00 UTC', ylabel='Usable DC MWh')
ax.legend()
fig.tight_layout()

# %%
# 5. Sensitivity, scaling and practical next step
# --------------------------------------------------------------------------
# Amplitude a gives minimum 0.1-a*h/4 with zero losses. At h=1, a=0.4 MW
# just touches zero; at a=1, h=0.4 hours just touches zero. Losses and reserve
# need their own scenarios; these are deterministic assumptions, not confidence
# intervals. Tests compare against independent DOP853 ODE integration and event
# detection across four seeds and six rate scales, unequal durations and reserve.
# Scaling covers 1/64/4096 intervals; constant forcing omits root-solving work,
# so it cannot establish worst-case timing or a speed advantage.
s = r['reports']['assess_sensitivity']
print('Sensitivity and scaling:', s)
amplitude = np.linspace(0, 2, 51)
minimum = [audit_ramp_inventory([-a, a], [1], initial_dc_mwh=.1,
            capacity_dc_mwh=1)['minimum_dc_mwh'][0] for a in amplitude]
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(amplitude, minimum)
ax.axhline(0, color='black', linestyle='--')
ax.set(xlabel='Symmetric endpoint amplitude DC MW', ylabel='Minimum usable DC MWh')
fig.tight_layout()
# Business consequence: reassess the flexibility commitment when energy bounds
# fail; this model has no tariffs and cannot estimate contractual penalties or
# revenue. Obtain high-rate net DC measurements, retention and usable-capacity
# calibration before considering deployment. Thermal/current constraints,
# controller latency, nonlinear interpolation and network feasibility remain
# outside this model. Once extrapolated inventory is negative, standing loss
# can reverse sign mathematically; never read those values as physical recovery
# or infer that larger loss rates mitigate a breach. Never replace interval
# means with boundary data.
plt.show()
