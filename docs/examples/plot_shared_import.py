"""
Recharge batteries behind one shared import limit
======================================================================

1. Context and operator decision
----------------------------------------------------------------------
`Ember's 3 December 2026 report
<https://ember-energy.org/latest-insights/battery-storage-is-plugging-in-at-a-third-of-britains-retired-coal-power-sites/>`_
examines batteries connecting at former coal-station substations, with project
status as of November. Existing infrastructure is not evidence of import rights.
Here an operator coordinates two battery recharge schedules under an explicit
shared gross import cap. Independent schedules can overload that connection.

2. Offline inputs and physical boundary
----------------------------------------------------------------------
The authored MIT synthetic fixture starts 4 December 2026 00:00 UTC, with three
one-hour intervals. Each battery has 1 DC MWh usable capacity, zero initial
inventory, unit efficiency, and must deliver 1 AC MW in the final hour.
Each can charge at 1 MW in the first two hours; site import is limited to 1 MW.
Prices are [1,10,10] EUR/AC MWh. These are assumptions, not observations or UK
market quotations. Charging is gross: one battery's export does not offset
another's import. Auxiliary losses, internal energy sharing and network flows
are excluded. EDI generation connectors cannot establish contracted import rights.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.shared_import_study
    python docs/examples/plot_shared_import.py
"""

import matplotlib.pyplot as plt
import numpy as np

from enerqit.shared_import_study import run_shared_import_study

# %%
# 3. Actual role execution
# ----------------------------------------------------------------------
# The existing QML Engineer invokes four registered bounded callbacks, using its
# default scripted planner. Numerical methods remain in enerqit.shared_import.
r = run_shared_import_study()
b = r["reports"]["benchmark_methods"]
print(r["trace"], r["fixture_sha256"], r["agent_install"])
print("Coordinated cost EUR", b["cost_eur"])

# %%
# 4. Benchmark and constraint audit
# ----------------------------------------------------------------------
# Independent optima cost EUR2 together but request 2 MW in the cheap hour,
# exceeding the shared cap by 1 MW. Coordinated charging costs EUR11 and delivers
# both obligations. The EUR9 difference is the cost of honoring the shared
# constraint, not savings. Removing the cap changes the feasible set.
independent = np.sum([x["charge_mw"] for x in b["individual"]], axis=0)
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].step(range(3), independent, where="mid", label="Independent")
axes[0].step(range(3), b["site_charge_mw"], where="mid", label="Coordinated")
axes[0].plot(range(3), [1, 1, 0], "k--", label="Import cap")
axes[0].set(xlabel="UTC interval index", ylabel="Gross AC charging MW")
axes[0].legend()
for j, a in enumerate(b["audits"]):
    axes[1].plot(range(4), a["energy_dc_mwh"], marker="o", label=f"Battery {j + 1}")
axes[1].set(xlabel="Elapsed UTC hours", ylabel="Usable DC MWh")
axes[1].legend()
fig.tight_layout()

# %%
# 5. Sensitivity, scaling and independent validation
# ----------------------------------------------------------------------
# Caps of 0.4/1/2 MW produce infeasible/EUR11/EUR2 outcomes. Scaling covers 2/8/32
# assets. Six seeded integer-inventory cases use exhaustive dispatch enumeration
# as an exact objective reference. Tests cover infeasibility, nonunit efficiency,
# fractional hours, malformed limits and actual role execution. Classical LP is
# sufficient; no quantum, quantum-inspired or hybrid execution is claimed.
print(r["reports"]["assess_sensitivity"])

# %%
# 6. Next action and limits
# ----------------------------------------------------------------------
# Obtain signed connection terms and measured asset constraints before extending
# this screening calculation. Perfect foresight, no forecast uncertainty, thermal
# derating, degradation, ramp limits or dispatch authority. News alone cannot
# calibrate any of these parameters. Pending PR23/24 methods are not imported.
plt.show()
