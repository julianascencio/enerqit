API Reference
=============

Public entry points
-------------------

Start with ``enerqit.solar`` for the solar application and ``enerqit.solvers``
for interchangeable binary solvers. These modules re-export the functions
documented below from their implementation modules; their signatures and
return values are the same.

.. code-block:: python

   from enerqit.datasets import fixed_array
   from enerqit.solar import fit_orientation

   observations, truth = fixed_array(seed=42)
   result = fit_orientation(observations, latitude=35, longitude=-5)
   print(result.to_dict())

.. list-table:: API map
   :header-rows: 1
   :widths: 35 65

   * - Entry point
     - Use
   * - ``enerqit.solar``
     - Forward PV predictions, orientation/tracker fits and equipment
       characterization.
   * - ``enerqit.qubo``
     - Binary quadratic models, physical template encoding and Ising conversion.
   * - ``enerqit.solvers``
     - Exact, grouped exact, simulated annealing and simulated bifurcation solvers.
   * - ``enerqit.solvers.quantum``
     - Classical QAOA simulation and optional quantum SDK model exports.
   * - ``enerqit.datasets`` and ``enerqit.timeseries``
     - Synthetic inputs and a local study evidence store.
   * - ``enerqit.InferenceResult`` and ``enerqit.SolverResult``
     - Serializable result containers, defined in ``enerqit.results``.

For input units and operating assumptions, read the :doc:`data_contract` and
:doc:`methods`. The :doc:`example gallery </gallery/index>` demonstrates these
interfaces together.

Forward physics and inference
-----------------------------

.. automodule:: enerqit.pvsystem
   :members:

.. automodule:: enerqit.inference
   :members:

.. automodule:: enerqit.ivtools.sdm
   :members:

.. automodule:: enerqit.topology
   :members:

.. automodule:: enerqit.inverter
   :members:

.. automodule:: enerqit.thermal
   :members:

Industrial batch flexibility
----------------------------

.. automodule:: enerqit.flexibility
   :members:

.. automodule:: enerqit.flexibility_study
   :members:

Battery availability portfolios
-------------------------------

.. automodule:: enerqit.storage
   :members:

.. automodule:: enerqit.storage_study
   :members:

Optimization
------------

.. automodule:: enerqit.qubo
   :members:

.. automodule:: enerqit.solvers.classical
   :members:

.. automodule:: enerqit.solvers.bifurcation
   :members:

.. automodule:: enerqit.solvers.quantum
   :members:

Evidence and reproducibility
----------------------------

.. automodule:: enerqit.timeseries
   :members:

.. automodule:: enerqit.iotools.csv
   :members:

.. automodule:: enerqit.quality
   :members:

.. automodule:: enerqit.uncertainty
   :members:

.. automodule:: enerqit.results
   :members:

.. automodule:: enerqit.datasets
   :members:

.. automodule:: enerqit.benchmarking
   :members:

.. automodule:: enerqit.lineage
   :members:

.. automodule:: enerqit.lineage_study
   :members:

Network dispatch
----------------

.. automodule:: enerqit.network
   :members:

.. automodule:: enerqit.network_study
   :members:

Preventive outage screening
---------------------------

.. automodule:: enerqit.contingency
   :members:

.. automodule:: enerqit.contingency_study
   :members:

Chronological storage sizing
----------------------------

.. automodule:: enerqit.storage_sizing
   :members:

.. automodule:: enerqit.firming_study
   :members:

Application validation lab
---------------------------

.. automodule:: enerqit.experiments
   :members:

.. automodule:: enerqit.solvers.milp
   :members:

.. automodule:: enerqit.decomposition
   :members:

.. automodule:: enerqit.scaling
   :members:

.. automodule:: enerqit.chronological
   :members:

.. automodule:: enerqit.workflow_evaluation
   :members:

.. automodule:: enerqit.validation_study
   :members:

Probabilistic adequacy
-----------------------

.. automodule:: enerqit.adequacy
   :members:

.. automodule:: enerqit.adequacy_study
   :members:

Probability ambiguity
---------------------

.. automodule:: enerqit.robust_adequacy
   :members:

Reserve replay
--------------

.. automodule:: enerqit.reserve_replay
   :members:

Shared export
-------------

.. automodule:: enerqit.shared_export
   :members:

Curtailment recovery
--------------------

.. automodule:: enerqit.curtailment
   :members:

Ramp deliverability
-------------------

