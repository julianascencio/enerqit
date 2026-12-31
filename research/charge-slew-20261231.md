# Between-sample slew envelopes — 31 December 2026

Resume verified PR29 head41d8bada60cb0b5422d6ea706648a670b0a4a5b3.
Main97fa034a2b89f6d9e66c9c1c979e319b47d98259 and current agent
b2705fb8be6a5e22322d9f686eaa149e778f8916 unchanged; reuse inspected role,
13 skills and safeguards. No active editor/integration claim found. EDI checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate refresh

Fresh72h discovery covered PV/wind/storage/hydro/grid flexibility, electricity
markets, industrial demand and data-center power. No new calibrated instance
superseded the two-day-old continuous-containment gap. Four candidates compared:

| Candidate | Dates/evidence | Impact/data/tractability/novelty decision |
|---|---|---|
| CEN charging restrictions | Primary24December, opened31December; seven days old | High feasibility importance; no numeric calibration. Selected existing band gap; rate-cone construction adds missing between-sample treatment |
| German grid fees | Secondary30December reporting future2029 rules | Potential storage economics impact; primary rules and asset-specific charges not verified, defer |
| POWER annual review | Page dated30December; annual retrospective | Broad energy coverage but no new calibrated numerical instance, defer |
| IEA flexibility | Report2026, fresh crawl is not publication date | PV/wind/storage/industrial/data-center background, not newly verified event; retain background |

Sources:
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://energynews.pro/germany-to-levy-grid-fees-on-power-producers-and-storage-from-2029
- https://www.powermag.com/extraordinary-year-in-power-2026/
- https://www.iea.org/reports/electricity-2026/flexibility

Only CEN primary page reopened; other items are discovery leads, not adopted
quantitative evidence. No article bodies copied; source response hashes unavailable.

## Question, derivation and business decision

For a storage designer, can exact endpoint samples clear a charging cap when
power can change between them? Given |dP/dt|<=r and endpoints a,b over h hours,
upper=min(a+rt,b+r(h-t));lower=max(0,a-rt,b-r(h-t)). Every admissible
nonnegative Lipschitz path lies within these cones. Each envelope is attainable;
positive-part monotonicity therefore gives sharp excess-energy bounds under
these assumptions. No uncertain samples or calibrated rate is inferred.

Implementation refines all cone/floor crossings, repeats source interval caps
and reuses audit_charge_envelope. Reject incompatible samples and subintervals
below1e-6h,including nearly coincident numerical breakpoints. <=512 source
intervals,at most5segments each; inherits existing cap/rate/power/horizon bounds.
No optimization gap; independent quadrature integrates direct cone formulas.

Actual MIT synthetic case:UTC2026-12-31T00:00Z,one hour,exact .8MW endpoints,
cap1MW,rate1.2MW/h. Linear baseline0ACMWh versus bounds[0,2/15]ACMWh.
Upper peak1.4MW and triangle(.4MW)*(2/3h)/2=2/15MWh. Rates0/.4/.8/1.2
produce upper0/0/.05/.133333MWh. Decision:obtain justified tighter rate bounds
or faster samples before clearing the request. No actual penalty/revenue estimate.

Actual current QML role executes four tools plus finish,scripted and offline.
Classical analytic integration; no quantum-inspired/hybrid/circuit/QPU run.
Fixture hashes,packages,seeds and trace are retained in results. Run
python -m enerqit.charge_slew_study and docs/examples/plot_charge_slew.py.

Retain calibrated continuous rate limits, exact timing/sensor accuracy, licensed
measurements, physical/commercial constraints, independent review and integration
claim. Coupled SOC/energy/thermal constraints may tighten bounds. No dispatch or
stability certification. AI-generated code/tests do not constitute human review.
