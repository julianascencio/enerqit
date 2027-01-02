User Guide
==========

The User Guide introduces EnerQit's physical models, optimization methods,
data requirements and reproducible study workflows. Start with the package
overview, run a small inference, then follow the modelling topics relevant to
your measurements.

.. toctree::
   :caption: Getting started
   :maxdepth: 1

   overview
   /installation
   /start

.. toctree::
   :caption: Modelling topics
   :maxdepth: 1

   /use_cases
   /data_contract
   /methods
   /adequacy_risk
   /renewable_firming
   /preventive_security
   /network_curtailment
   /batch_flexibility
   /quantum

.. toctree::
   :caption: Analysis and reproducibility
   :maxdepth: 1

   /benchmarking
   /validation_lab
   /workflow

.. toctree::
   :caption: Extras
   :maxdepth: 1

   nomenclature
   faq
   /project

The :doc:`/gallery/index` contains executable examples with plots and
downloadable source. For function signatures, use the :doc:`/api`; for the
papers and technical sources behind the implementation, see the
:doc:`/research/index`.

.. toctree::
   :maxdepth: 1

   /probability_ambiguity

.. toctree::
   :maxdepth: 1

   /reserve_depletion

.. toctree::
   :maxdepth: 1

   /shared_export

.. toctree::
   :maxdepth: 1

   /curtailment_recovery

.. toctree::
   :maxdepth: 1

   /ramp_deliverability
   /hourly_matching
   /storage_headroom
   /hydro_water

.. toctree::
   :maxdepth: 1

   /water_value

.. toctree::
   :maxdepth: 1

   /ramp_energy

.. toctree::
   :maxdepth: 1

   /recharge

   /standby_reserve

   /path_reserve

   /firm_duration

.. toctree::
   :maxdepth: 1

   /signed_recharge
   /common_recharge
   /auxiliary_recharge
   /shared_import
   /loss_recharge

For a common charging commitment with standing losses and auxiliaries, see
:doc:`/gallery/plot_common_loss_recharge` and :doc:`/common_recharge`.

See :doc:`/gallery/plot_shared_loss_recharge` for loss-aware portfolio charging.

See :doc:`/gallery/plot_auxiliary_paths` for uncertain auxiliary demand.

Finite retention scenarios: :doc:`/common_recharge` and :doc:`/gallery/plot_loss_paths`; evidence in ``research/loss-paths-20261215.md``.

Discrete charging-step limits: :doc:`/common_recharge` and :doc:`/gallery/plot_charge_steps`; research in ``research/charge-steps-20261216.md``.

.. toctree::
   :maxdepth: 1

   /ramp_inventory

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
