# 11 December 2026 — stable standing-loss reporting

Resumed PR28 at `0df00d146f6626a0a1549f2cbec26a6d4a5d58cb`; main remains
`9095476eb730e580103bca0a85f8a8b267c5f6fc`. No active worker/integration claim
appears in the current company state. Agent main remains
`93aca7194007fde19afef86ab2a8c6f9b76568c4`: reuse the verified unchanged generic
13-skill contract and four-tool runner. The same role actually runs this extension.
No connector reuse or energy-agents change; retain yesterday's EDI inspection.

## Candidate refresh

Searched the previous 72 hours across solar, wind, BESS, hydro, grids, electricity
markets, flexibility, industrial and data-center demand; retained the seven-day
Ofgem context. Compare the following with yesterday's candidate record:

| Candidate | Publication/event distinction | Impact and technical relevance | Evidence, tractability and novelty decision |
|---|---|---|---|
| [Masdar Murum solar/hydro PPA](https://masdar.ae/news/newsroom?topicID=%7B53028E9E-EC95-40C1-9340-96CD0E201EC3%7D) | 10 Dec announcement; page says agreements exchanged in October, prior MoU December 2023 | High shared-grid and water/solar optimization relevance | Primary developer source, but no hourly inflow, head, price or export limits. Existing shared-export/hydro methods overlap. Retain calibration gap; do not infer operating performance from a PPA |
| [NESO Sanquhar II connection](https://www.neso.energy/first-energy-projects-hook-electricity-grid-major-reform-britains-connections-process-delivers) | 10 Dec publication and first-export announcement | High grid access/curtailment relevance | Primary indexed text found, direct open failed. No operating export envelope retrieved; retain source retrieval and calibration as unfinished |
| [Beebop funding announcement](https://www.prnewswire.co.uk/news-releases/beebop-raises-20m-led-by-left-lane-capital-to-speed-up-grid-connections-and-lower-energy-bills-302962554.html) | 10 Dec announcement, not a measured dispatch experiment | Flexibility commercial potential | Issuer-distributed release, not independent performance evidence. No customer dispatch/pricing inputs; defer optimization claims |
| Existing Ofgem LDES / PR28 backlog | 4 Dec event and publication, now seven days old | Storage readiness and auditable energy accounting | Verified reproducible reporting gap; highest tractability and distinct acceptance test. Selected numerical validation continuation, not a newly invented news use case |

## Implemented bounded refinement

The existing mass-balance loss report subtracts large inventory totals. Reproducer:
1e6 DC MWh initially, no charge/discharge/auxiliaries, one hour, loss rate
1e-20/hour. It reports 0 DC MWh loss even though the analytical model gives
approximately 1e-14. This is an intentionally extreme numerical input, not a
battery observation or a financially significant loss. Inventory rounding and
LP feasibility precision remain unchanged; this does not certify sub-tolerance
service obligations.

Integrate k*(s+R) directly over constant-input intervals. For x=k*h and net DC
forcing u, loss is (s+R)*(1-exp(-x)) + u*h*(1-(1-exp(-x))/x).
Use expm1 for the first factor and a fourth-order series for the second when
0<x<1e-4. At k=0 the loss is exactly zero. Eleven independent 70-digit Decimal
references cover zero, tiny and ordinary rates, both sides of the series threshold,
and constant auxiliary forcing. Earlier independent ODE/vertex tests remain.

The existing gallery now executes the regression through the real QML Engineer,
with a new dated benchmark preserving the original result. No quantum technique
is justified for this classical continuous model. Original synthetic costs remain
EUR43.21 for an infeasible loss-unaware plan, EUR70.53 for feasible early-only
charging and EUR62.35 for optimal timing. No additional economic improvement is
claimed. All inputs are authored MIT synthetic data; source HTTP hashes remain
unavailable, not replaced with fixture hashes.

Only this reporting/validation partition advances. Field calibration, hydro-head,
thermal/ramp/current constraints, common-path/shared-import loss coupling and
commercial accreditation remain open. No new PR duplicates PR28. Publish one
validated batch using an expected-head guard; exact-head CI/review evidence stays
in the PR and provider result. No merge without a current authorized integration
claim and independent review/protection evidence.