.. automodule:: enerqit.ramping
   :members:

Temporal procurement
-------------------------

.. automodule:: enerqit.matching
   :members:

Storage activation envelope
--------------------------------

.. automodule:: enerqit.storage_envelope
   :members:

Reservoir dispatch
------------------------

.. automodule:: enerqit.hydro
   :members:

Continuous-ramp accounting
---------------------------

.. automodule:: enerqit.ramp_energy
   :members:

Recharge planning
--------------------

See :doc:`recharge` for the reusable planning API.

Standby reserve envelopes
----------------------------------------------------------------------

.. automodule:: enerqit.standby

Complete-path envelopes
----------------------------------------------------------------------

.. automodule:: enerqit.path_reserve
   :members:

Firm service power
------------------------

.. automodule:: enerqit.firm_duration

Recharge price and terminal semantics are detailed in :doc:`signed_recharge`.

Common recharge
----------------------------------------------------------------------

.. automodule:: enerqit.common_recharge

See :doc:`auxiliary_recharge` for the optional DC auxiliary input to the recharge API.

Shared import
----------------------------------------------------------------------

.. automodule:: enerqit.shared_import
   :members:

See :doc:`loss_recharge` for ``plan_recharge`` continuous loss rates, reserved-energy and mass-balance outputs.

See :doc:`common_recharge` for ``plan_common_recharge`` optional loss/auxiliary/reserve inputs and path inventory outputs.

See :doc:`shared_import` for per-asset loss/auxiliary/reserve inputs and inventory outputs.

``plan_common_recharge`` accepts mutually exclusive shared or per-path auxiliary profiles; see :doc:`common_recharge`.

Finite retention scenarios: :doc:`/common_recharge` and :doc:`/gallery/plot_loss_paths`; evidence in ``research/loss-paths-20261215.md``.

Discrete charging-step limits: :doc:`/common_recharge` and :doc:`/gallery/plot_charge_steps`; research in ``research/charge-steps-20261216.md``.

Continuous inventory under linear net DC ramps: :doc:`/ramp_inventory` and :doc:`/gallery/plot_ramp_inventory`; evidence in ``research/ramp-inventory-20261217.md``.

Directional AC conversion: :doc:`/gallery/plot_ac_ramp`; ``enerqit.ac_ramp.audit_ac_ramp`` splits power reversals before applying efficiency. Evidence: ``research/ac-ramp-20261218.md``.

.. automodule:: enerqit.ac_ramp
   :members:

Efficiency uncertainty envelopes: :doc:`/gallery/plot_efficiency_box`; ``enerqit.efficiency_box.audit_efficiency_box`` audits both inventory limits across a declared constant-efficiency box.

.. automodule:: enerqit.efficiency_box
   :members:

Joint initial-energy/efficiency bounds: :doc:`/gallery/plot_initial_energy`; ``audit_efficiency_box`` accepts mutually exclusive ``initial_dc_mwh`` or ``initial_dc_mwh_bounds`` in usable DC MWh.

Capacity/SOC readiness: :doc:`/gallery/plot_capacity_soc`; ``enerqit.capacity_soc.audit_capacity_soc_box`` preserves initial energy = usable SOC times usable capacity. Synthetic validation, fixed AC response, no field certification. Evidence: ``research/capacity-soc-20261221.md``.

.. automodule:: enerqit.capacity_soc
   :members:

Finite retention trajectories: :doc:`/gallery/plot_retention_audit`; ``audit_retention_paths`` in ``enerqit.capacity_soc`` evaluates every supplied loss path against the same response. No unsampled-rate guarantee.

Discharge survival: :doc:`/gallery/plot_discharge_survival`; ``enerqit.discharge_survival.discharge_survival`` reports first exhaustion and unserved AC energy under a horizon-long shutdown rule. Evidence: ``research/discharge-survival-20261223.md``.

.. automodule:: enerqit.discharge_survival
   :members:

Output-power screening: :doc:`/gallery/plot_discharge_limits`; ``discharge_survival`` accepts optional ``discharge_limit_ac_mw`` and reports power-first shortfall decomposition. Evidence: ``research/discharge-limits-20261224.md``.

Paired discharge scenarios: :doc:`/gallery/plot_discharge_scenarios`.

.. automodule:: enerqit.discharge_scenarios
   :members:

Subinterval charging restrictions: :doc:`/gallery/plot_charge_windows`.

.. automodule:: enerqit.charge_windows
   :members:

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
