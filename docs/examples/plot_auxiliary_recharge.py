"""
Recharge that funds auxiliary consumption
======================================================================

1. Context and decision
----------------------------------------------------------------------
The `29 November NESO report <https://www.neso.energy/document/390856/download>`_
is dated context, not a new 2 December event or calibration. This advances the
coupled standby/recharge backlog recorded 29 November (three days old).
A reserve engineer needs a feasible minimum-cost recharge plan that also supplies
DC auxiliaries while waiting, charging and delivering service.

2. Offline inputs
----------------------------------------------------------------------
All inputs are authored synthetic MIT assumptions: three one-hour intervals from
2 December 00:00 UTC, 1 MW mandatory discharge in the final hour, 1 MW import
permission in the first two hours, prices EUR10/100/100 per AC MWh, 1.2 usable
DC MWh capacity, 0.1 initial DC MWh and 0.9 efficiencies. Auxiliaries draw 0.05
DC MW continuously. This excludes proportional self-discharge and AC auxiliary
loads already included in a meter reading; avoid double counting.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.aux_recharge_study
    python docs/examples/plot_auxiliary_recharge.py
"""

import matplotlib.pyplot as plt

from enerqit.aux_recharge_study import run_aux_recharge_study

# %%
# 3. Actual agent and reusable API
# ----------------------------------------------------------------------
# The generic QML Engineer invokes four registered tools. plan_recharge now
# accepts optional auxiliary_dc_mw; None retains the original no-auxiliary model.
# The existing standby audit independently checks the optimized trajectory.
r = run_aux_recharge_study()
print(r["trace"], r["fixture_sha256"], r["agent_install"])
b = r["reports"]["benchmark_methods"]
print(b)

# %%
# 4. Benchmark and decision
# ----------------------------------------------------------------------
# Nominal EUR22.345679 recharge becomes infeasible when auxiliaries are included:
# requested inventory ends 0.15 DC MWh below its usable floor. The auxiliary-aware
# optimum costs EUR39.012346; late-only charging costs EUR129.012346. Both latter
# policies serve the same demand and auxiliaries. EUR90 difference is conditional
# purchase expense, not realized savings. Requested negative inventory is a
# failure diagnostic, not physically delivered energy.
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(
    ["Nominal", "Aware", "Late only"],
    [b[k]["cost_eur"] for k in ("nominal", "auxiliary_aware", "late_only")],
)
axes[0].set_ylabel("Synthetic recharge purchase EUR")
axes[1].plot(range(4), b["auxiliary_aware"]["energy_dc_mwh"], marker="o", label="Aware")
axes[1].plot(
    range(4),
    b["nominal_under_auxiliary"]["requested_usable_dc_mwh"],
    marker="o",
    label="Nominal under auxiliaries",
)
axes[1].axhline(0, color="black")
axes[1].legend()
axes[1].set(xlabel="Elapsed UTC hours", ylabel="Requested usable DC MWh")
fig.tight_layout()

# %%
# 5. Sensitivity, validation and next action
# ----------------------------------------------------------------------
# Auxiliary and capacity sweeps expose infeasibility; sparse LP scaling reaches
# 8760 intervals. Six independent integer enumerations verify optimal costs;
# hand conversion-loss and legacy regression tests verify accounting.
# Classical LP is sufficient; no quantum, hybrid or hardware run is claimed.
# Measure DC consumption and verify recharge rights before operator review.
# Fixed parameters/perfect foresight and no thermal/ramp/proportional-loss model
# limit use. Human scientific review and field validation remain outstanding.
print(r["reports"]["assess_sensitivity"])
plt.show()
