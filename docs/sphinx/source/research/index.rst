Research Library
================

EnerQit connects implemented methods to a selected scientific evidence base.
The `methods note on GitHub
<https://github.com/julianascencio/enerqit/blob/main/paper/README.md>`_ records
the initial references and separates physical prediction, inverse-problem
identifiability, binary encoding and solver performance. Evidence at one layer
does not establish validity at the others.

Use the :doc:`/methods` and :doc:`/quantum` guides for the implemented assumptions
and conventions, and the :doc:`/api` for callable behavior.

A dated :doc:`battery portfolio study </battery_portfolio>` connects energy news
to independently checked physical optimization and an agent-led runnable example.

.. toctree::
   :hidden:

   /battery_portfolio
   /adaptation_evidence

The :doc:`batch flexibility study </batch_flexibility>` extends this workflow to
industrial deadlines, rebound overload and shared-scenario feasibility. A
`persistent research ledger <https://github.com/julianascencio/enerqit/blob/main/research/news-ledger.json>`_
records dated candidate selection and deferred cases.

Sources and their role
----------------------

.. list-table:: Current evidence base
   :header-rows: 1
   :widths: 30 40 30

   * - Source
     - Role in EnerQit
     - Scope of the connection
   * - `Holmgren et al. (2018), pvlib python
       <https://doi.org/10.21105/joss.00884>`_
     - PV forward physics used by ``enerqit.pvsystem`` and the inverse estimators.
     - EnerQit builds on pvlib; it does not establish new validation of every
       underlying physical model.
   * - `De Soto et al. (2006), Improvement and validation of a model for
       photovoltaic array performance
       <https://doi.org/10.1016/j.solener.2005.06.010>`_
     - Reference-parameter translation through pvlib for the single-diode
       calculations in ``enerqit.ivtools.sdm``.
     - Fitted curves remain conditional on effective irradiance, cell temperature
       and the parameters held fixed.
   * - `Goto et al. (2021), High-performance combinatorial optimization based
       on classical mechanics <https://doi.org/10.1126/sciadv.abe7953>`_
     - Ballistic simulated-bifurcation concept behind the transparent NumPy
       reference solver in ``enerqit.solvers.bifurcation``.
     - This is a classical CPU implementation. It does not reproduce the paper's
       hardware, throughput or benchmark claims.
   * - `DuraMAT PVPRO <https://github.com/DuraMAT/pvpro>`_
     - A published alternative for operational PV parameter extraction and a
       potential external benchmark.
     - EnerQit's operational MPP fit is its own implementation, not PVPRO.
   * - `Official pvlib inverter model documentation
       <https://pvlib-python.readthedocs.io/en/stable/reference/inverter.html>`_
     - Context for inverter forward models and stronger multi-voltage
       alternatives to the current efficiency fit.
     - The existing efficiency estimator fits a simpler nonnegative loss model;
       it does not implement Sandia parameter fitting.
   * - `IBM QAOA tutorial
       <https://quantum.cloud.ibm.com/docs/en/tutorials/quantum-approximate-optimization-algorithm>`_
     - Background for the QAOA cost/mixer concept and a future gate-model
       workflow.
     - EnerQit's small statevector demonstrator runs locally in NumPy. Qiskit
       export does not execute it on a quantum processor.
   * - `D-Wave model conventions
       <https://docs.dwavequantum.com/en/latest/concepts/models.html>`_
     - QUBO/Ising and binary quadratic model context for local export.
     - EnerQit tests its own signs, constants and bitstring energies; hardware
       embedding and annealer execution are not implemented.

Evidence available today
------------------------

The :doc:`adaptive evidence study </adaptation_evidence>` considers the
user-supplied Genesis AiX v0.3 research proposal through an offline PV solver
experiment. It keeps currentness, declared approval, effect evidence and
outcomes separate, with no quantum reliability or production-control claim.

The :doc:`/gallery/index` contains deterministic synthetic demonstrations of
PV configuration inference, equipment characterization, constrained optimization
and daily evidence handling. They show how to reproduce the code and inspect
outputs; they are not real-plant validation studies.

The :doc:`/benchmarking` page presents recorded small synthetic comparisons,
downloadable results and the evaluation protocol. Exact enumeration is fastest
on those instances. Heuristic budgets are explicitly reported, and are not
matched by runtime or evaluation count. No quantum-inspired or quantum-hardware
advantage has been established.

The `validation directory
<https://github.com/julianascencio/enerqit/tree/main/validation>`_ records the
delivered checks and environment. Current commit checks are available in
`GitHub Actions <https://github.com/julianascencio/enerqit/actions>`_. Keep those
implementation checks separate from field validation or globally calibrated
uncertainty claims.

How the evidence base develops
------------------------------

Developers select the papers, datasets and technical sources that define the
scientific direction. AI helps with implementation and documentation, while
maintainers retain control over review and acceptance. Validation is evolving;
generated code or interpretations may contain mistakes and need comparison with
the cited source and appropriate numerical evidence.

A useful research addition states the engineering question, the evidence needed,
the implemented assumptions and a reproducible comparison against a meaningful
classical baseline. See :doc:`/contributing/index` for the contribution process.

Planned research
----------------

The `roadmap <https://github.com/julianascencio/enerqit/blob/main/ROADMAP.md>`_
tracks validation on held-out field data, stronger optimization baselines,
scaling studies and future wind, intertemporal storage, grid and market
applications. Beyond the delivered battery availability study, these domains
and hardware experiments remain research directions; consult the
:doc:`/use_cases` register for what the package currently implements.

Network physics and curtailment
-------------------------------

