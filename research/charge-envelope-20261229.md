# Charging uncertainty — 29 December 2026

Checkpoint: PR28 merged 28 December 12:25:20 UTC at
97fa034a2b89f6d9e66c9c1c979e319b47d98259, head30f1b8bd85affe64547a8c61c40c1cd89edba4cd.
No open EnerQit PR existed at intake. New isolated branch from current main.
Current energy-agents role/studies/13-skill contract inspected at
b2705fb8be6a5e22322d9f686eaa149e778f8916; dependency pin refreshed and actual role
executed. No integration adapter or agent-repository change needed.
EDI checkpoint f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate comparison

Fresh 72-hour searches covered PV/wind/storage/hydro/grid flexibility, electricity
markets, industrial demand and data-center power; seven-day context retained.
Publication labels were not treated as event dates or data calibration.

| Candidate | Evidence and dates | Decision |
|---|---|---|
| CEN preventive restrictions | Primary 24 December, re-opened 29 December; no numeric caps | Selected five-day-old context and one-day-old uncertainty backlog: high feasibility relevance, tractable sharp bounds; measured calibration still missing |
| Siljansvik battery financing | Secondary dated 28 December; conditional transaction | Economic interest but no verified primary operational dataset; defer |
| India power-sector review | Secondary 29 December; year-end aggregates | Broad PV/storage/hydro planning relevance, no calibrated decision instance; defer |
| European residual load | Secondary 27 December, data window through 27 December | Wind/PV/markets relevance; licensing/time semantics need verification before snapshot reuse; defer |
| ENTSO-E Winter Outlook | Primary opened today, seasonal 2026–27; exact publication day not established | Strong adequacy/hydro/storage evidence, but no newly verified local optimization instance; backlog |

Links:
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://energynews.pro/siljansvik-to-invest-14-million-in-sourceful-labs-battery-venture
- https://solarquarter.com/2026/12/29/indias-power-sector-2026-review-installed-capacity-reaches-563-gw-non-fossil-share-hits-55-45-92-gwh-storage-vgf-scheme-approved/
- https://worldpowermonitor.com/residual-load/
- https://www.entsoe.eu/outlooks/seasonal/

Only CEN and ENTSO-E primary pages were opened; other candidates are discovery
leads, not verified claims. Source response hashes unavailable; no articles copied.

## Solvable question and proof

A storage designer screening a prescribed charging request needs excess AC MWh
bounds under a declared continuous power band. For L(t)<=P(t)<=U(t), monotonicity
of max(P(t)-cap(t),0) gives integral bounds attained by L and U. Ordered linear
endpoints ensure ordered linear envelopes. Arbitrary between-sample containment
must be justified separately: endpoint accuracy is insufficient. No probabilities,
confidence intervals, uncertainty distribution or actual sensor accuracy inferred.
Envelope integration reuses exact cap partition, triangles and trapezoids.
Complexity is twice the existing bounded ramp audit (<=4096 intervals,128 restrictions).
No optimization gap is claimed; independent quadrature tests verify extrema.

## Actual synthetic example

MIT authored fixture, UTC2026-12-29T00:00Z, one hour, cap1MW. Nominal0->1MW
has zero excess. Lower0->.8 and upper0->1.2MW give [0,1/60]ACMWh and an
indeterminate cap-only outcome. The upper triangular reference is .2*(1/6)/2.
Endpoint widths0/.1/.2/.4MW yield upper0/.00454545/.01666667/.05714286MWh.
This supports a decision to obtain better bounds before clearing the design;
it does not price penalties, infer actual delivered energy or claim revenue.
Classical analytic computation only; no quantum-inspired/hybrid/circuit/QPU run.

The QML role executes four tools plus finish. Fixture hash, package versions,
eight deterministic reference seeds and installed package metadata are in results.
Run python -m enerqit.charge_envelope_study and
MPLBACKEND=Agg python docs/examples/plot_charge_envelope.py after installing
.[dev,docs] and requirements/agent-study.txt. Ordinary execution offline.

Retain licensed synchronized high-resolution observations, continuous-band
justification, calibrated physical constraints, stability and independent review.
Coupled energy/ramp/correlation constraints can tighten the pointwise bounds.
AI-generated implementation/tests are not independent human review. No dispatch.
