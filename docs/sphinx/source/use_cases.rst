Use-case register and algorithm selection
=========================================

Quantum-inspired optimization is useful to investigate when choices are
discrete and coupled. It does not create information absent from observations.
Use native continuous/convex methods before quantizing every parameter. The
register distinguishes delivered estimators from research proposals; it is not
a feature-completeness claim for every possible PV inverse problem.

.. list-table:: Delivered capabilities
   :header-rows: 1
   :widths: 23 25 28 24

   * - Use case
     - Classical comparator
     - Quantum-inspired formulation
     - Delivered scope
   * - Tilt/azimuth
     - Bounded physical fit and candidate scan
     - One-hot candidate QUBO via bSB
     - Continuous fit and discrete example
   * - Tracker GCR/angle limit
     - Differential evolution and scan
     - One-hot geometry hypotheses via bSB
     - Fixed axis/backtracking assumed
   * - Uniform string topology
     - Integer enumeration
     - Coupled inventory/template QUBO
     - Electrical count estimator; coupling is synthetic surrogate
   * - Coupled block configurations
     - Exact QUBO and feasible-domain enumeration; SA
     - bSB with identical penalties and common polishing
     - Synthetic benchmark, no plant validation
   * - IV sweep parameters
     - Physical nonlinear least squares
     - Discrete model/fault hypothesis selection as an extension
     - Classical estimator delivered; QI extension proposed
   * - MPPT-derived IV curves
     - Selected-parameter physical fit; external PVPRO comparison
     - Coupled module-family/parameter hypotheses
     - Classical estimator delivered; QI extension proposed
   * - Inverter efficiency
     - Nonnegative least squares; external Sandia fit
     - Joint discrete converter-family selection
     - 1-D classical curve; QI not needed for its convex fit
   * - Thermal derating
     - Piecewise constrained fit
     - Discrete cooling-state/threshold hypotheses
     - Single-state classical fit; QI extension proposed
   * - Industrial batch scheduling
     - Native MILP and actual-start enumeration
     - One-hot starts and conservative capacity-slack QUBO
     - Synthetic deadlines and scenario ceilings; no plant dispatch
   * - Window adequacy and firm capacity
     - Exact state enumeration and finite offer search
     - None used
     - Synthetic common outages, EENS/LOLE; no annual forecast
   * - Cyclic renewable firming
     - MILP and LP capacity lower bound
     - None used
     - Synthetic chronological profiles, losses and mode exclusivity
   * - Preventive line-outage screening
     - Classical security-constrained LP and 70% margin heuristic
     - None; convex continuous problem
     - Explicit connected single-line outages, fixed injections; synthetic
   * - Network curtailment and rating upgrades
     - DC LP, transport and copperplate relaxations
     - None: continuous convex problem
     - Synthetic connected grids; physical feasibility and one-interval cost
   * - Battery availability portfolio
     - MILP and native subset enumeration
     - Conservative cost-cover QUBO via exact, SA and bSB
     - Synthetic duration/SOC sensitivity; no operational dispatch
   * - Repeated evidence batches
     - Versioned batch calibration and temporal validation
     - Re-solve selected coupled hypotheses as evidence improves
     - Local store and example; no automated monitoring