The :doc:`network study </network_curtailment>` advances the Ember grid guide
backlog with DC nodal constraints, independent analytic references and upgrade
sensitivity. See `PyPSA's technical power-flow formulation
<https://docs.pypsa.org/latest/user-guide/optimization/power-flow/>`_ for background
on nodal and Kirchhoff cycle constraints. No PyPSA runtime or field validation is
claimed. Numerical data are synthetic, and classical LP is used without QUBO.

The :doc:`preventive security study </preventive_security>` adds shared-injection
outage constraints with independent radial-cut references. Ember (10 November
2026) supplies motivation; PyPSA contingency documentation supplies technical
context. All numerical inputs are synthetic, with no field validation claim.

The :doc:`renewable firming study </renewable_firming>` connects Ember’s
13 November article to a synthetic chronological mechanism test, with analytic
cyclic deficit references. No global results are claimed replicated.

Application evaluation and readiness
------------------------------------

The :doc:`validation lab </validation_lab>` implements the assessment inspired by
the JRC quantum outlook and the supplied Alex G. Lee interpretation. It adds
matched budgets, sparse chronological holdouts, shared records, block conditioning
and measured agent/script comparisons. Historical national profiles are distinguished
from synthetic gallery fixtures and co-located field validation. The JRC does not
endorse this implementation or establish its performance.

The :doc:`adequacy study </adequacy_risk>` connects the 13 November ENTSO-E
Winter Outlook to an independently checked synthetic common-outage model.
Exact enumeration removes sampling error, not calibration uncertainty.

Probability uncertainty
-----------------------

See :doc:`/probability_ambiguity` for the finite-support total-variation LP,
primary operator context and synthetic validation limits.

Energy-limited reserve: :doc:`/reserve_depletion` documents operator context,
restricted optimality and independent LP reference tests.

:doc:`/shared_export` documents co-location evidence, conflicting source ratings
and independent enumeration of the finite-energy export LP.

:doc:`/curtailment_recovery` separates captured energy, losses, remaining SOC and recovered export, with independent LP tests.

See :doc:`/ramp_deliverability` for dated operator context and independent dispatch checks.

See :doc:`/hourly_matching` for temporal procurement evidence and independent tests.

:doc:`/storage_headroom` connects the AEMO summer outlook (20 November 2026) to
synthetic bidirectional readiness. `PyPSA storage documentation
<https://docs.pypsa.org/latest/user-guide/optimization/storage/>`_ supplies
standard storage balance context; no PyPSA implementation or validation is claimed.
The exact monotonic-envelope derivation and independent path-state LP checks
are documented in the guide. No article or dataset is redistributed.

:doc:`/hydro_water` advances the reservoir backlog with NVE week-46 context,
standard constant-head water balances and independent exhaustive references.

:doc:`/water_value` adds concave continuation values to the existing reservoir
LP, with NVE context, PyPSA technical references and independent enumeration.

Continuous ramp accounting
---------------------------

See :doc:`/ramp_energy` for the 26 November NESO context, analytical integration,
synthetic evidence and independent quadrature validation.

Recharge between services
----------------------------

See :doc:`/recharge` for dated sources, classical LP and synthetic validation.

See :doc:`/standby_reserve` for exact continuous standing-loss transitions, the
28 November NESO context, PyPSA balance reference and independent LP/ODE checks.

:doc:`/path_reserve` records finite-path versus box guarantees, 29 November NESO
context and independent state-LP/physical-replay validation.

Firm-duration screening uses continuous standby physics; see :doc:`/firm_duration`
and the dated research/firm-duration-20261206.md candidate record.

The firm-duration study now includes finite-scenario robust commitments; see :doc:`/firm_duration`.

Firm-duration validation also covers cancellation-resistant power response and
exact terminal obligations; see :doc:`/firm_duration`.

:doc:`/signed_recharge` documents signed costs and terminal-inventory accounting.

Common recharge: :doc:`/common_recharge` documents finite-path information constraints and independent enumeration checks.

:doc:`/auxiliary_recharge` joins merged recharge/standby models with independent enumeration and physical replay; source context is dated, not calibration.

:doc:`/shared_import` documents coordinated recharge and its gross import boundary.

:doc:`/loss_recharge` couples continuous standing losses to recharge optimization; see the dated candidate, physics and independent-validation record in ``research/loss-recharge-20261210.md``.

Standing-loss reporting now uses an analytic integral with independent high-precision regression checks; see :doc:`/loss_recharge` and ``research/loss-accounting-20261211.md``.

:doc:`/common_recharge` now couples standing losses and auxiliaries across service alternatives; candidate/evidence and independent polygon/ODE checks are recorded in ``research/common-loss-20261212.md``.

Shared-import loss coupling and independent analytic/ODE validation: see :doc:`/shared_import` and ``research/shared-loss-20261213.md``.

Auxiliary scenarios and independent feasible-intersection/ODE references: :doc:`/common_recharge`, ``research/auxiliary-paths-20261214.md``.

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

Pointwise charging uncertainty: :doc:`/gallery/plot_charge_envelope`.
The reusable ``audit_charge_envelope`` gives sharp cap-excess bounds only under
caller-justified continuous containment; endpoint accuracy alone is insufficient.

Between-sample slew envelopes: :doc:`/gallery/plot_charge_slew`.
``audit_charge_slew`` constructs attainable nonnegative rate-cone bounds from
exact samples and a declared global slew limit; no calibration is inferred.

Common charging-sensor bias: :doc:`/gallery/plot_charge_bias`.
``audit_charge_bias`` bounds excess under one constant additive bias interval
and a declared slew limit. Independent noise and drifting bias are excluded.

Interval-valued charging measurements: :doc:`/gallery/plot_charge_sample_bands`.
``audit_charge_sample_bands`` propagates sample constraints through a global
slew limit and rejects inconsistent evidence; no confidence coverage is inferred.
