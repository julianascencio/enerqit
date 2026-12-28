"""
Directional efficiency during an AC power reversal
====================================================================

1. Problem and evidence
--------------------------------------------------------------------
This advances the AC conversion gap retained on 17 December 2026, one day old.
The `IEA Renewables 2026 report <https://www.iea.org/reports/renewables-2026>`_
is dated 6 November, despite appearing recently in search. It provides renewable
integration context, not converter calibration. The
`ENTSO-E winter outlook <https://www.entsoe.eu/outlooks/seasonal/>`_ supplies
adequacy context; no plant measurements or publication day are inferred here.
A storage engineer must convert a proposed AC response into usable DC inventory
before accepting a flexibility commitment.

2. Offline inputs and reproduction
--------------------------------------------------------------------
All inputs are MIT-authored synthetic assumptions: one elapsed UTC hour starting
18 December 2026 00:00Z, instantaneous AC endpoints [-1,+1] MW (positive charging),
initial usable energy 0.4 DC MWh, capacity 1 MWh, both efficiencies 0.8. No reserve,
loss or auxiliaries in the main case. These are boundary powers, not hourly means.

Install and execute::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.ac_ramp_study
    MPLBACKEND=Agg python docs/examples/plot_ac_ramp.py

Dependency installation needs network; ordinary execution is offline.
"""
import matplotlib.pyplot as plt
import numpy as np

from enerqit.ac_ramp_study import run_ac_ramp_study

# %%
# 3. Reusable method and actual registered agent invocation
# --------------------------------------------------------------------
# audit_ac_ramp splits each sign-changing AC interval at zero. DC forcing is
# eta_c*max(p,0)+min(p,0)/eta_d-aux. Applying efficiencies only at endpoints and
# interpolating DC across the whole interval incorrectly smooths this kink.
# The refined trajectory reuses audit_ramp_inventory for continuous extrema,
# losses and reserve. Constant auxiliaries/efficiencies and interval-constant
# losses are assumptions. At most 2048 original intervals; resulting segments
# below 1e-6 hours are explicitly rejected, not dropped. Outputs map refined
# boundaries back to original samples and give elapsed hours.
# The existing generic QML Engineer executes four registered tools plus finish
# with scripted planning. Neither an LLM nor a physical controller runs.
r=run_ac_ramp_study()
b=r['reports']['benchmark_methods']
print('Agent commit:',r['agent_commit'],'fixture SHA256:',r['fixture_sha256'])
print('Trace:',r['trace'])
print('Benchmarks:',b)
assert r['success'] and not r['execution_authorized']

# %%
# 4. Independent analytic benchmark
# --------------------------------------------------------------------
# The negative half-ramp removes 0.25/0.8=0.3125 DC MWh; the positive half
# restores 0.25*0.8=0.2. Minimum inventory is 0.0875, terminal is 0.2875 MWh.
# Naive DC endpoint interpolation yields terminal 0.175 MWh, understating it
# by 0.1125 MWh. This comparison concerns accounting accuracy, not superiority
# over an optimization solver or realized savings. Both cases are feasible.
# Eight seeded independent AC ODE integrations cover unequal durations, reserve,
# auxiliary demand and losses; no analytic conversion formula is reused there.
assert np.isclose(b['terminal_bias_dc_mwh'],.1125)
exact=b['sign_split']
fig,ax=plt.subplots(figsize=(7,4))
ax.plot(exact['boundary_elapsed_hours'],exact['net_dc_mw'],'o-',label='Sign-split DC')
ax.plot([0,1],[exact['net_dc_mw'][0],exact['net_dc_mw'][-1]],'--',label='Naive DC interpolation')
ax.set(xlabel='Hours after 2026-12-18 00:00 UTC',ylabel='Net DC MW')
ax.legend()
fig.tight_layout()

# %%
# 5. Sensitivity, limits and next action
# --------------------------------------------------------------------
# Unit efficiency removes the kink/bias; lower efficiencies change both energy
# withdrawal and restoration. These are deterministic scenarios, not calibrated
# probabilities or uncertainty intervals. Runtime is recorded per audit; O(n)
# preprocessing creates at most twice as many segments. No speedup claim.
# Classical integration is appropriate. No quantum-inspired, hybrid, circuit or
# physical quantum method executed. The business decision is whether conversion
# assumptions leave sufficient energy for service; tariffs/penalties are absent.
s=r['reports']['assess_sensitivity']
print('Efficiency sensitivity:',s)
fig,ax=plt.subplots(figsize=(6,4))
ax.plot([float(k) for k in s],[v['audit']['boundary_dc_mwh'][-1] for v in s.values()],'o-')
ax.set(xlabel='Charge and discharge efficiency',ylabel='Terminal DC MWh')
fig.tight_layout()
# Next validate directional efficiency and auxiliary demand against synchronized
# AC/DC measurements. No thermal/current limit, nonlinear controller response,
# efficiency variation, clipping or dispatch is represented. Infeasible negative
# inventory remains a diagnostic extrapolation, never delivered energy.
plt.show()
