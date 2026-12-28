# 12 December 2026 — common recharge with losses

## Checkpoint and scope

Resumed PR28 at `5b619415248b8edf855c83721512cb26875d4acb`; main remains
`9095476eb730e580103bca0a85f8a8b267c5f6fc`. Current energy-agents main remains
`93aca7194007fde19afef86ab2a8c6f9b76568c4`; reuse the verified unchanged generic
role, 13 skills, registered tools and research safeguards. The actual role is
invoked by `enerqit.common_loss_study`, not merely named in a script. No new role
adapter or integration PR is needed. No active EnerQit worker/integration claim
appears in current company state. No intake or scheduling changes.

Reuse the 10 December EDI inspection at
`f4751cccf55ce444e965657841b8e10d517d6436`: no connector or data is reused here.
The ordinary gallery stays offline after dependencies are installed.

## Candidate refresh and selection

Searched the previous 72 hours across PV, wind, BESS, hydro, grids, markets,
flexibility, industrial and data-center demand. Reused unchanged earlier source
assessments. Primary-source retrieval resolved yesterday's NESO access gap.
News is context only; none of these announcements calibrates storage dispatch.

| Candidate | Publication versus event | Impact and technical relevance | Evidence/data, tractability and novelty decision |
|---|---|---|---|
| [ERCOT Batch Zero reports](https://www.ercot.com/news/release/12102026-ercot-publishes-data) | Published/reports issued 10 Dec; study resumes January 2027, not already energized capacity | High interconnection and large-load planning importance | Primary operator announcement. Eligibility/queue figures are not hourly load, import rights or realized demand. No site-calibrated optimization inferred; retain acquisition/contract gap |
| [NESO first connections](https://www.neso.energy/first-energy-projects-hook-electricity-grid-major-reform-britains-connections-process-delivers) | Published 10 Dec; first exports announced that day; full Sanquhar II completion/rating remains prospective | High renewable connection/flexibility relevance | Primary text now directly retrieved. Covers wind and a wider solar/hydro/storage pipeline, but no service paths or time-varying import/export rights. Existing network methods overlap; use as context for the selected backlog |
| [IEA Energy and AI platform](https://www.iea.org/news/iea-convenes-government-and-industry-leaders-to-address-key-issues-in-fast-moving-field-of-energy-and-ai) | Published 10 Dec; inaugural meeting and Observatory update that day | High demand-visibility/flexible-computing relevance | Primary agency publication. Country aggregates and policy dialogue are not customer dispatch calibration. Retain possible later data audit, no invented operational savings |
| Common-path loss coupling, recorded 10 Dec | Two-day-old explicit PR28 backlog, not new news | Directly affects feasibility and purchase commitments before service revelation | Exact reproducible missing combination: common controls previously omitted losses/auxiliaries. Highest tractability, independent optimality reference and no duplicate open contribution. Selected |

ACER's current [infrastructure monitoring page](https://www.acer.europa.eu/monitoring/energy-infrastructure-2026)
was also inspected for grid context. A precise publication date was not established;
it is not promoted as a new 72-hour story. Aggregated infrastructure costs do not
calibrate the fixture. The previously assessed Masdar solar/hydro announcement
still lacks operational head/inflow/price inputs; unchanged assessment is reused.

No article/paper bodies or primary observations are copied. Source URLs/dates are
recorded; raw response hashes are unavailable through the retrieval interface and
remain null, distinct from the reproducible authored fixture hash.

## Solvable question and implementation

A storage engineer must commit one AC charging vector before the service path is
revealed. Minimize purchase EUR, subject to every declared path's usable DC energy
bounds, conversion efficiencies, known continuous loss rates, constant DC
auxiliaries, inaccessible physical reserve losses and terminal minimum. Charging
is forbidden wherever any path discharges. Each path gets separate states but
exactly the same controls. No averaging or independent re-optimization per path
is allowed for the actual commitment.

`plan_common_recharge` now accepts optional aligned `auxiliary_dc_mw`,
`loss_rate_per_hour` and scalar `reserved_dc_mwh`, reusing the existing single-path
input contract and exact standby transition. Defaults preserve the lossless
model and old audit schema. Nonzero physics uses unclipped requested trajectories;
additive outputs expose all inventories and common purchased AC MWh. The LP has
n + m*(n+1) variables, bounded to 64 paths/4096 path-interval entries. No public
argument is removed; no extra dependency is required.

Known losses/auxiliaries are identical across paths. This is a finite-set open-loop
guarantee, not a stochastic reliability claim, adaptive recourse or a guarantee
for omitted paths. Capacity, initial and terminal values exclude inaccessible R.
Standing losses consume R as well as usable energy; R is not dispatchable.

## Benchmark and decision meaning

Authored MIT fixture: four one-hour intervals from 2026-12-12T00:00Z, two paths
[0,1,0,0]/[0,0,0,2] AC MW, capacity 3 usable DC MWh, initial 0, terminal minimum
0.1, physical reserve 0.2, efficiencies 0.9, auxiliaries 0.01 DC MW, loss rate
0.02/hour. The high loss rate is a stress assumption, not typical battery data.

- Common loss-aware purchase: EUR14.364144, schedule [1.290933,0,1.454812,0] AC MW.
- Path-specific clairvoyant optima: EUR13.055250 and EUR2.979188. These require
  future path knowledge; neither their average nor their difference is expected
  cost without justified probabilities.
- Loss/auxiliary-unaware common purchase: EUR13.691358, but full-physics requested
  inventory breaches the floor by 0.049230/0.042619 DC MWh. This is not a feasible
  saving or a measurement of unserved AC energy.
- Independent fixture-specific hand reference agrees to floating-point precision.
  Twelve seeded matrix-exponential state-eliminated polygon problems validate
  optimality; continuous ODE replay checks every path at interior points too.
- Capacity/rate/auxiliary sweeps expose feasibility and expense sensitivity.
  Scaling includes construction, all individual baseline solves, the common LP
  and replay audits; maximum 16x256 entries/4368 variables. Timings are local
  single runs, not a speedup or hardware-independent claim.

All methods are classical. Quantum-inspired, circuit, hybrid and physical QPU
methods are not run because this continuous LP needs none. No revenue, realized
saving, quantum advantage or real asset performance is claimed.

## Remaining partitions

Resolved: common-path loss/auxiliary coupling and direct NESO text retrieval.
Retain: field calibration, path/parameter uncertainty, adaptive information sets,
shared-import loss coupling, thermal/ramp/current constraints, hydro-head dynamics,
market accreditation and independent human review. Next practical action is to
obtain operator-approved paths, commitment timing, import rights and measured
auxiliary/standing-loss profiles, then prospectively validate on an asset.

AI generated code/tests/docs; analytic derivation and independent numerical tests
are recorded evidence, not independent human approval. One locally validated
batch updates the compatible existing PR. Exact-head CI and publication are
reported separately from local completion. No merge without the required current
integration claim, protection evidence and reviews; no deployment is performed.
