Firm service power
=============================

See :doc:`gallery/plot_firm_duration` for the offline agent study.

See :func:`enerqit.firm_duration.firm_service_power` for the API contract.

For no-recharge service, inventory is affine in the constant service power.
Zero-service inventory defines the intercept; a direct unit-power recurrence
defines the slope without subtracting nearly equal inventories. Intersect nonnegative inventory and terminal-floor inequalities with
the rated power bound. This gives a classical O(n) optimum, independently checked
in tests against numerical ODE integration and root finding. A zero-service
failure is infeasible rather than a feasible zero-power offer.

This screens declared operating assumptions; it is not capacity accreditation,
a hydro hydraulic model or a commercial bid recommendation. All example values
are synthetic. Measure real conditions and settlement terms before asset use.

Finite-scenario uncertainty
-----------------------------

:func:`enerqit.firm_duration.firm_service_scenarios` intersects the feasible
power intervals of 1–128 declared scenarios with identical service timing.
The binding scenario and physical audits at the common commitment are returned.
Any infeasible zero-service case makes the common obligation infeasible.
This is an exact classical finite-scenario solution, not a guarantee for unseen
conditions or a statistical confidence bound.

Numerical limits
-------------------

The unit-power response uses existing standby coefficients. It avoids erasing
small withdrawals by subtracting large states. Inputs and inventory margins
remain double precision: it cannot recover distinctions absent from supplied
float values. Exact terminal and adjacent-float regressions are tested.