.. list-table:: Future research, not implemented
   :header-rows: 1
   :widths: 24 25 29 22

   * - Use case
     - Classical baseline
     - Quantum-inspired candidate
     - Required additional evidence
   * - Unknown inverter inventory
     - Mixed-integer model or constrained template search
     - bSB QUBO selecting converter families/counts
     - Per-device telemetry or informative bounds
   * - MPPT input-to-string mapping
     - Graph matching/MILP
     - Assignment QUBO via bSB or annealing
     - Channel-level electrical traces
   * - Tracker backtracking mode and axis tilt
     - Profile search plus continuous fit
     - Mode/geometry group selection
     - Angle telemetry and low-sun conditions
   * - Bifaciality/albedo/design separation
     - Bayesian physical inference
     - Discrete coupled hypothesis selection
     - Rear irradiance or independent albedo
   * - Static obstruction/shading geometry audit
     - Ray tracing plus sparse regression/MILP
     - Sparse obstruction-library selection
     - Geometry or validated shade templates
   * - Irradiance sensor scale versus installed capacity
     - Constrained errors-in-variables fit
     - Calibration hypothesis selection
     - Independent scale reference
   * - Heterogeneous module-family mixture
     - Mixture models/MILP
     - Constrained component-library selection
     - Resolved IV/channel observations
   * - Next best commissioning measurement
     - Greedy information gain and MILP
     - Budgeted experimental-design QUBO
     - Cost model and parameter uncertainty
   * - Replacement/retrofit scenario selection
     - MILP and dynamic programming
     - Coupled feasible component selection
     - Engineering constraints and cost inputs

Tensor-network probability models or quantum-inspired sampling may become
useful for structured posterior approximations, but are not implemented and
should be compared with sparse graphical models, variational inference and MCMC.
A dense QUBO is not automatically the right representation for every row above.

Probability-robust reserve procurement
--------------------------------------

:doc:`/probability_ambiguity` extends nominal adequacy with uncertainty in
probability estimates and fixed-window procurement costs.

Battery reserve depletion: :doc:`/reserve_depletion` tracks sequential energy
inventory before selecting a fixed-fee availability offer.

Shared export allocation: :doc:`/shared_export` compares independent requests,
clipping and coordinated discharge under one connection.

:doc:`/curtailment_recovery` screens surplus-only battery recovery under a net-export ceiling.

:doc:`/ramp_deliverability`: distinguish capacity from timely output and pre-positioning cost.

:doc:`/hourly_matching`: compare total-energy purchases with simultaneous coverage.

Bidirectional activation readiness: :doc:`/storage_headroom` adds an exact
classical initial-SOC certificate, independent small path-state LP reference,
and minimum-movement preparation. Synthetic uncertainty boxes, no quantum use.

:doc:`/hydro_water`: classical sparse reservoir LP, synthetic water balance,
minimum releases and terminal floor. No quantum method or field validation.

:doc:`/water_value`: optional concave terminal-inventory valuation, common
policy accounting and classical LP; synthetic, no field valuation claim.

Continuous ramp energy reconciliation
--------------------------------------

See :doc:`/ramp_energy`: exact shortage/spill integration and feasibility auditing.

Recharge recovery
---------------------

See :doc:`/recharge` for minimum-cost recovery between reserve services.

Standby reserve readiness
----------------------------------------------------------------------

:doc:`standby_reserve` screens initial battery energy after auxiliary consumption
and standing losses. Synthetic, offline; no field execution or quantum claim.

See :doc:`path_reserve` for complete-path reserve sizing and omitted-path risk.

* :doc:`gallery/plot_firm_duration`: synthetic firm power after waiting, with losses.

The firm-duration study now includes finite-scenario robust commitments; see :doc:`/firm_duration`.

Firm-duration validation also covers cancellation-resistant power response and
exact terminal obligations; see :doc:`/firm_duration`.

:doc:`/gallery/plot_signed_recharge` separates purchase credits from surplus assumptions.

:doc:`/gallery/plot_common_recharge` compares fixed recharge commitments with perfect-foresight path optima.

:doc:`auxiliary_recharge` funds battery DC auxiliaries between mandatory services.

:doc:`/gallery/plot_shared_import` screens recharge feasibility behind shared connections.

:doc:`/gallery/plot_standing_loss_recharge` selects recharge timing under standing losses and identifies infeasible loss-unaware plans.

:doc:`/gallery/plot_common_loss_recharge` commits one loss-aware charging schedule across declared service paths.

:doc:`/gallery/plot_shared_loss_recharge` coordinates heterogeneous losses behind a gross import cap.

