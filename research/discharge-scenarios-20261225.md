# Paired discharge scenarios — 25 December 2026

Resume PR28 9304a90a98af17dd54f86cf5e35e1ce7a8ba0f62; main unchanged
9095476eb730e580103bca0a85f8a8b267c5f6fc. Generic energy-agents role/13 skills
and registered tools unchanged at 93aca7194007fde19afef86ab2a8c6f9b76568c4.
No active editing mission or integration claim found. EDI capability checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate comparison and freshness

Fresh 72-hour searches covered PV/wind/storage/hydro/grids/flexibility, markets,
industrial and data-center electricity. Seven-day context used when no stronger
calibrated new case was established. Search timestamps are not publication dates.

| Candidate | Date/evidence | Impact, tractability, novelty and decision |
|---|---|---|
| JLL Cappeln battery announcement | Primary 21 December, four days old; transaction closed by announcement, exact closing date unstated | Separate power/energy ratings motivate scenario design screening. Selected backlog extension, not a new event; no project calibration. |
| Kazakhstan renewable flexibility | Secondary 24 December coverage; ministry/legal details not independently verified | PV/wind/grid/storage investment relevance but no traces or verified constraints; defer. |
| Data-center demand projections | Secondary 24 December coverage of 23 December seminar | Material industrial/grid demand, but forecasts are not facility observations; defer calibration. |
| IEA Renewables 2026 | Primary page says 6 November, 49 days old, despite search freshness label | Broad PV/wind/hydro/flexibility context; reuse background, not news or new model inputs. |
| Foresight Christmas flexibility commentary | Source surfaced within previous week; exact article publication day not established | Useful demand/duration context, but no licensed joint battery test data established; defer numerical reuse. |

Sources (no copied article bodies; response hashes unavailable):
- https://www.jll.com/en-uk/newsroom/axpo-acquires-99-mw-ready-to-build-cappeln-battery-storage-project
- https://energynews.pro/kazakhstan-lines-up-114-renewable-projects-but-faces-grid-flexibility-hurdle
- https://vietnamnet.vn/en/ai-boom-could-push-global-data-center-power-demand-to-950-twh-by-2030-2588035.html
- https://www.iea.org/reports/renewables-2026 (CC BY 4.0; only context used)
- https://www.foresight.group/news-insights/insights/2026/keeping-the-christmas-lights-on/

## Bounded contribution

Advance the one-day-old uncertainty gap from the output-limit study. A designer
scores a common fixed AC service request against finite joint inventory, efficiency,
loss, auxiliary, reserve and cap trajectories. KPI: maximum total unserved AC MWh
and the complete attaining scenario. This differs from continuous inventory
retention auditing: it scores clipped service with per-scenario latched exhaustion.
It neither optimizes a dispatch nor guarantees unsampled uncertainty.

DischargeScenario and audit_discharge_scenarios reuse discharge_survival. Inputs
are consecutive elapsed UTC hours; powers AC/DC MW as named, inventories DC MWh,
loss rates 1/hour and dimensionless efficiency. 1..64 scenarios, at most 16384
scenario-interval pairs. Core physical bounds apply. No cross-row or cross-time
mixing; ties choose the first input row. O(S*N) time and returned storage. No
probabilities, expected unserved energy, adaptive policy, recharge or restart.

Synthetic MIT fixture at UTC 2026-12-25T00:00:00Z requests 1 AC MW for one hour.
Joint (initial DC MWh, output AC MW cap) rows (1,1), (.5,1), (2,.4), unit efficiency,
zero losses and auxiliaries, deliver 1/.5/.4 AC MWh. Shortfalls 0/.5/.6 MWh;
worst row index2. Low-energy row exhausts at .5 hours; low-power row retains1.6DCMWh.
Removing worst row reduces worst shortfall to .5; removing either other row leaves
.6. Nominal-only baseline misses both risks. Do not interpret sensitivity as a
confidence interval. Procurement implication: more MWh alone cannot fix low MW.
No capex optimum, tariff, realized savings or revenue estimate.

Eight seeded independent cumulative-energy references test multi-interval,
multiple-scenario lossless balances and efficiency. Existing core event-ODE tests
cover nonzero loss/reserve/auxiliary inputs. No optimization optimality-gap claim.
Single 1/16/64-row timing samples are recorded in benchmark JSON; not speedup
or worst-case guarantees. Classical physical enumeration suffices; no
quantum-inspired, hybrid, circuit or QPU execution.

Existing QML Engineer executes four registered tools plus finish in scripted mode;
installed commit recorded. No adapter or energy-agents PR needed. Runnable command:
python -m enerqit.discharge_scenarios_study; gallery docs/examples/plot_discharge_scenarios.py.
Install .[dev,docs] plus requirements/agent-study.txt; execution is offline.

Retain measured joint calibration, unsampled continuum, current/thermal dynamics,
changing capacity, adaptive policies, recharge/restart, commercial accreditation
and independent review. AI-authored reference tests are not independent review.
Only finite paired-scenario accounting advances. Failed/unpublished work stays for retry.
