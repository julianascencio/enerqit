# 10 December 2026 — recharge timing with continuous standing losses

## Checkpoint and changed evidence

Resumed the last available verified 8 December source/code checkpoint. There is no 9 December artifact in current main; no assumption of completed work for that date. Main is now `9095476eb730e580103bca0a85f8a8b267c5f6fc`, including merged PRs 23–27. No open EnerQit PR existed at selection. Previous candidates and scientific reviews remain historical evidence; changed main and the unresolved proportional-loss recharge partition were inspected. Isolated branch: `feat/standing-loss-recharge-20261210`. Numerical work remains in EnerQit.

Read current energy-agents role, 13 skills, study runner and safeguards at `93aca7194007fde19afef86ab2a8c6f9b76568c4`. The quantum_ml implementation/contract/docs have no diff from prior pinned `02130676bf97949840b9bb716457cf6686b097bc`; other role work changed main. Updated the optional pinned dependency and actually executed the same role's registered-study runner. No new role, adapter, LLM or energy-agents PR needed.

Inspected EDI at `f4751cccf55ce444e965657841b8e10d517d6436`, its tree and `docs/kazakhstan-hybrid-dispatch.md`. The change since the old EDI checkpoint is runner configuration. Its renewable-only greedy hybrid dispatch has no grid-import optimization or measured standing-loss calibration. No connector is used and no provider data are copied. The separate common-recharge and shared-import models are not extended implicitly.

## Candidate comparison

Searched 7–10 December (72 hours), then 3–10 December (seven days), covering PV, wind, BESS, hydro, grids, flexibility, power markets, industrial and data-center demand. Dates below are publication versus event/observation dates, not search-engine crawl dates. Scores are engineering judgments, not quantitative investment rankings.

