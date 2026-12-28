# 13 December 2026 — shared import with heterogeneous losses

Resume PR28 at `515a447c490dae5497e3d047d491cebfb506cd28`; unchanged main
`9095476eb730e580103bca0a85f8a8b267c5f6fc`, unchanged energy-agents main
`93aca7194007fde19afef86ab2a8c6f9b76568c4`. Reuse the verified generic role,
13 skills and safeguards; the same registered four-tool runner actually executes
this study. No active EnerQit worker/integration claim appeared in company state.
No connector reuse: retain prior EDI inspection at
`f4751cccf55ce444e965657841b8e10d517d6436`. No energy-agents PR needed.

## Candidate comparison

Fresh 72-hour searches covered PV/wind/storage/hydro/grids, flexibility, markets,
industrial and data-center power. No stronger calibrated new case was found.
Reuse unchanged 12 December source assessments; do not rebrand old news as new.

| Candidate | Publication/event distinction | Impact/relevance | Data, tractability and novelty decision |
|---|---|---|---|
| [ERCOT operational notices](https://www.ercot.com/services/comm/mkt_notices/notices) | New 11–12 Dec notices and subsequent cancellation entries, reviewed 13 Dec; displayed times are source-local, not asserted UTC | High grid-security relevance | Primary operator page; no topology/contingency/asset data. Cannot reconstruct security actions. Retain acquisition gap |
| [ERCOT weather-zone loads](https://www.ercot.com/content/cdr/html/actual_loads_of_weather_zones.html) | Dynamic display for operating day 12 Dec; retrieved page ended 20:20, search index showed a later snapshot | Observed aggregate demand relevant to forecasting | Primary but incomplete dynamic snapshot and hour-ending conventions require reconciliation. No customer import rights or asset calibration; do not mix vintages or redistribute a purported complete day |
| NESO connection announcement, prior verified source | Published/event announcement 10 Dec, unchanged verified checkpoint | Renewables/grid access matters commercially | Existing network work overlaps; no operational rights or storage parameters. Reuse earlier assessment, not fresh calibration |
| Shared-import loss coupling | Explicit backlog from 10 Dec, three days old | Direct physical feasibility and purchase expense decision | Selected: independently testable missing coupling, compatible continuation of PR28, no duplicate PR |

## Method and evidence

A portfolio engineer chooses charging for simultaneous known obligations subject
to one gross import cap. Add per-asset continuous loss rates, DC auxiliary profiles
and inaccessible physical reserve to `plan_shared_import`. Reuse the exact standby
transition and input contract from `plan_recharge`; defaults preserve legacy
behavior. Constant-input states are monotone, so endpoint bounds enforce continuous
inventory bounds. Every asset is replayed independently, with charging/cap/cost
audits. Export does not offset charging; no internal transfers are represented.
Outputs add asset-by-boundary usable energy and total purchased AC MWh.

Authored MIT synthetic fixture: three one-hour intervals beginning
2026-12-13T00:00Z, two batteries delivering 1 AC MW in the final interval, empty
initial state, 3 usable DC MWh each, unit efficiencies, rates 0.1/0.01 per hour.
Rates are deliberate stress assumptions, not typical batteries. Price 1 EUR/MWh,
shared caps [3,1,0] MW, zero auxiliary/reserve in the example; tests independently
exercise auxiliaries/reserve and nonunit efficiencies. News does not calibrate it.

Terminal constraints simplify to q_early*exp(-2k)+q_late*exp(-k)>=1. The marginal
purchase reduction per late MW is exp(k)-1; allocate the scarce late MW to the
higher-loss battery first. Capacity is slack. Analytical expense is EUR2.13643318,
versus feasible early-only EUR2.24160410. Independent optimal schedules cost
EUR2.11522109 but violate gross import by 1.11522109 MW. No realized saving,
revenue, quantum advantage or field performance is claimed. Classical LP suffices;
quantum-inspired, hybrid/circuit and QPU execution are not performed.

Eight seeded independent matrix-exponential calculations derive the exact
minimum charge and shared feasibility threshold for nonuniform two-interval
instances. Continuous ODE integration checks each inventory inside intervals.
Additional tests cover invalid physics, explicit None/default compatibility,
actual agent invocation and the analytic heterogeneous-allocation optimum.
Sensitivity varies the late cap; scaling uses 2/8/32 assets, three intervals each,
including independent baseline solves and audits. Single local timings are not
hardware-independent speed claims; the 4096-entry upper bound is not benchmarked.

## Checkpoint and limits

Advance only shared-import loss/auxiliary coupling after local validation and
publication, with exact head/CI evidence separately in PR/provider result. Retain
field calibration, net connection flows/internal sharing, uncertain auxiliaries,
adaptive information sets, thermal/ramp/current constraints, hydro-head modeling,
commercial accreditation and independent review. Next obtain verified gross import
rights, meter boundaries, measured losses and simultaneous service obligations.
All numerical data are authored MIT; primary articles/data are not copied. Raw
source-response hashes unavailable and recorded null, distinct from fixture hashes.
AI-generated implementation/tests/docs require independent scientific review.
