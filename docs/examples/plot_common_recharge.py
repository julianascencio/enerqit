"""
Recharge before the service path is known
======================================================================

1. Context and decision
----------------------------------------------------------------------
The `NESO report published 2 December 2026
<https://www.neso.energy/document/391026/download>`_ provides dated grid and
wind/solar forecast context. It does NOT calibrate a battery service contract.
We advance the 30 November complete-path/recharge backlog (three days old).
A reserve engineer must choose a fixed charging commitment before knowing which
mandatory discharge path occurs. Independent path optimization assumes future
knowledge. Here all paths share exactly the same charging vector.

2. Offline inputs
----------------------------------------------------------------------
Four consecutive one-hour UTC intervals start 3 December 2026 00:00Z.
All numbers are authored MIT synthetic assumptions: two service paths,
[0,1,0,0] and [0,0,0,2] AC MW; charging permitted only in intervals 1 and 3;
2 DC MWh usable capacity, zero initial/terminal minimum, unit efficiencies.
Purchase prices are [10,10,1,1] EUR/AC MWh. No empirical probabilities or prices
are claimed. News is context, not calibration. No source dataset is redistributed.

Run from the repository::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.common_recharge_study
    python docs/examples/plot_common_recharge.py
"""
import matplotlib.pyplot as plt

from enerqit.common_recharge_study import run_common_recharge_study

# %%
# 3. Actual role invocation and reusable solver
# ----------------------------------------------------------------------
# Four registered bounded tools run under the existing generic QML Engineer.
# The default planner is scripted; it is not an autonomous operational agent.
# Numerical LP and independent physical replay live in enerqit.common_recharge.
r = run_common_recharge_study()
b = r['reports']['benchmark_methods']
print(r['trace'], r['fixture_sha256'], r['agent_install'])
print('Common purchase EUR:', b['cost_eur'])
print('Perfect-foresight costs:', [x['cost_eur'] for x in b['individual']])

# %%
# 4. Benchmark and business meaning
# ----------------------------------------------------------------------
# One shared schedule [1,0,1,0] costs EUR11. Separate clairvoyant schedules cost
# EUR10 and EUR2. Their unweighted average is NOT an expected cost. EUR11 is the
# same purchase commitment in either path, with terminal inventories 1 and 0.
# The EUR1/EUR9 differences are costs of the open-loop guarantee relative to
# each optimistic baseline, not realized losses or savings. Surplus is not sold.
fig, axes = plt.subplots(1,2,figsize=(10,4))
axes[0].bar(['Path A oracle','Path B oracle','Common'],
            [x['cost_eur'] for x in b['individual']]+[b['cost_eur']])
axes[0].set_ylabel('Synthetic purchase EUR')
for j,audit in enumerate(b['audits']):
    axes[1].plot(range(5),audit['energy_dc_mwh'],marker='o',label=f'Path {j+1}')
axes[1].set(xlabel='Elapsed UTC hours',ylabel='Usable DC MWh')
axes[1].legend()
fig.tight_layout()

# %%
# 5. Sensitivity, scaling and validation
# ----------------------------------------------------------------------
# Capacity 1 MWh cannot support this common guarantee; 2 and 3 MWh can.
# The study records scaling at 4/24/168 intervals. Six seeded integer-inventory
# instances use independent enumeration as an exact reference. Tests also cover
# individually feasible paths with no common schedule, efficiency, duplicates,
# malformed inputs and actual agent invocation. These are deterministic scenarios,
# not statistical uncertainty intervals or an unseen-path guarantee.
print('Capacity status:',{k:v['status'] for k,v in r['reports']['assess_sensitivity']['capacities'].items()})

# %%
# 6. Limits and next practical action
# ----------------------------------------------------------------------
# Obtain operator-approved service paths, import permissions and the actual
# commitment/revelation timing. Adaptive policies may reduce costs but require
# explicit information sets. Auxiliaries, self-discharge, ramps, degradation and
# uncertainty calibration are excluded. Pending auxiliary PR23 is not imported.
# Classical LP is sufficient; no quantum, quantum-inspired or hybrid execution.
plt.show()
