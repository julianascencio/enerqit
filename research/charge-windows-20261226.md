# Charging restriction windows — 26 December 2026

Resume PR28 7ac1a32f3edb004ffb2f6507e338c77843c8bd10. Main unchanged
9095476eb730e580103bca0a85f8a8b267c5f6fc; existing generic QML role, skills and
registered tools unchanged at 93aca7194007fde19afef86ab2a8c6f9b76568c4.
No active editing mission/integration claim found. EDI capability checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate comparison

Fresh 72-hour searches covered PV/wind/storage/hydro/grid flexibility, markets,
industrial and data-center electricity. Existing unchanged background reused.

| Candidate | Publication versus event | Impact/data/tractability/novelty decision |
|---|---|---|
| Chile preventive charging restrictions | Primary CEN release 24 December, secondary coverage25 December; precise implementation date not established from primary | High storage feasibility relevance. Selected: temporal compilation gap not covered by existing interval-cap LP. No numeric caps calibrated from news. |
| UK holiday wind/hydro curtailment | Secondary live page reports25 December provisional observations | Grid impact and potentially useful data, but primary extraction/revisions/license not established; defer. |
| Jacksonville data-center connection constraints | Secondary24 December report | High demand/infrastructure relevance, no site-level load or connection model verified; defer. |
| Kazakhstan renewable flexibility | Secondary24 December, carried forward | Primary ministry/legal verification and traces still missing; retain gap. |

Sources:
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://www.ukgrid.info/renewables
- https://jaxtoday.org/2026/12/24/jea-energy-not-ready-data-centers/
- https://energynews.pro/kazakhstan-lines-up-114-renewable-projects-but-faces-grid-flexibility-hurdle

CEN describes preventive measures that may limit battery charging depending on
system conditions. We do not infer actual MW caps, prohibited hours, stability
parameters or an implementation date. No operating observations licensed or
copied; news is context. Source-response hashes unavailable; URLs/dates retained.

## Decision and reusable method

A storage designer must meet a fixed later discharge obligation while respecting
charging restrictions that may start or end inside an hourly planning interval.
compile_charge_windows accepts elapsed UTC-hour durations, base AC MW limits and
half-open ChargeRestriction windows. It splits at all endpoints, takes the minimum
of overlapping limits, and returns parent indices to repeat interval-constant
prices, requests and physical coefficients in the existing plan_recharge LP.
It also returns conservative unsplit caps. Averaging a partially prohibited hour
can permit invalid charging during that prohibition. No grid stability inference.

Bounds: 1..4096 original intervals, total1..8760h, <=128 restrictions, caps<=1e6MW;
subintervals shorter than1e-6h fail rather than being rounded away. Restrictions
must lie within horizon. Returned headroom is AC MWh, not physically deliverable
energy. Work is O((N+R)*R) plus endpoint sorting; at most N+2R subintervals.
Physical/storage/ramp assumptions must remain valid on refined intervals.

## Actual synthetic benchmark

MIT authored fixture UTC2026-12-26T00:00Z: two1h import windows capped1MW, followed
by1MW discharge for1h. Capacity1DCMWh, initially empty, unit efficiencies, no
auxiliaries/losses. Prices20/80/0EUR/MWh. Ban [.5,1)h. These numbers are not Chilean
prices, measurements or operator restrictions.

Unrestricted baseline buys1MWh cheap for20EUR but violates the declared window.
Conservative hourly cap buys1MWh expensive for80EUR. Exact partition buys.5MWh
at20 and.5 at80 for50EUR, agreeing with an independent analytic optimum; gap0EUR.
All methods have the same discharge/terminal obligations; infeasible baseline
is not a saving. Feasible refinement reduces modeled expense30EUR versus coarse
blocking, not realized revenue. Start-time sensitivity0/.25/.5/.75h leaves total
headroom1/1.25/1.5/1.75ACMWh. No probability/confidence-interval claim.

Existing generic QML Engineer executes four registered tools plus finish in
scripted mode; installed commit verified in result metadata. Classical LP and
exact partition suffice; no quantum-inspired/hybrid/circuit/QPU run or advantage.
Eight seeded independent minute-grid integrals verify overlapping headroom.
Half-open boundaries, empty restrictions and invalid inputs have regression tests.

Reproduce: python -m enerqit.charge_windows_study, followed by
MPLBACKEND=Agg python docs/examples/plot_charge_windows.py after installing
.[dev,docs] and requirements/agent-study.txt. Ordinary execution offline.

Retain actual authorized-window acquisition, joint calibration, grid-forming and
stability verification, commercial accreditation, adaptive response and independent
review. Existing unsampled discharge uncertainty/restart gaps remain untouched.
AI-authored tests are not independent review. Failed/unpublished work stays for retry.
