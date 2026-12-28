# Charging-plan audit — 27 December 2026

Resume verified PR28 f3822c4da9b130ba90992544af7b393cdf11f8ec. Main unchanged
9095476eb730e580103bca0a85f8a8b267c5f6fc; generic energy-agents role/13 skills
and registered tools unchanged at 93aca7194007fde19afef86ab2a8c6f9b76568c4.
No active editing mission/integration claim found. EDI capability checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained; no connector reused.

## Candidate comparison

Fresh 72-hour searches covered PV/wind/storage/hydro/grid flexibility, electricity
markets, industrial and data-center power. Unchanged primary context reused.

| Candidate | Publication versus event | Impact/data/tractability/novelty decision |
|---|---|---|
| CEN preventive measures | Primary24 December, three days old; actual implementation time not established | Material charging-feasibility impact. Selected one-day-old audit gap; no numerical limits inferred from news. |
| European winter renewables | Secondary26 December cites November ENTSO-E outlook | PV/wind/hydro adequacy relevance, underlying release already verified13 November; not a new event or calibrated battery evidence. |
| Indian renewable investment | Secondary25 December, outlook/target rather than measured trajectory | High investment impact but no primary numerical constraints or operating traces established; defer. |
| Vietnam industrial electricity | Secondary26 December commentary | Material demand/infrastructure question, no site-level calibration established; defer. |

Sources:
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://ceenergynews.com/renewables/renewables-help-power-europe-through-winter/
- https://energy.economictimes.indiatimes.com/news/renewable/india-needs-2-5-lakh-cr-annual-investment-in-renewables-from-2027-to-meet-500-gw-target/137034148
- https://theinvestor.vn/double-digit-growth-requires-not-just-capital-but-also-electricity-d20757.html

CEN context supports checking declared charging limits; it does not supply the
synthetic cap, prices or timestamps. No articles/operating observations copied.
Original HTTP response hashes unavailable; source URLs/dates retained.

## Question and method

A storage designer evaluating an existing interval-constant charging plan needs
exact cap-exceedance diagnostics before accepting an inexpensive schedule.
Yesterday's compiler constructs constraints; today's audit independently accepts
an externally prescribed plan and quantifies the violation without modifying it.
It reuses the endpoint partition, maps charge through parent indices, and computes
max(charge-minimum_active_cap,0) per subinterval. Integrate once over overlaps.
KPIs: peak excess AC MW, total excess AC MWh, duration hours, first affected elapsed
UTC hour and interval-level diagnostics. No acceptance tolerance is hidden.

Bounds inherited: <=4096 intervals, <=128 restrictions, >=1e-6h subintervals,
1..8760 total hours, nonnegative powers <=1e6MW. Charge must align with hours.
Complexity O((N+R)*R) plus sorting, storage O(N+R). Diagnostic only: it neither
repairs nor dispatches. Zero excess does not establish energy/SOC, ramp, stability
or commercial feasibility. No penalty schedule or operational authorization.

## Actual synthetic evidence

MIT authored fixture UTC2026-12-27T00:00Z, two charging hours then1MWh discharge,
initial energy zero, capacity1DCMWh, unit efficiency, no losses/auxiliaries.
Prices20/80/0EUR/MWh, ban [.5,1)h; all assumptions, not Chilean observations.
Unrestricted [1,0,0]MW plan costs20EUR but exceeds by.5MWh. Averaged [.5,.5,0]
plan costs50EUR but exceeds by.25MWh, peaks.5MW excess, violates for.5h starting.5h.
Refined LP plan costs50EUR and has zero cap excess. Independent integral .5MW*.5h
confirms .25MWh; independent LP cost reference50EUR, zero objective gap.
Same purchase cost does not imply the same feasibility. No realized savings,
penalty cost or revenue estimated. Classical exact integration/LP suffice;
no quantum-inspired, hybrid, circuit or QPU execution/advantage claim.

First-hour charging sensitivity0/.25/.5/.75/1MW yields0/.125/.25/.375/.5MWh excess.
Eight seeded independent minute-grid references verify total/peak/duration under
multiple overlapping windows. Edge tests cover base caps, half-open endpoints,
no violation and malformed schedules. Single24/168/4096-interval timings recorded
in validation; not speedup or worst-case evidence.

Actual generic QML role executes four tools plus finish in scripted mode, installed
commit verified in results. No agent adapter/repository change. Run
python -m enerqit.charge_audit_study and MPLBACKEND=Agg python docs/examples/plot_charge_audit.py
after installing .[dev,docs] plus requirements/agent-study.txt; execution offline.

Retain licensed synchronized schedules/authorized windows, calibrated physics,
grid-forming/stability verification, commercial accreditation and independent review.
Existing unsampled uncertainty and restart gaps remain. AI-authored reference
tests are not independent review. Failed/unpublished work stays for retry.
