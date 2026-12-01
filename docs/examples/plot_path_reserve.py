"""
Complete service paths versus hourly worst cases
======================================================================

1. Context and decision
----------------------------------------------------------------------
The `29 November 2026 NESO status report
<https://www.neso.energy/document/390856/download>`_ provides current grid,
wind/solar and market context, not a calibrated reserve request. We advance the
21 November correlated-activation backlog (nine days old). A reserve engineer
must distinguish a guaranteed set of complete service paths from independently
combined hourly bounds. Neither set is inherently the correct operational one.

2. Offline data and semantics
----------------------------------------------------------------------
The authored MIT fixture starts at 30 November 2026 00:00 UTC. Two one-hour
paths request [1,0] or [0,1] AC MW; both share ONE initial usable DC inventory.
Capacity is 1.5 DC MWh and discharge efficiency 0.9. No source data are copied.
The mutually exclusive service assumption is synthetic, not inferred from news.
No standby, ramp, thermal or other commitments are included. EDI generation
connectors cannot establish admissible service paths; none is reused.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.path_reserve_study
    python docs/examples/plot_path_reserve.py
"""
import matplotlib.pyplot as plt

from enerqit.path_reserve_study import run_path_reserve_study

# %%
# 3. Actual role invocation and reusable methods
# ----------------------------------------------------------------------
# The existing QML Engineer runs four registered callbacks with a scripted
# planner. The numerical methods are in enerqit.path_reserve, not this script.
r = run_path_reserve_study()
print(r['trace'], r['fixture_sha256'], r['agent_install'])
b = r['reports']['benchmark_methods']
print(b)

# %%
# 4. Benchmark and original physical feasibility
# ----------------------------------------------------------------------
# Complete paths require 1.111111 DC MWh, matching the explicit state LP.
# Combining hourly maxima admits [1,1] and requires 2.222222 DC MWh, so the
# 1.5 MWh plant fails that stronger guarantee. Both declared path replays succeed.
# Adding the omitted [1,1] path makes the finite-path case infeasible too.
# Starting at 1.111111 MWh, this omitted path misses 1 AC MWh: a concrete warning
# against claiming statistical or out-of-sample reliability from listed paths.
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(['Complete paths', 'Hourly box'], [b[k]['required_capacity_dc_mwh']
                                           for k in ('finite_paths', 'cartesian_box')])
axes[0].axhline(1.5, color='black', linestyle='--', label='Available capacity')
axes[0].set_ylabel('Required usable DC MWh')
axes[0].legend()
for j, audit in enumerate(b['declared_replays']):
    axes[1].plot([0, 1, 2], audit['energy_dc_mwh'], marker='o', label=f'Path {j+1}')
axes[1].set(xlabel='Elapsed UTC hours', ylabel='Usable DC MWh')
axes[1].legend()
fig.suptitle('Synthetic path guarantees; no unseen-path reliability claim')
fig.tight_layout()

# %%
# 5. Sensitivity and economic interpretation
# ----------------------------------------------------------------------
# At an authored EUR100000/DC MWh capacity coefficient, the requirement
# difference corresponds to EUR111111.11. This compares DIFFERENT service
# guarantees, not like-for-like savings. No revenue or purchase recommendation.
# Sensitivities vary efficiency/capacity and add the omitted path; scaling reaches
# 8760 intervals. Eight seeded cases use independent state LPs and physical replay.
print(r['reports']['assess_sensitivity'])

# %%
# 6. Limits and next action
# ----------------------------------------------------------------------
# Obtain operator-approved complete request sets, test missing paths and retain
# a reviewed safety margin. No probabilities or statistical coverage are fitted.
# Exact classical propagation is sufficient: no quantum/hybrid execution claimed.
# Agent protocol completion is not human scientific review or field validation.
plt.show()
