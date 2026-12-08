"""
Firm storage power after waiting
======================================================================

Context and operator decision
----------------------------------------------------------------------
The `UK government's 4 December 2026 announcement
<https://www.gov.uk/government/news/britain-backs-super-batteries-and-first-pumped-hydro-in-40-years>`_
approves long-duration storage projects to proceed toward investment and
construction. Approval is not operation. This example asks how much constant
power a storage operator can promise after waiting, without recharging.
It does not certify any announced project's duration or revenue.

Offline inputs and reproduction
----------------------------------------------------------------------
Authored MIT synthetic assumptions: 8 usable DC MWh initially full, 1 AC MW
power limit, 90% discharge efficiency, 24 hours waiting then 8 hours service,
0.02 DC MW auxiliary draw and 0.001/hour exponential loss. UTC starts
6 December 2026 00:00. No observed prices or project calibration.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.firm_duration_study
    python docs/examples/plot_firm_duration.py
"""

import matplotlib.pyplot as plt

from enerqit.firm_duration_study import run_firm_duration_study

# %%
# Actual agent invocation and benchmark
# ----------------------------------------------------------------------
# The existing generic QML Engineer executes four registered callbacks using its
# scripted planner. The reusable method intersects affine inventory constraints
# using existing continuous standby physics; no quantum approach is needed.
r = run_firm_duration_study()
b = r["reports"]["benchmark_methods"]
print(r["trace"], r["fixture_sha256"], r["agent_install"])
print(b)
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(
    ["DC MWh / hours", "Efficiency only", "Loss + auxiliaries", "Two-scenario robust"],
    [
        b["nameplate_ratio_mw"],
        b["lossless"]["firm_ac_mw"],
        b["physical"]["firm_ac_mw"],
        b["robust"]["firm_ac_mw"],
    ],
)
ax.set_ylabel("Illustrative constant AC MW")
fig.tight_layout()

# %%
# Validation, uncertainty and business implication
# ----------------------------------------------------------------------
# Eight seeded independent numerical ODE integrations and root searches validate
# the optimum. Zero-loss, terminal-reserve and infeasible standby cases are tested.
# The nominal DC-energy ratio overstates AC delivery; it is not an alternative
# solver for the same physics. Reduced bid power avoids an unsupported promise,
# but financial benefit cannot be valued without actual settlement/penalty terms.
# Waiting sensitivity is a scenario range, not a confidence interval. Confirm
# usable inventory, auxiliary load, loss, temperature, ramp and market obligations
# before an independently reviewed pilot. No field operation is authorized.
print(r["reports"]["assess_sensitivity"])
plt.show()

# The robust result is one common commitment before the scenario is known.
# It covers only the two declared stress cases, not a probability distribution.
# Scenario 2 uses 7 MWh initial inventory, 85% efficiency, 0.03 MW auxiliary
# draw and 0.002/hour loss. Measure credible bounds before commercial use.

# Numerical validation: with equal initial/terminal inventory and no recharge,
# the exact feasible power is zero, even when a tiny withdrawal would round
# away in a large inventory. The agent runs this synthetic boundary case too.
assert b["exact_terminal_regression"]["firm_ac_mw"] == 0
