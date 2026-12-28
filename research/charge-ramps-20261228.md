# Continuous charging ramps — 28 December 2026

Resume PR28 1c479b2983f394c2a914a826f1ac0517597e7bca. Main unchanged
9095476eb730e580103bca0a85f8a8b267c5f6fc; existing generic QML role,13 skills
and registered tools unchanged at93aca7194007fde19afef86ab2a8c6f9b76568c4.
No active editing mission or integration claim found. EDI capability checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate comparison

Fresh72-hour searches covered PV/wind/storage/hydro/grid flexibility, markets,
industrial and data-center electricity. Seven-day context used where new evidence
lacked calibration. Search crawl dates are not treated as publication dates.

| Candidate | Publication/event distinction | Impact, data, tractability and novelty decision |
|---|---|---|
| CEN restrictions | Primary24 December, four days old; actual implementation timing not established | Material charging-feasibility context. Selected unresolved continuous-ramp extension of yesterday's audit; no inferred cap values. |
| Citicore storage pairing | Secondary28 December, event details not independently verified | PV/storage investment relevance but no high-resolution traces/primary constraints established; defer. |
| AI computing power | Secondary28 December coverage | Data-center demand relevance but no usable facility electricity evidence; defer. |
| Agora flexibility | Primary28 May2026, seven months old | Useful timescale/ramping background; not current news or calibration. |
| IEA Renewables2026 | Search surfaced freshly, primary date previously verified6 November | Existing broad PV/wind/hydro background; unchanged, no new calibrated problem. |

Sources:
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://tribune.net.ph/story/267c3e76-aab4-4e00-9367-0cf6d5112568/element/0479b9bd-39fa-4ea6-932b-c4eeb165d86b
- https://finance.biggo.com/news/b67b3e70-95d8-4a6c-837f-1621102b71dc
- https://www.agora-energiewende.org/publications/everything-you-always-wanted-to-know-about-flexibility
- https://www.iea.org/reports/renewables-2026

Source response hashes unavailable; URLs/dates retained, no article bodies copied.
News motivates the study but does not supply numerical limits or observed ramps.

## Question and method

A storage designer evaluating a continuous linear charging request needs cap
excess diagnostics that interval means cannot provide. Yesterday's prescribed
constant-power audit does not integrate a varying request. audit_charge_ramps
accepts N+1 nonnegative AC MW endpoints for N consecutive elapsed UTC intervals,
reuses the restriction partition, interpolates the declared linear trajectory
and integrates its positive excess analytically. Entirely positive segments use
trapezoids; crossing segments use triangles. Overlapping caps count once.

Returns excess AC MWh, duration hours, onset elapsed hour and peak supremum AC MW.
Supremum includes limiting endpoint values of half-open restriction windows.
Onset may be a zero-excess crossing boundary. No hidden acceptance tolerance,
clipping, repair, dispatch or certification. Linear interpolation is assumed,
not reconstruction of unobserved data. SOC, ramp-rate, thermal/current, voltage,
stability and commercial constraints remain separate.

Bounds inherited: <=4096 intervals, <=128 restrictions, >=1e-6h subintervals,
1..8760 total hours, endpoint powers<=1e6MW. Complexity O((N+R)*R) plus endpoint
sorting/interpolation, returned storage O(N+R). No optimization or optimality-gap claim.

## Actual synthetic benchmark

MIT authored fixture UTC2026-12-28T00:00Z, one hour, boundary0->2MW, cap1MW.
Mean-power baseline reports zero excess; true ramp has .25ACMWh excess, peak
supremum1MW, duration.5h, onset.5h. Flat1MW alternative has zero excess. Both
requests integrate to1ACMWh, hence equal purchase expense under a hypothetical
flat price; that does not imply equal feasibility or actual stored energy.
No penalty cost, realized savings or revenue estimate.

Independent triangular reference .5h*1MW/2=.25MWh. Caps.5/1/1.5/2MW produce
.5625/.25/.0625/0MWh excess. Eight deterministic seeded adaptive-quadrature
references test multisegment ramps and overlapping restrictions. Edge tests
cover falling/constant slopes, boundary crossings and invalid arrays. Single
24/168/4096 interval timings recorded in validation; not speedup evidence.
Classical analytic integration suffices; no quantum-inspired/hybrid/circuit/QPU run.

Actual generic QML role executes four tools plus finish in scripted mode; installed
commit verified in results. No agent adapter/repository change. Run
python -m enerqit.charge_ramps_study and MPLBACKEND=Agg python docs/examples/plot_charge_ramps.py
after installing .[dev,docs] plus requirements/agent-study.txt; execution offline.

Retain licensed high-resolution traces, authorized restrictions, calibrated
physics, grid-forming/stability verification and independent review. Unsampled
uncertainty/restart gaps remain. AI-authored reference tests are not independent
review. Only the bounded linear-ramp audit advances; unpublished items stay for retry.
