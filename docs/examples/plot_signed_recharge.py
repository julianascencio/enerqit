"""
Signed recharge prices and terminal inventory
======================================================================

1. Context and decision
----------------------------------------------------------------------
`InCommodities' 3 December 2026 announcement
<https://incommodities.com/news/maxsolar-signs-long-term-hybrid-ppa-incommodities-grossenwiehe-energy-infrastructure>`_
describes a hybrid PPA starting in 2028, including positive-price PV deliveries
and storage flexibility. It does NOT disclose battery import settlement. This
study is not that contract's valuation. An engineer must explicitly distinguish
signed purchase prices and horizon inventory obligations when screening recharge.

2. Offline assumptions
----------------------------------------------------------------------
Authored MIT synthetic three-hour case, starting 5 December 2026 00:00 UTC:
2 DC MWh capacity, zero initial inventory, unit efficiencies, 1 AC MW mandatory
final-hour service, 2 MW charging permissions in the first two hours. Assumed
prices [-20,10,10] EUR/AC MWh. No actual prices, tariffs, PV-origin tracing, tax,
GoO accounting, or PPA revenue. No provider data redistributed.

Run::

    pip install -e '.[dev,docs]' -r requirements/agent-study.txt
    python -m enerqit.signed_recharge_study
    python docs/examples/plot_signed_recharge.py
"""

import matplotlib.pyplot as plt

from enerqit.signed_recharge_study import run_signed_recharge_study

# %%
# 3. Actual agent and reusable API
# ----------------------------------------------------------------------
# The generic QML Engineer executes four registered callbacks with a scripted
# planner. plan_recharge now offers explicit allow_negative_prices and an optional
# terminal_max_dc_mwh. Defaults retain the previous nonnegative-price contract.
r = run_signed_recharge_study()
b = r["reports"]["benchmark_methods"]
print(r["trace"], r["fixture_sha256"], r["agent_install"])
print({k: v["cost_eur"] for k, v in b.items()})

# %%
# 4. Benchmark: different terminal obligations
# ----------------------------------------------------------------------
# Surplus permitted: buy 2 MWh for -EUR40, finish with 1 MWh. Exact zero terminal:
# buy 1 MWh for -EUR20. Negative cost denotes an assumed purchase credit, not
# realized trading revenue. The extra EUR20 depends on accepting surplus.
# Clipping negative prices to zero gives cost0 under an altered objective and
# must not be reported as a like-for-like economic comparison.
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(
    ["Surplus allowed", "Exact terminal", "Clipped prices"], [v["cost_eur"] for v in b.values()]
)
axes[0].set_ylabel("Synthetic signed purchase EUR")
for k in ("surplus_allowed", "exact_terminal"):
    axes[1].plot(range(4), b[k]["energy_dc_mwh"], marker="o", label=k)
axes[1].set(xlabel="Elapsed UTC hours", ylabel="Usable DC MWh")
axes[1].legend()
fig.tight_layout()

# %%
# 5. Validation, sensitivity and next action
# ----------------------------------------------------------------------
# Eight seeded exact integer-enumeration references each test three terminal caps.
# Nonunit efficiency and fractional hours, opt-in and legacy regression are tested.
# Sweep prices -20/-5/0/5 and scale3/24/168/8760 intervals. Classical LP remains
# bounded by finite power/energy limits; no simultaneous charging/discharging,
# quantum-inspired, circuit or hardware execution is used. Known prices are perfect
# foresight, not a forecast. Obtain actual settlement and terminal terms before use.
print(r["reports"]["assess_sensitivity"])
plt.show()
