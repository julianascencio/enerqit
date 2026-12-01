# Selection and resumed checkpoint — 29 November 2026

Reviewed 29 November 2026 (Atlantic/Canary); data intervals use UTC.
Main remains `054a128d81f88b6a7893cdd5e6cab05d33c4bc47`.
Agent main remains `142e941b879f746a3187fadb040640e1cd5f5726`.
EDI main remains `0f3c90cbb13b8ecc72f5d6c6b44beb319a7d4aaf`.
Existing role, 13 skills, safeguards and registered-study runner were inspected;
no role/tool extension is needed. Numerical methods remain in EnerQit.

## Changes versus the last checkpoint

PR18 water value and PR19 ramp accounting are already on main. PR20 recharge is
still open at `ad4578a18068a10b7f5f91284c6d21ded548f642`; no edits to that shared
branch. Its work is neither duplicated nor assumed merged. This contribution is
independent of PR20 and extends the explicit no-standby limitation of the
21 November activation-envelope work (eight days old).

New primary evidence: NESO published the 28 November NETS status report, after
the prior 27 November checkpoint. It describes status and forecasts, NOT an
observed battery service trajectory. No chart values calibrate this example.
Previously verified NVE and Scatec candidates remain alternatives; the indexed
publication dates were checked, not reinterpreted as new events. Searches covered
PV, wind, storage, hydro, grid flexibility, electricity markets, industry and data
centres. No newly verified plant-level loss observations were found.

## Candidate comparison

Scores are engineering judgment (1 low, 5 high), not measured market rankings.
Impact, technical importance, evidence, tractability, repository novelty and
optimization relevance are listed separately. News alone is not calibration.

| Candidate, primary source and timing | Impact | Technical | Evidence | Tractable | Novel here | Optimization | Decision |
|---|---:|---:|---:|---:|---:|---:|---|
| [NESO NETS](https://www.neso.energy/document/390851/download), published 28 Nov; same-day status, next-24h risk forecast and longer wind/solar forecasts | 5 | 5 | 4 | 5 | 4 | 5 | Select existing standby-readiness gap with refreshed context; no blackout claim |
| [Scatec Lyra solar construction](https://www.scatec.com/en/investors/press-releases/), 26 Nov announcement of construction start, 126 MW | 4 | 3 | 3 | 3 | 2 | 3 | No new usable operational/contract data; matching already exists |
| [NVE week 47](https://www.nve.no/media/20570/2026_47_kraftsituasjonen.pdf), published 25 Nov, retrospective week 47 and week 48 outlook | 4 | 5 | 4 | 4 | 1 | 5 | Water-value work just completed; await distinct evidence |
| [IEA demand outlook](https://www.iea.org/news/global-electricity-demand-growth-set-to-accelerate-as-power-systems-adjust-to-recent-shocks), published 23 Jul, 2026–27 forecasts | 5 | 4 | 3 | 2 | 2 | 4 | Older backlog context (129 days), not current news; lacks site workloads/constraints |

## Solvable decision and limits

Operator: battery reserve engineer. Decision: minimum initial usable DC MWh to
commit before waiting and an uncertain service window. Target: track all
piecewise-constant AC requests in declared bounds while keeping physical inventory
above its inaccessible minimum and below total capacity, including an optional
terminal floor. Horizon: authored 11-hour scenario starting 29 November 00:00Z.
KPI: robust inventory feasibility and minimum required initial energy; compare
with the existing no-standby envelope and same-physics state LP. Economic metric:
additional earlier charging AC MWh times an assumed EUR/MWh purchase price.
Charging permission/time, preparation losses and commercial fees require a
separate model; this is not a revenue estimate or dispatch instruction.

Derivation: exact affine ODE transition plus backward robust preimages. Reference:
[PyPSA storage balances](https://docs.pypsa.org/latest/user-guide/optimization/storage/)
(last displayed update 2 Nov 2026, reviewed today); no claim of identical
within-interval discretization. Source articles/data are not redistributed.
Raw response bytes are unavailable from retrieval, recorded as a null source hash;
authored fixture bytes and installed agent revision are recorded in results.

EDI generation connector contracts were inspected at the recorded unchanged
commit. Generation observations (including instantaneous AEMO MW versus interval
average products) cannot identify plant DC auxiliaries, SOC reserve ownership or
standing losses. No connector or provider dataset is reused.

## Persistent next work / retry boundary

This local implementation is a proposed contribution, not merged or deployed.
PR20 remains a separate published checkpoint pending review/integration; do not
repeat it. Retain calibrated temperature-dependent loss, uncertain auxiliary
bounds, correlated service paths and coupled recharge/standby optimization as
unprocessed backlog. Source freshness next due on the next daily run; unchanged
role/EDI contracts can be reused by commit. Do not advance field-validation status
without authorized measurements. Publication/CI outcome belongs to the PR and
provider result; failed or unpublished changes remain retry work.