| Candidate / primary evidence | Publication / event or data date | Impact / technical importance | Evidence / tractability | Repository novelty / decision |
|---|---|---|---|---|
| [Ofgem LDES approvals](https://www.ofgem.gov.uk/press-release/ofgem-gives-green-light-first-wave-long-duration-electricity-storage-projects) | 4 Dec / 4 Dec 2026, six days old | High: storage service readiness and renewable integration | Confirmed conditional approvals; no operating loss parameters. Exact bounded model extension is tractable | **Selected backlog:** proportional losses during recharge were explicitly unresolved in `aux_recharge_20261202`. Distinct from merged no-recharge firm-power screening |
| [SECI 24,000 MWh peak-supply tender](https://www.seci.co.in/tender-details/Y2J2) | 7 Dec / tender published 7 Dec; pre-bid notice 8 Dec | High: solar/BESS delivery obligations | Primary tender identity/dates verified; full contractual and time-series calibration beyond this run | energy-agents current main already implements a monthly shortfall audit. Avoid duplicating it or pretending a new battery model validates contract compliance |
| [RWE Thor installation completion](https://www.rwe.com/en/press/rwe-offshore-wind-gmbh/2026-12-07-thor-all-turbines-installed-at-denmarks-largest-offshore-wind-farm/) | 7 Dec / last turbine installed 6 Dec; full operation expected spring 2027 | High asset scale; commissioning/availability relevance | Primary operator announcement; no turbine-level production/failure series | Defer availability forecasting until licensed time-series evidence; no commissioned-all-turbines claim |
| [EIA summer generation and demand](https://www.eia.gov/todayinenergy/detail.php?id=68564) | 3 Dec / June–September 2026 observations; 2027 projections distinct | High: cooling, industrial/DC load and renewable integration | Primary national aggregates; insufficient site/hourly inputs for calibrated optimization | Defer a regional demand study; existing adequacy/firming capabilities already cover illustrative aggregate cases |
| [Mercury Computing flexibility report](https://www.latitudemedia.com/news/mercury-computing-is-bringing-data-center-flexibility-straight-to-utilities/) | 8 Dec / funding announcement reported 8 Dec | Potentially high grid/flexibility business impact | Secondary discovery only; utility operating envelopes and workload/SLA data not verified | Research candidate retained; not calibration or basis for a manufactured revenue case |

No newly discovered story had stronger usable operational evidence than this documented gap. The selected source is deliberately old by six days; December 7–8 repetitions of Ofgem coverage are not new events. No full article or paper redistributed. Source HTTP bytes were not acquired; response hashes remain null, rather than invented. Packaged authored inputs and actual results are hashed separately.

## Solvable question and implementation

Affected user: storage operator/developer screening permitted import timing before committing a service. Decision: choose constant AC charging MW in declared windows to minimize purchase expense while delivering known service, preserving all usable DC inventory bounds and terminal obligation. Fixture horizon: 50 consecutive UTC hours, two one-hour charge opportunities separated by 47 hours, then one-hour 1 MW service. KPI: minimum feasible EUR and zero lower/upper/terminal violation within numerical tolerance. Objective excludes service revenue, salvage, taxes, fees and degradation.

Extend `plan_recharge` with optional continuous `loss_rate_per_hour` and inaccessible `reserved_dc_mwh`. Shared standby coefficient helper computes exp(-kh) and -expm1(-kh)/k, with h at k=0. LP state equations account for losses of initial energy, incoming charge and reserved physical energy; fixed DC auxiliaries remain separate. Within each constant-forcing interval the state is monotone, so endpoints enforce continuous capacity. Independent replay is a consistency audit; it shares physics. Independent tests use matrix exponentials, feasible-vertex enumeration and solve_ivp instead of production coefficients or the LP. All zero-loss legacy behavior is retained. Invalid terminal bounds now raise even if discharge power is infeasible, preserving full validation.

[PyPSA's storage balance](https://docs.pypsa.org/latest/user-guide/optimization/storage/) is a related accounting reference, not our continuous-input derivation. [SciPy linprog](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) documents HiGHS. Convex continuous optimization has a direct classical solution; no QUBO, classical SA, quantum-inspired solver, circuit simulation or QPU is used. There is no quantum comparison result to invent.

## Results and business interpretation

All quantities below are from the synthetic MIT fixture, not an actual approved project. A deliberately high 0.01/hour decay rate is a sensitivity stress input, not a representative battery estimate.

- Loss-unaware schedule: EUR43.209877; requested state under full physics falls to **-0.428270 DC MWh**. It is infeasible, not a valid cheaper policy or measured AC shortfall.
- Feasible early-only recharge: 2.015205 AC MWh, EUR70.532182.
- Optimized timing: 1.246976 AC MWh bought late, EUR62.348776; standing loss 0.011167 DC MWh; exact terminal obligation met to tolerance.
- Analytic two-window optimum: EUR62.348776; absolute LP gap about 2.1e-14 EUR. Twelve independent seeded small LPs additionally compare against exhaustive vertex references and numerical ODE integration.
- Feasible timing expense reduction: EUR8.183407 (11.60%) under these assumptions. This is not realized savings. The apparent benefit of ignoring losses is invalid.
- Rate crossover log(50/35)/48 = 0.007431/hour. Rate, auxiliary draw, reserved energy, late price and late import-limit ablations are recorded. They are sensitivity, not probabilistic uncertainty coverage.
- One local 8760-interval run: 17521 variables and ~0.164 s construction+solve+audit. Single-machine timing, no speedup claim; sparse assembly/storage is linear, solver time need not be.

Run `python -m enerqit.loss_recharge_study` and `MPLBACKEND=Agg python docs/examples/plot_standing_loss_recharge.py` after installing the project extras and pinned agent requirement. Result JSON records package versions, test seeds, input SHA256, current agent VCS install and five completed trace actions. Scripted completion is not independent scientific review or evidence of live-model performance.

## Remaining partitions and publication

Retain unprocessed: calibrated losses/auxiliaries, thermal/ramp/current constraints, degradation, hydro head, operator-approved import rights, tariffs and uncertainty. Common-path/shared-import loss coupling is also unprocessed. No bids, trades, contacts, equipment operations, spending or deployment. The model can resolve optimal timing for its declared deterministic energy equations; prospective asset validation and contract accreditation require real evidence.

Local validation details: `validation/loss-recharge-20261210.md`. The code/source partition is complete locally; publication and exact-head CI are recorded separately in the normal PR and provider result. Failed or unpublished work must remain eligible for retry; no future field-validation checkpoint is advanced. No current integration claim or independent approval was found at preparation, so merge is not authorized by green tests alone.
