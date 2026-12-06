Firm service power
=============================

See :doc:`gallery/plot_firm_duration` for the offline agent study.

See :func:`enerqit.firm_duration.firm_service_power` for the API contract.

For no-recharge service, inventory is affine in the constant service power.
Two existing standby-model trajectories define its intercept and slope at each
boundary. Intersect nonnegative inventory and terminal-floor inequalities with
the rated power bound. This gives a classical O(n) optimum, independently checked
in tests against numerical ODE integration and root finding. A zero-service
failure is infeasible rather than a feasible zero-power offer.

This screens declared operating assumptions; it is not capacity accreditation,
a hydro hydraulic model or a commercial bid recommendation. All example values
are synthetic. Measure real conditions and settlement terms before asset use.
