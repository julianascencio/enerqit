# 21 December 2026: coupled usable-capacity/SOC readiness

Resumed verified PR28 head f66d5e470674a5fabecaf50b1708d67cb6728e5d.
EnerQit main 9095476eb730e580103bca0a85f8a8b267c5f6fc and energy-agents main
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged. Reused the verified generic
role, 13 skills, safeguards and registered external-study callbacks. Current
engineering-agents company-state branch state.json contains only completed or
no_change EnerQit-related missions, no editing worker or authorized integration
claim. No new intake. Continue compatible PR28; no duplicate PR or agent PR.
No EDI connector reused; capability inspection checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained.

## Candidate comparison and freshness

Search covered PV, wind, storage, hydro, grids, flexibility, industrial demand,
electricity markets and data-center power in 72 hours, then seven days. Publication
and event dates are kept separate from search/crawl timestamps.

| Candidate | Verified date/evidence | Impact, tractability, novelty and decision |
|---|---|---|
| [NJBPU battery awards](https://www.nj.gov/bpu/newsroom/2026/approved/20261216.html) | Publication and approval 16 December, five days old; primary issuer | 810 MW awarded. High storage-deliverability relevance. No usable MWh/SOC calibration. Selected as context for the one-day-old capacity-uncertainty backlog; no claim to evaluate the award projects. |
| [British Columbia energy objectives](https://news.gov.bc.ca/releases/2026EMPR0061-001199) | Primary release 18 December; retrieved headline/date, incomplete body | Reliability/generation options matter, but insufficient technical inputs for a reproducible dispatch case. Retain source-body gap. |
| [ENTSO-E Winter Outlook](https://www.entsoe.eu/outlooks/seasonal/) | Current Winter 2026–27 primary page; exact publication day not established | High adequacy relevance across weather-dependent supply, existing adequacy methods overlap; no new plant-level calibration. Retain. |
| [IEA Renewables 2026](https://www.iea.org/reports/renewables-2026) | Previously verified 6 November publication, 45 days old | PV/wind/storage integration context; unchanged evidence reused, no new operating trace. Background only. |

Search also surfaced 20 December AI/data-center stock commentary, 21 December
solar/storage commentary and CBRE's previously verified 16 December flexibility
commentary. These provide no verified new calibration inputs. The 21 December
secondary NJBPU story reports the older 16 December event: not a new award today.
No full source body copied; no third-party numerical dataset bundled. Source
response hashes unavailable; exact source URL/date and authored input/result
hashes retained. News is motivation, never calibration or proof of novelty.

## Decision, method and limits

Before a fixed service, a storage engineer needs to know whether the declared
capacity/SOC/efficiency family remains feasible throughout a prescribed AC ramp.
KPI: worst floor/overflow DC MWh and robust feasibility, with 1e-8 MWh tolerance.
Business decision: withhold or revise an unsupported commitment; no tariff,
price, penalty, expected revenue or realized savings is modeled.

New typed `audit_capacity_soc_box` accepts positive usable capacity bounds in DC
MWh and initial usable SOC fractions in [0,1]. Initial energy is s*C for the same
capacity used in the upper constraint. This SOC excludes fixed inaccessible
reserve; it is not raw BMS SOC or percent. Each parameter is constant within the
response except inherited interval-constant loss rates. Fixed prescribed AC
power, reserve, losses and DC auxiliaries must be independent of capacity/SOC.

Reuses existing AC sign-crossing conversion and continuous inventory extrema.
For this linear physical model E(t)=a(t)*s*C+b(t), 0<a<=1, b independent of C,s.
Energy increases with capacity and SOC; the capacity margin E-C has derivative
(a*s-1)<=0 in C. Both worst violations use minimum capacity, with low SOC and
efficiencies for floor and high SOC and efficiencies for overflow. The overflow
witness bounds E-C, not absolute energy across capacities. Two O(n) audits;
maximum 2048 original intervals and all inherited resolution/magnitude limits.
No new optimization algorithm or quantum method is required.

This completes only the fixed usable-capacity/SOC partition of the 20 December
backlog. Retain uncertain retention, changing capacity, capacity-dependent
parameters, reserve proportional to capacity, nonlinear/state-dependent efficiency,
adaptive policies, thermal/current limits, measured calibration, commercial
accreditation and independent review. This model cannot certify a real project.

## Synthetic benchmark and independent verification

MIT-authored one-hour case from 21 December 00:00 UTC: -.6 AC MW, capacity
[.8,1.2] DC MWh, SOC [.75,.85], both efficiency ranges [.8,1], zero reserve,
loss and auxiliaries. Baseline C=1, s=.8 passes with .05 DC MWh remaining at
worst discharge efficiency .8. Coupled uncertainty starts as low as .6 DC MWh;
withdrawal requires .75, revealing a .15 DC MWh deficit. Available AC energy is
.48 MWh versus the .6 request: .12 AC MWh cannot be supplied in that case.
Negative modeled inventory is diagnostic, not delivery.

A +.2 MW charge starts as high as .68 at C=.8 and ends at .88, exceeding capacity
by .08 MWh. Idle at SOC .8 is feasible for every capacity; falsely crossing
initial energy .8*1.2 with a different capacity .8 invents .16 MWh excess.
The older independent-energy API correctly rejects that cross-pair; the new API
represents the correlated family. This is a data-contract extension, not a bug
claim about the older API.

Tests use analytic energy balances and eight seeded independent solve_ivp ODE
references with mixed/interior capacity, SOC and efficiency combinations, unequal
durations, power reversals, fixed reserve, auxiliaries and losses. Samples test
implementation, not a continuum proof. An interior dip is missed by original
endpoint-only checking; the AC audit introduces the crossing as a refined boundary.
Zero-width capacity reduces to the prior API; malformed/boolean bounds rejected.
These AI-authored reference tests are not independent human approval.

Sensitivity sweeps minimum capacity .6/.8/1/1.2 MWh, holding maximum 1.2; floor
violations .3/.15/0/0 MWh. Single idle-profile timings at 1/64/2048 intervals are
recorded in benchmark JSON, not worst-case performance or a speedup claim.
No quantum-inspired, hybrid, circuit or hardware execution; no advantage claim.

## Actual role and reproduction

`python -m enerqit.capacity_soc_study` executes four registered tools plus finish
through the pinned existing QML Engineer in scripted mode. Trace, fixture hash,
package versions, installed-agent commit and seeds are in
`benchmarks/results/capacity-soc-20261221.json`. Gallery:
`MPLBACKEND=Agg python docs/examples/plot_capacity_soc.py`.
Install: `pip install -e '.[dev,docs]' -r requirements/agent-study.txt`.
Installation needs network; study and ordinary gallery run offline. No adapter
change in energy-agents. Next acquire licensed usable-capacity tests and validate
conversion from synchronized BMS SOC and AC/DC observations.

Publication checkpoint is the provider's exact head and CI evidence, not this
local validation record. No merge without the integration claim and all exact-head
gates. No release, deployment, contact, paid execution or equipment operation.
