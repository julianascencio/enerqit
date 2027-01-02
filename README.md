# EnerQit

<p align="center">
  <a href="https://asvaconsulting.com">
    <img
      src="docs/sphinx/source/_static/asva-consulting.jpg"
      alt="ASVA Consulting"
      width="280"
    />
  </a>
</p>

<p align="center">
  <strong>Created by ASVA Consulting</strong><br>
  <a href="https://asvaconsulting.com">asvaconsulting.com</a><br>
  <a href="mailto:contacto@asvaconsulting.com">contacto@asvaconsulting.com</a>
</p>

**An open-source Python toolkit for quantum-inspired algorithms in energy systems.**

EnerQit connects physical energy models, inverse inference and reproducible solver
comparisons. Its first application is **solar PV**: infer array configurations,
estimate equipment response curves and compare classical and quantum-inspired
optimization on the same explicitly defined problem.

**[Documentation](https://julianascencio.github.io/enerqit/)** ·
[User Guide](https://julianascencio.github.io/enerqit/user_guide/index.html) ·
[Example Gallery](https://julianascencio.github.io/enerqit/gallery/index.html) ·
[API Reference](https://julianascencio.github.io/enerqit/api.html) ·
[Research Library](https://julianascencio.github.io/enerqit/research/index.html) ·
[Contributing](https://julianascencio.github.io/enerqit/contributing/index.html)

The documentation follows the scientific Python format used by
[OrbitalPV](https://github.com/julianascencio/orbital-pv): a user guide, executable
examples with figures, API reference and research sources. EnerQit's package
remains focused on energy inference and optimization.

## AI-assisted development and literature basis

EnerQit is **AI-native and human-controlled**. Most code, tests, examples and
documentation are AI-generated or AI-drafted. Human maintainers choose the
scientific direction and source literature, define requirements, and retain
control over review, acceptance and releases.

Assumptions and methods should be traceable to the selected papers, public
technical documentation or explicitly stated engineering assumptions. The
[research library](https://julianascencio.github.io/enerqit/research/index.html)
connects the implemented methods to their sources.

Validation is still developing. AI-generated implementations, explanations and
source interpretations may contain mistakes; human control does not mean every
line has received expert review. Automated checks, human review and validation on
real assets provide different evidence. Version 0.1.0 is a research implementation
validated on synthetic examples; verify assumptions and results for your use case.

## Install from source

Use Python 3.11 or newer in a clean environment. The CI matrix covers Python
3.11–3.13. From a checkout:

```bash
git clone https://github.com/julianascencio/enerqit.git
cd enerqit
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[examples]"
```

Optional extras support development, documentation and local model export:

```bash
python -m pip install -e ".[dev,docs]"
python -m pip install -e ".[quantum]"
```

## Quickstart

Recover the orientation of a synthetic fixed PV array with the public solar API:

```python
from enerqit.datasets import fixed_array
from enerqit.solar import fit_orientation

observations, truth = fixed_array(seed=42)
result = fit_orientation(
    observations,
    latitude=truth["latitude"],
    longitude=truth["longitude"],
)
print(result.parameters)
print(result.status, result.warnings)
result.to_json("results/orientation.json")
```

The observations above are **synthetic**. A fit is conditional on its inputs,
known capacities and forward-model assumptions; `status="estimated"` does not
establish a globally unique or unbiased answer. See the
[data contract](https://julianascencio.github.io/enerqit/data_contract.html) and
[physical inference guide](https://julianascencio.github.io/enerqit/methods.html).

Run the command-line demonstrations or a complete plotted example:

```bash
enerqit demo --output results/demo
enerqit benchmark --output results/benchmark.jsonl
python docs/examples/plot_orientation.py
```

The demo writes observations and a JSON result with provenance. The
[example gallery](https://julianascencio.github.io/enerqit/gallery/index.html)
contains executable studies with downloadable scripts and notebooks.

## Adaptive experiment evidence

The [Genesis-inspired evidence study](docs/sphinx/source/adaptation_evidence.rst)
adds local experiment lineage, currentness checks, exact recommendation scope,
effect-witness grades and explicit outcome classification. It applies the
user-supplied Genesis AiX v0.3 research proposal to a synthetic PV solver example.

```bash
python -m enerqit.lineage_study --output results/adaptation-evidence.json
python docs/examples/plot_adaptation_evidence.py
```

The study is entirely classical and offline. Increasing annealing reads uses
more compute; it does not establish quantum advantage or architecture value.
The evidence layer is advisory, with no hardware-control or production-security
claim. [Recorded results](benchmarks/results/adaptation-evidence-20261113.json)
retain improvements, regressions and inconclusive comparisons.

## Battery portfolio engineer

Run the Quantum ML Engineer from `energy-agents` on a news-motivated, offline
battery availability study. Eight fictional offers must sustain a synthetic
180 MW for three hours. EnerQit owns the physics, native MILP, conservative QUBO,
solver benchmarks and sensitivity analysis.

```bash
python -m pip install -e ".[dev,docs]"
python -m pip install -r requirements/agent-study.txt
python -m enerqit.storage_study --output results/battery-engineer.json
python docs/examples/plot_battery_portfolio.py
```

The power-only £7,000 selection supplies just 22.13 MW over the full block;
the feasible optimum costs £25,000. These are **synthetic fees and assets**, not
observed market costs. The default agent workflow is scripted and needs no API
key. [Read the study](docs/sphinx/source/battery_portfolio.rst) for source facts,
assumptions, exact certificates and stochastic outcomes. The optional agent is
pinned to an immutable revision from [energy-agents PR #19](https://github.com/julianascencio/energy-agents/pull/19).

## Network curtailment engineer

The [step-by-step grid example](docs/examples/plot_network_curtailment.py) invokes
the existing Quantum ML Engineer to compare copperplate, transport and DC dispatch.
All network values are synthetic. In the one-hour triangle, the DC-feasible
optimum curtails 30 MWh at a €3,000 firm-generation cost; relaxed models overload
a line. A 10 MW bottleneck rating increase removes that cost in this scenario.
Classical LP is appropriate; no quantum advantage or realized savings are claimed.

```bash
python -m pip install -e '.[dev,docs]' -r requirements/agent-study.txt
python -m enerqit.network_study --output results/network-engineer.json
python docs/examples/plot_network_curtailment.py
```

[Equations, evidence, limitations and validation](docs/sphinx/source/network_curtailment.rst).

## Industrial flexibility engineer

The new [step-by-step example](docs/examples/plot_batch_flexibility.py) schedules
noninterruptible jobs against deadlines and grid headroom in multiple scenarios.
It uses the same Quantum ML Engineer and compares native MILP, actual-start
exhaustive enumeration, exact QUBO, annealing and simulated bifurcation.

```bash
python -m pip install -e ".[dev,docs]" -r requirements/agent-study.txt
python -m enerqit.flexibility_study --output results/flexibility-engineer.json
python docs/examples/plot_batch_flexibility.py
```

For the synthetic 9 MWh workload, price-only planning costs €105 but exceeds the
grid ceiling by 5 MW; nominal-only planning costs €390 and fails the stress case.
The €525 shared schedule meets both scenarios and every deadline. These are
assumed energy charges, not observed market savings. [Read the study](docs/sphinx/source/batch_flexibility.rst)
for dated news context, assumptions, sensitivity and retained solver outcomes.

## Main capabilities

| Capability | Evidence and current implementation |
|---|---|
| Fixed-array tilt and azimuth | AC power, irradiance, weather, location and known capacities; bounded physical least squares |
| Tracker geometry | Known axis and backtracking mode, with low-sun coverage; differential evolution for GCR and rotation limit |
| IV reference parameters | Measured IV sweeps at known effective irradiance and cell temperature; De Soto single-diode fitting through pvlib |
| Operational IV reconstruction | Confirmed MPP voltage/current over informative conditions; selected parameters fitted while others remain fixed |
| Uniform string topology | Array DC voltage/current and known module physics at MPPT; integer candidate enumeration |
| Effective inverter and thermal curves | Synchronized converter input/output or independently available AC and thermal evidence; explicit coverage checks |
| Coupled configuration selection | Forward templates, one-hot choices and inventory equalities; common QUBO/Ising encodings |
| Solver benchmarking | Exact QUBO and native feasible enumeration, simulated annealing, and ballistic simulated bifurcation |
| Industrial batch flexibility | Fixed work and release/deadline windows, shared-scenario grid ceilings, native MILP and conservative QUBO; explicit rebound/feasibility checks |
| Battery availability portfolios | Duration, SOC, SOH, export headroom and reserves; native MILP, cost-cover QUBO, independent feasibility and agent-led sensitivity |
| Local evidence studies | Idempotent SQLite ingestion, late corrections, immutable snapshots and structured result records |

**AC power alone cannot uniquely reveal full IV curves, exact equipment counts or
unrestricted tracker settings.** Model-derived equipment curves are conditional
field estimates, not manufacturer-certified specifications. The
[use-case register](https://julianascencio.github.io/enerqit/use_cases.html)
sets out the evidence and limits for each application.

### What “quantum-inspired” means here

| Approach | Execution in EnerQit | Current status |
|---|---|---|
| Classical optimization | CPU | Physical fitting, exact enumeration and simulated annealing |
| Quantum-inspired optimization | CPU | NumPy ballistic simulated-bifurcation reference solver |
| Quantum-circuit simulation | CPU | Small educational QAOA statevector example |
| Quantum hardware execution | Not implemented | Local dimod and Qiskit model export adapters are available |

Quantum-inspired algorithms run on ordinary computers. Exporting a model to a
quantum SDK does not execute it on physical qubits. **No quantum advantage or
superiority over classical methods is claimed**; exact enumeration is fastest on
the supplied small [reference benchmark](https://julianascencio.github.io/enerqit/benchmarking.html).
Read the [quantum guide](https://julianascencio.github.io/enerqit/quantum.html)
for the encoding conventions, limitations and future hardware research path.

## Repository map

| Path | Purpose |
|---|---|
| `enerqit/` | Physical models, inverse estimators, QUBO encodings and evidence utilities |
| `enerqit/solar/` | Public entry point for the initial solar application |
| `enerqit/solvers/` | Classical baselines, simulated bifurcation and optional quantum exports |
| `docs/examples/` | Executable gallery examples |
| `docs/notebooks/` | Introductory inverse-study notebook |
| `docs/sphinx/source/` | User guide, gallery configuration, API, research and contributor documentation |
| `tests/` | Recovery, invalid-data, identifiability, encoding and audit checks |
| `benchmarks/` | Reproducible runner and recorded reference results |
| `paper/` | Methods note and primary references |
| `validation/` | Recorded validation evidence and environment details |
| `ci/` and `.github/workflows/` | Quality checks, example runner and documentation deployment |

## Documentation

Read the published site at **https://julianascencio.github.io/enerqit/**.
The Sphinx documentation uses the PyData theme and executes the examples during
the build, following OrbitalPV's documentation format.

```bash
python -m pip install -e ".[docs]"
python -m pip install -r requirements/agent-study.txt
make docs
```

Without `make`, run the equivalent command from the repository root:

```bash
python -m sphinx -W --keep-going -b html docs/sphinx/source docs/_build/html
```

Open `docs/_build/html/index.html` to review the site. To save all example figures
without building documentation:

```bash
python ci/run_examples.py --output results/examples
```

## Development and reproducibility

```bash
python -m pip install -e ".[dev,docs,examples,quantum]"
python -m pip install -r requirements/agent-study.txt
python -m ruff check .
python -m pytest --cov=enerqit --cov-report=term-missing
make docs
python -m build
```

`uv.lock` records a dependency solution. To use it, run
`uv sync --extra dev --extra docs --extra examples --extra quantum`.
Synthetic seeds are explicit; elapsed times depend on the host. The recorded
results do not establish real-plant performance or a large-scale speedup.
Follow [CONTRIBUTING.md](CONTRIBUTING.md) for scientific and documentation changes.

## Research and roadmap

The [methods note](paper/README.md) and
[research library](https://julianascencio.github.io/enerqit/research/index.html)
describe the current evidence base: pvlib forward physics, De Soto parameter
translation, simulated bifurcation, and QUBO/Ising model conventions.

[ROADMAP.md](ROADMAP.md) tracks held-out field validation, stronger classical
baselines and future wind, intertemporal storage, discrete grid expansion and market
applications. Synthetic single-interval DC grid screening is implemented; those
additional capabilities remain planned. The initial solar application grew
from the earlier QuantumPV work.

## Creator and license

Created by **[ASVA Consulting](https://asvaconsulting.com)**.
Contact: **[contacto@asvaconsulting.com](mailto:contacto@asvaconsulting.com)**.

EnerQit is released under the [MIT license](LICENSE). See [NOTICE](NOTICE) for
attribution; dependencies retain their own licenses. EnerQit uses pvlib for
forward PV physics and is independent of, and not endorsed by, pvlib.

## Preventive outage security

[Runnable example](docs/examples/plot_preventive_security.py) and [study](docs/sphinx/source/preventive_security.rst) compare base DC, a 70% rating margin, and preventive dispatch under explicit line outages. All inputs are synthetic. Run `python -m enerqit.contingency_study` after installing `requirements/agent-study.txt`.

## Renewable firming

[Runnable cyclic storage-sizing example](docs/examples/plot_renewable_firming.py) compares equal-energy solar and complementary/coincident profiles with physical energy accounting. [Model and limits](docs/sphinx/source/renewable_firming.rst). Run `python -m enerqit.firming_study` after installing the pinned agent requirements. All numerical inputs are synthetic.

## Energy application validation lab

Run larger matched-budget solver comparisons, sparse chronological storage sizing,
held-out historical profile replay, boundary-aware block decomposition and measured
scripted/registered-agent workflow comparisons:

```bash
python -m enerqit.validation_study --agent --output results/validation-lab
```

[Protocol, data download and limits](docs/sphinx/source/validation_lab.rst).
The offline default is synthetic; the explicit OPSD path uses 2018 design data and
2019 held-out national aggregate profiles. No raw third-party data are bundled.
Costs and calendar degradation are declared assumptions, and all execution is
classical CPU work. No quantum advantage or plant-level validation is claimed.

## Probabilistic capacity adequacy

[Runnable example](docs/examples/plot_adequacy_risk.py) compares nameplate, mean-capacity and exact probability-weighted risk, with matched-marginal common-outage sensitivity. [Study](docs/sphinx/source/adequacy_risk.rst). Run `python -m enerqit.adequacy_study`. All numeric inputs and fees are synthetic; four-hour metrics are not annual forecasts.

Probability-robust reserve procurement: [method](docs/sphinx/source/probability_ambiguity.rst), [runnable example](docs/examples/plot_probability_ambiguity.py).

[Energy-limited reserve example](docs/examples/plot_reserve_depletion.py) and [method](docs/sphinx/source/reserve_depletion.rst).

[Shared export coordination](docs/examples/plot_shared_export.py): runnable agent-led co-located resource study.

[Curtailment recovery ledger](docs/examples/plot_curtailment_recovery.py): runnable agent-led battery accounting example.

[Ramp deliverability](docs/sphinx/source/ramp_deliverability.rst): [offline agent example](docs/examples/plot_ramp_deliverability.py).

[Temporal renewable procurement](docs/sphinx/source/hourly_matching.rst): [runnable agent example](docs/examples/plot_hourly_matching.py).

Battery charging headroom and discharge readiness: [guide](docs/sphinx/source/storage_headroom.rst),
[offline agent example](docs/examples/plot_storage_headroom.py).

[Reservoir water allocation example](docs/examples/plot_reservoir_water_budget.py)
uses the existing engineer and a physically audited constant-head LP.

[Terminal water-value example](docs/examples/plot_terminal_water_value.py)
extends reservoir dispatch with explicit continuation-value accounting.

[Continuous-ramp energy audit](docs/examples/plot_continuous_ramp_energy.py): exact shortage accounting between instantaneous boundaries.

[Reserve recharge planning](docs/examples/plot_reserve_recharge.py): constrained recovery between service windows.

[Standby reserve readiness](docs/examples/plot_standby_reserve.py): loss-aware initial-energy screening with the existing QML Engineer.

[Complete-path reserve readiness](docs/examples/plot_path_reserve.py) compares finite service guarantees with hourly worst-case bounds.

Firm-duration screening: [offline agent example](docs/examples/plot_firm_duration.py).

Firm-duration extension: one common commitment across declared finite scenarios; no guarantee for unlisted conditions.

Firm-duration numerical validation now covers tiny service withdrawals against large inventories with exact terminal obligations.

[Signed recharge prices](docs/examples/plot_signed_recharge.py): explicit purchase credits and terminal bounds.

[Common recharge commitments](docs/examples/plot_common_recharge.py): one schedule before the service path is known.

[Auxiliary-aware recharge](docs/examples/plot_auxiliary_recharge.py) includes DC consumption in minimum-cost service preparation.

[Shared import recharge](docs/examples/plot_shared_import.py): coordinate batteries under a gross import limit.

[Standing-loss recharge](docs/examples/plot_standing_loss_recharge.py): continuous-loss physics can change the cheapest feasible import window.

[Loss-aware common recharge](docs/examples/plot_common_loss_recharge.py): one charging commitment across service alternatives, with continuous losses and auxiliaries.

[Loss-aware shared import](docs/examples/plot_shared_loss_recharge.py): allocate scarce charging capacity among batteries with different losses.

[Auxiliary scenario recharge](docs/examples/plot_auxiliary_paths.py): protect against depletion and overflow under alternative DC auxiliary profiles.

Finite retention scenarios: [offline gallery](docs/examples/plot_loss_paths.py); research and validation in `research/loss-paths-20261215.md`.

Discrete charging steps: `enerqit.common_recharge`, `docs/examples/plot_charge_steps.py`, research in `research/charge-steps-20261216.md`.

Continuous battery inventory: `enerqit.ramp_inventory.audit_ramp_inventory`, `docs/examples/plot_ramp_inventory.py`; run `python -m enerqit.ramp_inventory_study`. Synthetic evidence in `research/ramp-inventory-20261217.md`.

Directional AC ramps: `enerqit.ac_ramp.audit_ac_ramp`; run `python -m enerqit.ac_ramp_study`. See `docs/examples/plot_ac_ramp.py` and `research/ac-ramp-20261218.md`.

Efficiency uncertainty: `python -m enerqit.efficiency_box_study`; gallery `docs/examples/plot_efficiency_box.py`, evidence `research/efficiency-box-20261219.md`. Classical envelope audit, no quantum advantage claim.

Initial-energy uncertainty: `python -m enerqit.initial_energy_study`; gallery `docs/examples/plot_initial_energy.py`, evidence `research/initial-energy-20261220.md`. Synthetic joint-box audit, no quantum advantage claim.

Capacity/SOC readiness: `python -m enerqit.capacity_soc_study`; [offline gallery](docs/examples/plot_capacity_soc.py), evidence `research/capacity-soc-20261221.md`. Coupled usable-capacity/SOC audit with synthetic validation; no quantum execution.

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

See the [interval-valued measurement study](docs/examples/plot_charge_sample_bands.py) for rate-consistent charging-cap bounds.
