"""
Reserve readiness after standby consumption
======================================================================

1. Context and operator decision
----------------------------------------------------------------------
The `NESO report published 28 November 2026
<https://www.neso.energy/document/390851/download>`_ supplies updated grid,
wind and solar context. It is NOT plant calibration or evidence of blackouts.
This advances an existing storage-envelope limitation: a reserve operator needs
an initial-energy commitment that survives waiting losses before activation.
Open PR20 plans recharge; this example independently screens standby readiness.

2. Offline inputs and preparation
----------------------------------------------------------------------
Every number is an authored synthetic MIT assumption. Ten hours idle precede
one hour of uncertain 0..1 MW AC discharge, starting 29 November 00:00 UTC.
Usable capacity is 2 DC MWh above 0.5 DC MWh inaccessible physical reserve.
DC auxiliaries draw 0.02 MW continuously; standing loss rate is 0.001/hour on
TOTAL physical energy. Both efficiencies are 0.9. No observations are downloaded.
Do not interpret the chosen rate as measured battery behavior. The JSON fixture
has units, provenance, UTC start and the reviewed EDI/agent commits.
EDI generation connectors cannot establish DC auxiliaries or reserve ownership.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.standby_study
    python docs/examples/plot_standby_reserve.py
"""
import matplotlib.pyplot as plt

from enerqit.standby_study import run_standby_study

# %%
# 3. Actual role and numerical methods
# ----------------------------------------------------------------------
# This invokes the existing career_quantum_ml_engineer and four registered
# callbacks. The tool trace, input SHA256 and installed agent VCS commit are real.
# Numerical code lives in enerqit.standby: exact affine energy transitions,
# backward robust interval intersections, and a same-physics classical LP.
r = run_standby_study()
print(r['trace'])
print(r['fixture_sha256'], r['agent_install'])
b = r['reports']['benchmark_methods']
print(b)

# %%
# 4. Benchmark and business decision
# ----------------------------------------------------------------------
# No-standby minimum: 1.111111 usable DC MWh. Loss-aware minimum: 1.349584.
# The LP returns the same minimum (gap below numerical precision).
# Applying the old minimum to the new physical model violates usable inventory
# by 0.235864 DC MWh. This is a requested-energy deficit, NOT delivered or unmet
# AC energy. A real controller would clip service before reaching that state.
# Extra preparation is 0.238473 DC MWh = 0.264970 AC MWh at 0.9 efficiency.
# At an assumed EUR100/MWh, this costs EUR26.497 under a separate loss-free
# preparation interval with sufficient permission and time. It is not savings.
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(['No standby', 'Loss-aware', 'Classical LP'],
            [b[k]['initial_lower_dc_mwh'] for k in ('nominal', 'with_standby', 'classical_lp')])
axes[0].set_ylabel('Minimum initial usable DC MWh')
for key, label in [('nominal_request_audit', 'Old initial inventory'),
                   ('prepared_request_audit', 'Prepared inventory')]:
    axes[1].scatter([0, 10, 11], b[key]['requested_usable_dc_mwh'], label=label)
axes[1].axhline(0, color='black', linewidth=1)
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Requested usable DC MWh at boundaries')
axes[1].legend(fontsize=8)
fig.suptitle('Synthetic reserve readiness; boundary states, not delivered energy')
fig.tight_layout()

# %%
# 5. Sensitivity and independent checks
# ----------------------------------------------------------------------
# Parameter grid includes zero-auxiliary and zero-rate ablations, waiting times
# 1..48 hours, terminal inventory targets and O(n) scaling to 8760 intervals.
# These are stress scenarios, not statistical confidence limits. Single runtime
# measurements are not evidence of general speedup. Tests compare eight seeded
# cases with all extreme paths, matrix exponentials and independent scalar LPs;
# a separate ODE integration, zero-loss regression and subdivision check physics.
print(r['reports']['assess_sensitivity'])

# %%
# 6. Handoff and limits
# ----------------------------------------------------------------------
# Classical exact propagation and LP suffice. No quantum-inspired, hybrid,
# circuit-simulation or physical quantum run is claimed. Measure auxiliaries,
# total energy, minimum SOC and time/temperature-dependent loss before asset use.
# Constant parameters, Cartesian activation bounds and no ramp/thermal/current
# constraints limit this screening. Human scientific review remains outstanding.
plt.show()