:doc:`/gallery/plot_auxiliary_paths` protects both energy bounds under auxiliary scenarios.

Finite retention scenarios: :doc:`/common_recharge` and :doc:`/gallery/plot_loss_paths`; evidence in ``research/loss-paths-20261215.md``.

Discrete charging-step limits: :doc:`/common_recharge` and :doc:`/gallery/plot_charge_steps`; research in ``research/charge-steps-20261216.md``.

Continuous inventory under linear net DC ramps: :doc:`/ramp_inventory` and :doc:`/gallery/plot_ramp_inventory`; evidence in ``research/ramp-inventory-20261217.md``.

Directional AC conversion: :doc:`/gallery/plot_ac_ramp`; ``enerqit.ac_ramp.audit_ac_ramp`` splits power reversals before applying efficiency. Evidence: ``research/ac-ramp-20261218.md``.

Efficiency uncertainty envelopes: :doc:`/gallery/plot_efficiency_box`; ``enerqit.efficiency_box.audit_efficiency_box`` audits both inventory limits across a declared constant-efficiency box.

Joint initial-energy/efficiency bounds: :doc:`/gallery/plot_initial_energy`; ``audit_efficiency_box`` accepts mutually exclusive ``initial_dc_mwh`` or ``initial_dc_mwh_bounds`` in usable DC MWh.

Capacity/SOC readiness: :doc:`/gallery/plot_capacity_soc`; ``enerqit.capacity_soc.audit_capacity_soc_box`` preserves initial energy = usable SOC times usable capacity. Synthetic validation, fixed AC response, no field certification. Evidence: ``research/capacity-soc-20261221.md``.

Finite retention trajectories: :doc:`/gallery/plot_retention_audit`; ``audit_retention_paths`` in ``enerqit.capacity_soc`` evaluates every supplied loss path against the same response. No unsampled-rate guarantee.

Discharge survival: :doc:`/gallery/plot_discharge_survival`; ``enerqit.discharge_survival.discharge_survival`` reports first exhaustion and unserved AC energy under a horizon-long shutdown rule. Evidence: ``research/discharge-survival-20261223.md``.

Output-power screening: :doc:`/gallery/plot_discharge_limits`; ``discharge_survival`` accepts optional ``discharge_limit_ac_mw`` and reports power-first shortfall decomposition. Evidence: ``research/discharge-limits-20261224.md``.

Paired discharge scenarios: :doc:`/gallery/plot_discharge_scenarios`.

Subinterval charging restrictions: :doc:`/gallery/plot_charge_windows`.

Charging-plan restriction audit: :doc:`/gallery/plot_charge_audit`.

Continuous charging-ramp audit: :doc:`/gallery/plot_charge_ramps`.

Charging power uncertainty (29 December 2026)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
``enerqit.charge_windows.audit_charge_envelope`` integrates ordered lower/upper
linear envelopes. Positive-part monotonicity gives sharp excess-energy bounds
under pointwise containment, which cannot be inferred from endpoint data alone.
The offline gallery ``plot_charge_envelope.py`` executes the current QML role;
nominal zero excess becomes an ambiguous [0, 1/60] AC MWh synthetic interval.
This is a classical bound, not a probability, penalty or stability certificate.

Between-sample slew envelopes: :doc:`/gallery/plot_charge_slew`.
``audit_charge_slew`` constructs attainable nonnegative rate-cone bounds from
exact samples and a declared global slew limit; no calibration is inferred.

Common charging-sensor bias: :doc:`/gallery/plot_charge_bias`.
``audit_charge_bias`` bounds excess under one constant additive bias interval
and a declared slew limit. Independent noise and drifting bias are excluded.

Interval-valued charging measurements: :doc:`/gallery/plot_charge_sample_bands`.
``audit_charge_sample_bands`` propagates sample constraints through a global
slew limit and rejects inconsistent evidence; no confidence coverage is inferred.
