Recharge with continuous standing losses
========================================

:doc:`/gallery/plot_standing_loss_recharge` addresses the documented coupling gap
between recharge planning and standby physics. The 4 December 2026
`Ofgem announcement <https://www.ofgem.gov.uk/press-release/ofgem-gives-green-light-first-wave-long-duration-electricity-storage-projects>`_
is context, not plant calibration. This is a 10 December backlog extension.

``plan_recharge`` accepts optional ``loss_rate_per_hour`` and ``reserved_dc_mwh``.
Defaults preserve the zero-loss model, including its legacy audit structure.
Rates are continuous 1/hour, not a fractional per-step loss. Usable DC capacity,
initial and terminal states exclude inaccessible physical reserve R. Reserved
energy also loses energy, which must be replenished to preserve that reserve.

For constant charge q, mandatory discharge d, DC auxiliaries u and loss rate k:

.. math::

   \dot{s}=\eta_c q-d/\eta_d-u-k(s+R),\qquad
   s_{t+1}=e^{-k_t h_t}s_t+\phi_t(\eta_c q_t-d_t/\eta_d-u_t-k_tR),

   \phi_t=-\mathrm{expm1}(-k_th_t)/k_t,\quad \phi_t=h_t\text{ when }k_t=0.

This reuses the standby model's exact coefficients, including losses on energy
arriving during a charging interval. A post-hoc loss multiplier is insufficient.
Constant forcing makes each continuous interval monotone; all endpoint bounds
therefore imply within-interval feasibility. This conclusion requires constant
coefficients; no variable temperature or hydraulic head is represented.

The sparse classical LP minimizes ``sum(price_EUR_MWh * q_AC_MW * elapsed_hours)``.
Initial inventory, usable capacity, import/discharge limits, terminal lower/upper
bounds and explicit signed-price opt-in retain their existing conventions. There
is no revenue or salvage credit. Rate/interval products above 50 are rejected;
the other existing bounds and double-precision/LP tolerances still apply. Sparse
assembly/storage is O(n); no linear-time solver guarantee is claimed.

Nonzero loss or auxiliary inputs trigger unclipped standby replay. Accounting,
state bounds and terminal obligations are checked before returning an optimum.
``standing_loss_dc_mwh`` is computed by analytic integration of the loss rate
along each interval, with a small-argument series to avoid cancellation. This
preserves losses below inventory subtraction precision; it does not improve the
precision of inventory constraints or the LP. Replay shares the physical model; it is not an independent physics
oracle. Tests instead use matrix exponentials, vertex enumeration and ODE
integration; the illustrative two-window optimum also has an analytic reference.

The synthetic 50-hour case requires 1 AC MWh of service and exact empty terminal
inventory. Ignoring losses plans EUR43.2099 but creates a 0.428270 DC MWh energy
floor violation under full physics. Feasible early-only recharge costs EUR70.5322;
optimized late recharge costs EUR62.3488, buying 1.246976 AC MWh. The EUR8.1834
(11.60%) expense difference is conditional on the assumptions, not realized savings.
The 1%/hour rate is deliberately a stress assumption, not typical battery data.

The existing QML Engineer at ``93aca7194007fde19afef86ab2a8c6f9b76568c4`` executes
four bounded registered callbacks and a finish action. No energy-agents changes,
live LLM, annealer, hybrid circuit or quantum hardware are needed for this convex
continuous problem. Human review and operational authority remain separate.

Reproduce with ``python -m enerqit.loss_recharge_study`` and the gallery command
above after installing ``.[dev,docs]`` and ``requirements/agent-study.txt``.
``benchmarks/results/loss-recharge-20261210.json`` records fixture hash, versions,
actual trace, sensitivities and construction/solve/audit timing through 8760 slots.
Authored fixture: MIT; no news/paper text or operational records redistributed.

The `PyPSA storage balance documentation <https://docs.pypsa.org/latest/user-guide/optimization/storage/>`_
provides a related standing-loss/storage accounting reference. Its discrete
standing-loss convention is not copied into our continuous forcing formula.
`SciPy linprog <https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html>`_
documents the classical solver. No novelty or quantum advantage is claimed.

AI-authored. Next validate measured losses/auxiliaries and permitted import
windows. Prices/services here are known in advance. Forecast uncertainty,
thermal/ramp limits, degradation, stochastic recourse, hydro head, fees and market
accreditation remain unprocessed. The separate common-path/shared-import APIs
retain their own narrower physics; this extension does not alter those contracts.
