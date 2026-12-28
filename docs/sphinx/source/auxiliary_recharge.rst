Auxiliary-aware recharge
======================================================================

:doc:`/gallery/plot_auxiliary_recharge` extends ``plan_recharge`` with optional
aligned ``auxiliary_dc_mw``. None or all zeros preserves the previous model and
audit structure. Nonzero auxiliaries use the existing standby trajectory audit.
No other public arguments change. This joins merged recharge/standby capabilities
for constant DC auxiliary demand; optional proportional self-discharge is now documented in :doc:`loss_recharge`.

The sparse classical LP minimizes sum(price * charge_AC_MW * elapsed_hours),
subject to DC inventory transition:

.. math::

   s_{t+1}=s_t+h_t(\eta_c q_t-d_t/\eta_d-a_t).

Auxiliary a is DC MW supplied from storage in every interval. It does not consume
AC service inverter headroom, but DC current/thermal limits are not modeled.
Usable states exclude minimum SOC. Fixed initial state, terminal lower bound,
capacity and charge/discharge limits remain explicit. Charge permission must be
zero during positive discharge. All inputs are consecutive UTC interval quantities.
Auxiliary input must align, be finite and between zero and 1e6 MW. Constant forcing
makes boundary feasibility sufficient. O(n) sparse constraints, at most 8760 slots.

For nonzero auxiliaries, ``audit`` reports requested usable states and energy-limit
violations, independently computed by the merged standby method. The method raises
if physical/accounting checks fail. Negative requested states in a baseline audit
are diagnostics, not physical delivery. This example keeps proportional standing loss at zero.

The synthetic three-hour case costs EUR39.012346 optimally versus EUR129.012346
with late-only permission. Ignoring auxiliaries gives EUR22.345679 but violates
the energy floor by 0.15 DC MWh when checked under auxiliary consumption. This is
not a valid cheaper policy for the same problem. No realized savings or revenues.
The authored fixture, hash, environment, actual role trace, sensitivities and timing
are recorded in ``benchmarks/results/aux-recharge-20261202.json``.

The `29 November NESO report <https://www.neso.energy/document/390856/download>`_
is context, not calibration or fresh 2 December news. No provider data are copied;
raw source hashes unavailable. All numerical inputs are synthetic MIT assumptions.
The actual QML role at 02130676bf97949840b9bb716457cf6686b097bc executes four bounded
tools. Run ``python -m enerqit.aux_recharge_study`` after installing the pinned
agent requirement. No quantum technique is needed for this LP.

AI-authored. Operator calibration, import rights, future uncertainty, thermal/ramp/current constraints and human scientific review remain open.
Avoid double counting auxiliaries already included in metered demand.
