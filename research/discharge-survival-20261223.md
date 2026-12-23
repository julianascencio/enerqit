# Discharge survival — 23 December 2026

Resume verified PR28 c810286e5fd71d79de8752f289599630d94876b4. Main remains
9095476eb730e580103bca0a85f8a8b267c5f6fc; energy-agents main remains
93aca7194007fde19afef86ab2a8c6f9b76568c4. Reuse unchanged role, 13 skills,
external-study callbacks and safeguards. No active EnerQit editing mission or
integration claim in company-state. No EDI connector reused; capability inspection
checkpoint f4751cccf55ce444e965657841b8e10d517d6436 retained.

## Candidate comparison

Fresh 72-hour searches covered PV/wind/storage/hydro/grids/flexibility, markets,
industrial and data-center electricity. Existing seven-day context reused.

| Candidate | Publication/event evidence | Impact, tractability and decision |
|---|---|---|
| PJM capacity auction | Primary issuer 22 December announcement; 2029/2030 delivery horizon, not current outage | High adequacy relevance and clear duration question. Selected context; no accreditation or project calibration claimed. https://insidelines.pjm.com/pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply/ |
| Chile storage acquisition | Secondary 22 December coverage; event independently unverified | Relevant storage investment, no physical traces; defer. https://energynews.pro/oenergy-and-bess-broadway-target-chile-with-four-storage-projects |
| European residual load | Secondary analysis updated through 22 December; underlying observations not retrieved/licensed | PV/wind/hydro balancing relevance, ingestion and timezone verification needed; retain data gap. https://worldpowermonitor.com/residual-load/ |
| IEA flexibility | Older Electricity 2026 report; fresh crawl not publication | Broad industrial/demand/grid context, existing overlap; retain unchanged background. https://www.iea.org/reports/electricity-2026/flexibility |

PJM reports projected capacity below its reliability requirement. That motivates
checking deliverable duration; this study does not reproduce regional adequacy,
market outcomes or future outages. Source response hashes unavailable; exact URL,
dates and authored fixture/results hashes retained. No full article copied.

## Decision and implemented scope

For a fixed piecewise-constant nonnegative discharge request, when does usable
energy first reach zero, and how much requested AC energy remains unserved?
Existing inventory audits intentionally extrapolate negative diagnostic states;
firm_service_power optimizes a sustainable constant request. This new method
scores an imposed varying request and stops service at the first exhaustion.
It makes the distinction highlighted in yesterday's retention study reusable.

`discharge_survival` reuses exact standing-loss retention/exposure. Before
exhaustion E'=-p/eta-aux-k*(E+R). For constant interval inputs with d=p/eta+aux+kR,
the first zero is log1p(k*E/d)/k, or E/d at k=0. Pure exponential decay with no
constant withdrawal has no finite zero. Service remains off for the rest of the
horizon; no recovery/recharge. Reserve/auxiliary dynamics after shutdown are not
modeled. A zero bookkeeping state does not assert reserve remains physically
constant after shutdown. Positive inputs are discharge MW, not signed AC ramp
samples. Times are elapsed UTC hours; energy is usable DC MWh excluding reserve.

Bounds: 1..4096 intervals, 1e-6..8760 h, MW/MWh/rates <=1e6, k*h<=50,
efficiency [.01,1]. O(n) time/storage. Returns first exhaustion or None, interval
and total delivered/unserved AC MWh, nonnegative usable boundary inventory and
runtime. No power/current/thermal limits, restart behavior or accreditation.

## Actual synthetic evidence and role invocation

MIT authored inputs, no measurements: two UTC hours from 23 December 00:00Z,
1 usable DC MWh, .5 AC MW discharge, unit efficiency, no reserve/auxiliaries.
Lossless baseline serves 1 AC MWh and exhausts exactly at two hours. An explicitly
severe .1/hour loss stress case exhausts at 10*log(1.2)=1.823216 hours, delivering
.911608 AC MWh and leaving .088392 AC MWh unserved. This is not the extrapolated
terminal deficit .087615 DC MWh. The latter follows an impossible post-depletion
trajectory. No tariff, penalty or realized revenue estimated.

Eight seeded independent solve_ivp event references include auxiliaries, reserve
and efficiency. Analytic and edge tests cover multiple intervals, latched shutdown,
initially empty inventory, pure decay, exact horizon exhaustion and invalid inputs.
These AI-authored reference tests are not independent human approval. Loss-rate
sensitivity 0/.01/.05/.1 and single 1/64/4096 interval timings are stored in JSON;
not a worst-case speed benchmark. Classical calculations suffice; no quantum-
inspired/hybrid/circuit/QPU run or advantage claim.

Existing QML Engineer executes four registered tools plus finish in scripted mode.
`python -m enerqit.discharge_survival_study`; gallery
`docs/examples/plot_discharge_survival.py`. Install development/docs dependencies
and requirements/agent-study.txt; ordinary execution is offline. Results contain
fixture SHA256, environment, actual installed-agent commit and seeds. No adapter
change or energy-agents PR needed.

Retain calibrated AC/DC/BMS/shutdown observations, unsampled retention continuum,
changing capacity, adaptive policies, current/thermal limits, commercial review
and independent review. No claims of field readiness. Publication checkpoint is
provider exact head and CI evidence. No merge without current integration claim
and all exact-head requirements; no deployment or equipment operation.
