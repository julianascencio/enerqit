# Finite retention audit — 22 December 2026

Resume verified PR28 72c74ee47591c32d9b135d9ec27a7f4c88633c22. Main remains
9095476eb730e580103bca0a85f8a8b267c5f6fc; energy-agents main remains
93aca7194007fde19afef86ab2a8c6f9b76568c4. Reuse unchanged role, 13 skills,
external-study callbacks and safeguards. Company-state has no active EnerQit
editing mission or integration claim. No EDI connector reused; previous capability
inspection f4751cccf55ce444e965657841b8e10d517d6436 retained.

## Candidate comparison

Fresh 72-hour search covered PV/wind/storage/hydro/grids/flexibility, markets,
industrial demand and data-center power; seven-day context retained where needed.

| Candidate | Date and evidence | Impact, tractability, novelty, decision |
|---|---|---|
| German battery fleet | 22 December secondary coverage; underlying BSB release dated 19 December, register snapshot timing varies | High storage relevance, no calibrated retention measurements. Totals differ by source/snapshot; not used as numerical inputs. Primary release URL: https://www.solarwirtschaft.de/datawall/uploads/2026/12/261219_Drei-Millionen-Batteriespeicher.pdf |
| NJBPU awards | Primary publication/event 16 December, six days old; https://www.nj.gov/bpu/newsroom/2026/approved/20261216.html | Verified unchanged context, no loss data. Existing capacity work overlaps; retention gap still open. |
| Foresight winter flexibility | Issuer commentary 16 December; https://www.foresight.group/news-insights/insights/2026/keeping-the-christmas-lights-on/ | Wind/solar/hydro/storage context, no independent plant calibration; not selected as a new model. |
| Data-center constraints | Bisnow 21 December secondary commentary; https://www.bisnow.com/news/national/data-center-development/in-a-whipsaw-year-rising-risk-and-public-anger-rewrote-the-data-center-development-rulebook | Commercial relevance, inadequate physical inputs; defer instead of inventing calibration. |

Select the one-day-old retention backlog, motivated by previously verified storage
context. No newly retrieved story supplies a licensed measured loss trajectory.
IEA Renewables 2026 remains older context, not a fresh publication despite crawl
timestamps. No article text or observations copied; source response hashes are
unavailable, exact URLs/dates retained, authored fixture/result hashes recorded.

## Implemented boundary and evidence

A storage engineer audits the same prescribed response under each supplied loss
trajectory. `audit_retention_paths` preserves row pairing, crosses each row with
the existing capacity/SOC/efficiency rectangle, and reports every path plus worst
floor/overflow indices. No averaging, favorable selection, new control policy,
Cartesian interval mixing, probability, or continuum guarantee. Maximum 64 paths,
16384 original path-interval pairs; inherited AC limits still apply. Time/storage
O(paths*intervals). This implements only finite-path retention uncertainty.

Synthetic MIT inputs: two UTC hours from 22 December 00:00Z; 1 usable DC MWh,
full initial usable SOC, -.5 AC MW, unit efficiencies, no reserve/auxiliaries.
Loss paths are 0 and .1/hour. The latter is deliberately severe, not an empirical
battery estimate. Zero loss passes. Stress trajectory E(t)=6*exp(-.1*t)-5 has a
terminal diagnostic deficit 5-6*exp(-.2)=.08761548 DC MWh. Actual depletion occurs
at 10*log(6/5)=1.823216 hours; .08839222 AC MWh of the remaining request cannot
be delivered. These quantities differ: post-depletion extrapolated loss is not
physical operation. No tariff, penalty or realized revenue estimated.

Separate +.1 MW charging, starting .9 MWh: zero loss overflows by .1 MWh, stress
loss remains feasible. Different paths can govern different limits. Independent
analytic references and five seeded ODE tests include unequal durations, paired
rates, signed ramps, reserve and auxiliaries. Invalid/path-budget edge cases are
rejected. Sampling tests implementation, not unsampled uncertainty coverage.

The existing QML Engineer executes four registered tools plus finish in scripted
mode. No new adapter/role/energy-agents PR needed. Classical physical propagation
suffices; no quantum-inspired, hybrid, circuit or hardware execution or advantage.
CLI `python -m enerqit.retention_audit_study`; gallery
`docs/examples/plot_retention_audit.py`; offline after dependencies are installed.
Sensitivity rates 0/.01/.05/.1 and single timings for 1/8/64 paths are recorded in
benchmark JSON with fixture hash, package versions, installed-agent commit and seeds.

Retain licensed calibration, unsampled retention continuum, changing capacity,
capacity-dependent parameters, adaptive response, current/thermal constraints,
commercial accreditation and independent review. AI-authored numerical reference
tests are not independent human approval. Next calibrate synchronized AC/DC/BMS
measurements and usable capacity; do not treat these assumptions as field data.
No merge without current integration claim and verified exact-head requirements.
No deployment, equipment operation, paid compute, contact or schedule changes.
