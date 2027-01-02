# Methods note

EnerQit separates four concerns: physical forward prediction, statistical
identifiability of an inverse problem, constrained binary encoding, and solver
performance. Success at one layer does not establish success at the others.

Configuration recovery conditions on measured weather, known capacity and a
simplified loss model. Equipment curves are estimated only over observable
regimes. A single-diode model can reconstruct an IV curve from operating MPP
evidence under sufficiently informative conditions and parameter assumptions;
power alone generally cannot identify its full parameterization.

The binary layer encodes weighted template residuals with one-hot and inventory
equalities. It preserves constants and documents QUBO/Ising sign conventions.
Classical exact, native feasible enumeration and Metropolis annealing provide
baselines for a transparent ballistic simulated-bifurcation reference solver.
Optional dimod/Qiskit exports preserve the problem, not the classical solver
dynamics. Quantum hardware advantage is a separate empirical question.

Primary references:

- Holmgren et al. (2018), *pvlib python: a python package for modeling solar
  energy systems*, JOSS, https://doi.org/10.21105/joss.00884.
- De Soto et al. (2006), *Improvement and validation of a model for photovoltaic
  array performance*, https://doi.org/10.1016/j.solener.2005.06.010.
- Goto et al. (2021), *High-performance combinatorial optimization based on
  classical mechanics*, https://doi.org/10.1126/sciadv.abe7953.
- DuraMAT PVPRO, operational PV parameter extraction source and references:
  https://github.com/DuraMAT/pvpro.
- Official pvlib inverter model documentation:
  https://pvlib-python.readthedocs.io/en/stable/reference/inverter.html.
- IBM QAOA tutorial:
  https://quantum.cloud.ibm.com/docs/en/tutorials/quantum-approximate-optimization-algorithm.
- D-Wave model conventions:
  https://docs.dwavequantum.com/en/latest/concepts/models.html.

The delivered synthetic experiments verify implementation behavior; they do
not establish a field performance result, novelty, patentability, OEM agreement,
or quantum-inspired advantage.

## Battery availability portfolio study (10 November 2026)

The [duration-aware portfolio study](../docs/sphinx/source/battery_portfolio.rst)
adds a fixed-fee binary cover model constrained by AC power, DC usable energy,
SOC, SOH, efficiency and export headroom. It compares SciPy/HiGHS MILP, native
subset enumeration, conservative QUBO exact enumeration and the existing SA/bSB
solvers. [SciPy MILP documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html)
defines the classical solver interface; Goto et al. (2021), cited above, motivates
the existing classical bSB method. The algebraic penalty bound and rounding
limits are derived in the study and exhaustively tested on small instances.

Official Elexon SYSWARN metadata and NESO's GC0166 update motivate the problem;
all battery offers and fees are synthetic. The numerical result does not
validate Grid Code compliance, reconstruct dispatch, or establish quantum
advantage. The complete agent trace, solver budgets and environment are in
[the recorded benchmark](../benchmarks/results/battery-engineer-20261110.json).
This contribution was AI-generated and checked with physical accounting tests,
independent exact oracles and runnable examples; human and field review remain
separate from these implementation checks.

## Industrial batch flexibility (second 10 November 2026 run)

[The batch scheduling study](../docs/sphinx/source/batch_flexibility.rst) is
motivated by the IEA's 5 November Spain energy-policy review. Its scheduling
formulation is an independent engineering interpretation, not an IEA algorithm
or empirical reproduction. All site inputs are synthetic. The native binary
start-time model uses SciPy/HiGHS MILP, compared against actual-start enumeration
and the existing exact/SA/bSB backends. Conservative upper rounding of demand and
lower rounding of headroom preserves the direction of physical feasibility.
Per-job cost shifting yields a nonnegative objective and a bounded sufficient
penalty even with negative energy prices; exhaustive state tests check this.

Every job's energy and completion deadline are preserved. One common schedule
meets all declared scenarios, without suggesting a calibrated risk probability.
The study retains failed/inferior solver outcomes, deterministic sensitivities
and 4/8/16-job resource measurements. The complete result is in
`benchmarks/results/flexibility-engineer-20261110.json`. Native MILP remains the
recommendation; no hardware, field-validation or quantum-advantage claim is made.
This AI-generated implementation has automated accounting/oracle checks and
requires separate human and field review before operational use.

## Network curtailment screening (10 November 2026)

