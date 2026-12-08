Signed prices and terminal inventory
======================================================================

:doc:`/gallery/plot_signed_recharge` extends the existing recharge LP with explicit
negative-price opt-in and an optional terminal upper bound. The objective remains
sum(hours * AC charging MW * EUR/AC MWh); negative values are assumed purchase
credits, not export revenue. Bounds on power and inventory keep the LP bounded.
The terminal interval is [terminal_dc_mwh, terminal_max_dc_mwh], with maximum
capacity by default; equal bounds enforce an exact inventory obligation.

No energy disposal or simultaneous charging/discharging is available. Additional
negative-price charging must remain in inventory or serve fixed obligations.
No terminal sale or salvage value is credited. Distinct terminal constraints
represent distinct economic obligations and must not be compared as savings.

Defaults preserve nonnegative prices. Signed prices are limited in absolute
value to 1e7 EUR/MWh; bool opt-in and finite terminal bounds are validated.
Independent physical replay verifies both terminal bounds. News supplies context,
not settlement calibration. No tariffs, PPA terms, asset degradation or dispatch.
