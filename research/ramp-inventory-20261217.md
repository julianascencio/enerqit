# 17 December 2026: continuous battery inventory audit

## Checkpoint and candidate comparison

Resumed published PR28 head 0c4471d8923594c2dd555166732a31736a1ed078;
main remains 9095476eb730e580103bca0a85f8a8b267c5f6fc and energy-agents remains
93aca7194007fde19afef86ab2a8c6f9b76568c4. Reused the verified unchanged generic
role, 13 skills, safeguards and registered callback contract. Current company
state has no active EnerQit editing lease or authorized integration claim.
No new intake, schedule or duplicate PR. No EDI connector is reused; prior
capability inspection f4751cccf55ce444e965657841b8e10d517d6436 remains applicable.

Fresh 72-hour searches covered PV/wind/storage/hydro/grids/flexibility and
markets, industrial/data-center power. No new calibrated dispatch data obtained.

| Candidate | Publication versus event | Impact and evidence | Tractability, novelty, decision |
|---|---|---|---|
| [Fraunhofer OpenAIFlex](https://www.fit.fraunhofer.de/en/press/26-12-16_New-European-initiative-to-develop-open-source-AI-for-integrating-flexibility-into-power-grids-from-Europe-to-South-America.html) | Primary announcement 16 Dec; project starts September 2026 | Distribution flexibility decision support; no asset observations supplied | Selected fresh context for independent battery trajectory validation. No integration with this project is claimed |
| [Kearney data-center buildability](https://www.kearney.com/industry/consumer-retail/article/from-demand-to-buildability) | Primary commentary 16 Dec; cited forecasts are not new observations | High power/grid/industrial demand relevance; site feasibility needs local evidence | Lower tractability for calibrated new EnerQit method; retain site/grid data gap |
| [NIB Danish battery financing](https://www.nib.int/news/nib-finances-battery-energy-storage-systems-in-denmark) | 14 Dec release; 11 Dec loan record, verified in previous partition | Storage investment relevance, no controller data | Reuse unchanged context only; existing recharge examples cover investment scenario questions |
| Continuous-response backlog | Retained 16 Dec, one day old | Endpoint validation can miss interior inventory limits | Selected engineering partition: reusable physical audit with exact extrema and independent numerical references |

Only short authored summaries and links retained. No full articles, licensed
observations or source bodies copied. Source-response hashes unavailable/null;
fixture and result hashes retained. News is not numerical calibration.

## Decision and method

A storage engineer asks whether a proposed instantaneous net DC power trajectory
respects usable energy bounds for the entire horizon before offering flexibility.
Horizon has n elapsed UTC intervals and n+1 signed boundary MW samples. Positive
means injection. Linear interpolation and interval-constant loss are explicit
assumptions; hourly means and raw AC setpoints are invalid substitutes. Conversion,
auxiliaries and sign-dependent efficiency must be handled upstream, splitting
intervals if needed. Usable capacity/initial energy exclude inaccessible reserve R.

ODE: dE/dt=u0+b*t-k*(E+R). Analytic propagation uses stable exponential/series
terms near k=0. Its derivative v obeys v'=b-k*v, so v is monotone or constant;
there is at most one interior E extremum per interval. Evaluate both endpoints
and bracketed interior stationary point. No mesh can hide the extrema under
these assumptions. Reports extrema and local times, violations, endpoint-only
ablation and runtime. Inputs bounded to 4096 intervals, finite magnitudes,
positive durations and k*h<=50. O(n) storage/work, at most one scalar root each.
Feasibility threshold is 1e-8 DC MWh; not a formal numerical-error certificate.

This extends the existing shortage/spill power ramp audit to battery inventory.
It does not change piecewise-constant recharge optimizers or their feasible sets.
No dispatch/clipping/automatic repair. Negative inventory is an extrapolation
showing the request fails. Once E+R becomes negative, mathematical standing loss
changes sign; subsequent values are not physical recovery and must not be used
to claim loss improves operation. Thermal/current/control limits are not modeled.

## Actual results and agent integration

MIT synthetic assumptions: one hour from 17 Dec 00:00 UTC, capacity 1 DC MWh,
initial 0.1 MWh, net endpoints [-1,+1] MW, zero loss/reserve. E(t)=0.1-t+t^2:
endpoints 0.1 MWh pass the baseline; interior minimum -0.15 MWh at 0.5 h fails.
Mirrored initial 0.9 and [+1,-1] gives maximum 1.15, also missed by endpoints.
Amplitude 0.4 MW or duration 0.4 h just touches the lower bound. Amplitude 2 MW
or duration 2 h gives 0.4 MWh floor violation. Retention sensitivity is diagnostic
only once inventory is unphysical. No empirical probabilities or confidence bands.

The business consequence is to reassess an apparently feasible commitment before
accepting it. No price, penalty, expected revenue or realized savings is estimated.
Classical analytic propagation/root finding suffices; no quantum-inspired, hybrid,
circuit simulation or QPU execution. No forced quantum baseline or advantage claim.

Existing generic QML Engineer executes four registered tools plus finish using
scripted planning, not an LLM. No new role/adapter or energy-agents PR required.
Recorded trace, fixture SHA256, environment versions, four deterministic test
seeds and installed-agent commit are in benchmarks/results/ramp-inventory-20261217.json.
Scaling covers 1/64/4096 zero-forcing intervals, single timings; not worst-case
root-finding timings or a general speed claim. Main case has no stochastic inputs.

## Validation and outstanding work

Hand quadratics check floor/overflow and touching boundaries. Independent DOP853
ODE integration with event detection checks extrema and endpoints across four
seeds, six loss scales, unequal durations and reserve. Tests cover zero forcing,
constant forcing, loss limit, zero capacity, 4096 intervals and malformed inputs.
This is independent mathematical/numerical reference evidence, not independent
human scientific approval. Tests/docs/build evidence in validation record.

Install `pip install -e '.[dev,docs]' -r requirements/agent-study.txt` then run
`python -m enerqit.ramp_inventory_study` and
`MPLBACKEND=Agg python docs/examples/plot_ramp_inventory.py`.
Dependency installation needs network; ordinary runs are offline/key-free.

Complete only linear-DC continuous inventory partition. Retain nonlinear control,
thermal/current limits, measured calibration, arbitrary efficiency/reserve
uncertainty, adaptive policies, net connection/internal sharing, commercial
accreditation and independent review. Previous unresolved primary-source retrieval
gaps remain in their ledger entries. Next acquire high-rate DC boundary measurements
and compare interpolation/retention with actual controller response. No implied
field readiness. Publication checkpoint is exact SHA/CI in provider result;
local completion does not mean merged main or deployed documentation. No merge
without current authorized integration claim and all exact-head evidence gates.