The [study](../docs/sphinx/source/network_curtailment.rst) uses standard lossless
DC nodal/angle constraints, as documented in [PyPSA's power-flow reference](https://docs.pypsa.org/latest/user-guide/optimization/power-flow/).
Ember's [5 November grid guide](https://ember-energy.org/latest-insights/building-a-grid-for-the-age-of-power/)
is context, not calibration. The independently authored synthetic triangle has an
analytic 120 MW renewable transfer limit, allowing an objective and physical
feasibility reference independent of LP assembly. Classical LP solves this convex
problem; quantum-inspired methods are not needed. The AI-generated implementation
is checked automatically; field validation and human scientific review remain open.

## Preventive security (11 November 2026)

[Study](../docs/sphinx/source/preventive_security.rst): explicit post-outage topology constraints with common injections. [PyPSA documentation](https://docs.pypsa.org/latest/user-guide/optimization/contingencies/) provides methodological context; this implementation uses reduced nodal solves, not BODF. Synthetic radial-cut references validate the LP; no operational certification or quantum advantage is claimed.

## Chronological firming (13 November 2026)

[Study](../docs/sphinx/source/renewable_firming.rst) implements standard storage balances and binary charge/discharge modes. [PyPSA storage documentation](https://docs.pypsa.org/latest/user-guide/optimization/storage/) provides technical context; [Ember](https://ember-energy.org/latest-insights/harnessing-the-winds/) motivates complementarity. Synthetic deficit-block lower bounds validate results independently; no field or global-cost replication claimed.

## Application readiness validation lab (2026-11-13)

JRC148269, *Outlook Report on Quantum* (2026-10-30), DOI
[10.2760/3778089](https://doi.org/10.2760/3778089), motivates independent application
evaluation. The user-supplied Alex G. Lee outlook is a secondary interpretation;
its agentic workflow proposals are not measured JRC acceleration results.

[The validation lab](../docs/sphinx/source/validation_lab.rst) implements classical
MILP binary-product linearization, constrained block conditioning, deadline-based
benchmarking, sparse cyclic storage sizing and chronological holdouts. Historical
inputs come from [OPSD version 2020-10-06](https://doi.org/10.25832/time_series/2020-10-06),
with source hashes and provider attribution. The configured 2018/2019 German
aggregate-shape scenario is not co-located asset validation. See the protocol for
the proof scope of fixed net-balance modes, assumed costs/calendar degradation,
benchmark limits and pending human review. No quantum advantage is claimed.

## Window adequacy (14 November 2026)

[Study](../docs/sphinx/source/adequacy_risk.rst) uses probability-weighted unserved energy and shortage duration, motivated by [ENTSO-E adequacy methodology](https://www.entsoe.eu/outlooks/adequacy-methodology/). Synthetic common-outage probabilities are explicit; two-unit hand calculations and independent binomial references validate enumeration. No regional or annual forecast claimed.

Probability ambiguity (2026-11-15): sparse total-variation LP and finite reserve-offer search. See the probability-ambiguity guide for equations, operator sources, synthetic data and independent reference tests.

Energy-limited reserve (2026-11-16): causal no-recharge replay, analytic energy bound and independent LP references; see reserve_depletion guide.

Shared export (17 November 2026): sparse finite-energy dispatch LP, independently enumerated references and explicit Forbach source discrepancy; see shared_export guide.

Curtailment recovery (18 November 2026): causal surplus charging, explicit AC/DC ledger and independent inventory LP references. See curtailment_recovery guide.

Ramp deliverability adds a sparse classical LP with independent tiny-path enumeration. See the ramp guide for synthetic assumptions and transition-energy limitations.

Temporal matching uses a sparse classical LP and independent analytic/grid references. See the hourly-matching guide for synthetic assumptions and accounting boundaries.

## Bidirectional storage readiness (21 November 2026)

The AEMO summer outlook release of 20 November motivates charging-headroom and
discharge-readiness screening. Standard constant-efficiency storage balances
(https://docs.pypsa.org/latest/user-guide/optimization/storage/) yield an exact
monotone cumulative bound for an independent interval box. See the
[derivation and limitations](../docs/sphinx/source/storage_headroom.rst).
Independent path-state LP references validate small synthetic cases.
No algorithmic novelty, field calibration or quantum advantage is claimed.

## Reservoir water allocation, 22 November 2026

See [model and sources](../docs/sphinx/source/hydro_water.rst). NVE supplies
context only. Standard constant-head water balance and sparse LP, independently
checked against tiny physical enumeration; no research novelty claimed.

## Terminal water value, 23 November 2026

[Derivation and sources](../docs/sphinx/source/water_value.rst) document the
concave hypograph LP and common policy accounting. Independent tiny enumeration
and default-API regression tests; no algorithmic novelty or field valuation claim.

Continuous ramp energy uses trapezoid/triangle integration with explicit zero crossings, independently checked by adaptive quadrature. See `enerqit/ramp_energy.py`; no algorithmic novelty or quantum claim.

Reserve recharge extends chronological energy balance with nonnegative purchase costs, import caps and terminal inventory; independent enumeration and activation replay audit the LP. See the recharge guide.

Standby reserve envelopes integrate constant-forcing DC energy dynamics exactly, then intersect robust affine preimages. The guide derives the method and distinguishes automated tests from field validation: `docs/sphinx/source/standby_reserve.rst`.

Finite complete-path reserve envelopes intersect shared-initial-inventory constraints across trajectories. Independent state LPs and omitted-path replay are documented in `docs/sphinx/source/path_reserve.rst`.

Firm-duration screening intersects affine inventory constraints from existing standby physics; independently tested by ODE integration/root finding. No quantum execution or project certification.

Firm-duration extension: one common commitment across declared finite scenarios; no guarantee for unlisted conditions.

Firm-duration numerical validation now covers tiny service withdrawals against large inventories with exact terminal obligations.

Signed recharge preserves bounded inventory LP physics and adds an explicit terminal maximum; see docs/sphinx/source/signed_recharge.rst.

Common recharge uses shared controls and path-specific inventory LP constraints; see docs/sphinx/source/common_recharge.rst for accounting and limitations.

Auxiliary-aware recharge adds constant DC consumption to the sparse inventory LP and uses the independent standby audit. See `docs/sphinx/source/auxiliary_recharge.rst`.

Shared import adds aggregate charging inequalities to asset inventory LPs. Accounting, physical replay and enumeration references: docs/sphinx/source/shared_import.rst.

Standing-loss recharge uses the existing exact standby transition in a sparse LP. Independent matrix-exponential vertex enumeration and ODE integration check physical feasibility and optimality; no quantum method is needed. See `docs/sphinx/source/loss_recharge.rst`.

Common-path recharge now reuses the exact standing-loss transition with shared controls. A separate state-eliminated polygon reference and continuous ODE integration validate optimality/feasibility; see `docs/sphinx/source/common_recharge.rst`.

Shared-import optimization now includes per-asset continuous losses, auxiliaries and inaccessible reserve. Exact transitions and independent threshold/ODE references are described in `docs/sphinx/source/shared_import.rst`.

Common recharge accepts jointly declared service/auxiliary scenarios. Both upper and lower inventory constraints matter; see `docs/sphinx/source/common_recharge.rst`.

Finite retention scenarios: `enerqit.common_recharge`, independent matrix-exponential/ODE references, `research/loss-paths-20261215.md`.

Discrete charging steps: `enerqit.common_recharge`, `docs/examples/plot_charge_steps.py`, research in `research/charge-steps-20261216.md`.

Continuous inventory under linear net DC power: [research record](../research/ramp-inventory-20261217.md), [validation](../validation/ramp-inventory-20261217.md) and [offline gallery](../docs/examples/plot_ramp_inventory.py). Synthetic analytic/ODE validation; no quantum advantage claim.

Directional AC ramps: `enerqit.ac_ramp.audit_ac_ramp`; run `python -m enerqit.ac_ramp_study`. See `docs/examples/plot_ac_ramp.py` and `research/ac-ramp-20261218.md`.

Efficiency uncertainty: `python -m enerqit.efficiency_box_study`; gallery `docs/examples/plot_efficiency_box.py`, evidence `research/efficiency-box-20261219.md`. Classical envelope audit, no quantum advantage claim.

Initial-energy uncertainty: `python -m enerqit.initial_energy_study`; gallery `docs/examples/plot_initial_energy.py`, evidence `research/initial-energy-20261220.md`. Synthetic joint-box audit, no quantum advantage claim.

Capacity/SOC readiness: `python -m enerqit.capacity_soc_study`; [offline gallery](../docs/examples/plot_capacity_soc.py), evidence `research/capacity-soc-20261221.md`. Coupled usable-capacity/SOC audit with synthetic validation; no quantum execution.

Finite retention audits: `python -m enerqit.retention_audit_study`; gallery `docs/examples/plot_retention_audit.py`, evidence `research/retention-audit-20261222.md`. Synthetic fixed-response stress test.

Discharge survival: `python -m enerqit.discharge_survival_study`; gallery `docs/examples/plot_discharge_survival.py`. Explicit first exhaustion and unserved AC MWh, synthetic validation.

Discharge power limits: `python -m enerqit.discharge_limits_study`; gallery `docs/examples/plot_discharge_limits.py`. Separate output-power and exhaustion shortfalls with synthetic design screening.

Paired discharge scenarios: `python -m enerqit.discharge_scenarios_study`; see `docs/examples/plot_discharge_scenarios.py`.

Charging restrictions: `python -m enerqit.charge_windows_study`; see `docs/examples/plot_charge_windows.py`.

Charging-plan audit: `python -m enerqit.charge_audit_study`; see `docs/examples/plot_charge_audit.py`.

Continuous charging-ramp audit: `python -m enerqit.charge_ramps_study`; see `docs/examples/plot_charge_ramps.py`.

Charging uncertainty: `audit_charge_envelope` bounds excess AC MWh under declared pointwise linear envelopes. Run `python -m enerqit.charge_envelope_study`; gallery: `docs/examples/plot_charge_envelope.py`. Synthetic assumptions, no confidence or field certification.

Between-sample excursions: `audit_charge_slew` and `docs/examples/plot_charge_slew.py` bound charging excess with exact samples and a declared rate limit. Synthetic, uncalibrated example; no dispatch.

Common calibration bias: `audit_charge_bias`; run `python -m enerqit.charge_bias_study` and `docs/examples/plot_charge_bias.py`. Synthetic assumptions, no calibrated accuracy or dispatch.

See the [interval-valued measurement study](../docs/examples/plot_charge_sample_bands.py) for rate-consistent charging-cap bounds.
