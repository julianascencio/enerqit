# 19 December: directional-efficiency uncertainty envelope

Resumed verified PR28 head da7b64886fcf1726939bc0aea38c23cce4e64b94.
Main 9095476eb730e580103bca0a85f8a8b267c5f6fc and energy-agents main
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged. Reused verified generic role,
13 skills, safeguards and registered callbacks. No active editing lease/current
integration claim. No EDI connector reused; previous capability inspection remains
f4751cccf55ce444e965657841b8e10d517d6436. No new intake or duplicate PR.

## Candidates and source dates

Fresh 72-hour searches covered PV/wind/hydro/storage/grids/flexibility and
industrial/data-center electricity. No calibrated converter observations found.

| Candidate | Date evidence | Impact, tractability and novelty decision |
|---|---|---|
| [CBRE grid flexibility commentary](https://www.cbre.com/insights/reports/countries-seek-more-grid-flexibility-solutions) | Opened issuer page: 16 December; underlying events span earlier weeks | High storage/connection relevance, no converter data. Context only; regulatory claims not independently reused |
| [Foresight winter commentary](https://www.foresight.group/news-insights/insights/2026/keeping-the-christmas-lights-on/) | Issuer page labels 16 December | Relevant investment/security context; no numerical calibration. Lower novelty than existing adequacy work |
| [IEA Renewables 2026](https://www.iea.org/reports/renewables-2026) | Reuse verified 6 November publication, despite fresh search timestamp | Broad renewable/hybrid integration evidence, not new news or local operating limits |
| Efficiency uncertainty backlog | Retained 18 December, one day old | Selected bounded partition: nominal efficiency can pass while a declared range fails; reusable closed-box audit and independent references |

No article bodies or third-party observations copied. Source-response hashes not
available; fixture/result hashes retained. Source commentary is not calibration.

## Decision and ordering argument

An engineer decides whether one prescribed instantaneous AC trajectory respects
usable-energy limits for every constant charge/discharge efficiency pair in a
rectangle. Positive AC MW charges. DC forcing eta_c*max(p,0)+min(p,0)/eta_d-aux
is increasing in both efficiencies. For the shared linear loss equation,
the difference in inventories is an integral of forcing difference times a
positive exponential kernel. Therefore all-low and all-high efficiency corners
bound every pair pointwise. Audit lower-corner floor and upper-corner capacity.
Checking only the pessimistic efficiency misses overflow at high efficiency.
This covers continuous parameter values, not just a finite scenario list.

Reuse exact sign-split AC conversion and continuous extrema; two O(n) audits.
At most 2048 original/4096 refined intervals; inherited finite magnitude and
minimum-duration limits. Same initial energy, fixed response, loss, reserve and
auxiliaries in all cases. Does not cover state-dependent efficiency, uncertain
loss/initial SOC, adaptive controls or empirical confidence. Feasibility tolerance
1e-8 DC MWh is not a formal numerical-error certificate. No optimizer/dispatch.

## Synthetic results and reproducibility

MIT authored fixture: one UTC hour starting 19 December 00:00Z, AC [-1,+1] MW,
initial .3 DC MWh, capacity 1, zero losses/reserve/auxiliaries. Nominal .9/.9
minimum .022222 MWh passes; box [.8,1] in each direction reaches -.0125 MWh.
The hand triangle reference removes .25/eta_d before reversal. Threshold is
eta_d=5/6. A second constant +1 MW case starting .1 MWh ends .9 at eta_c=.8
but 1.1 at eta_c=1, proving upper-corner checks matter. Negative energy is only
infeasibility extrapolation, never delivered energy. No price/penalty/revenue
or realized savings estimate. Classical methods suffice; no quantum-inspired,
hybrid, circuit/QPU execution or advantage claim.

Eight seeded independent AC ODE references check mixed corners and interior pairs
with unequal intervals, reserve, auxiliaries and losses. Sampling tests support
implementation; the positive-kernel argument covers the continuum. Analytic
floor/overflow and malformed/degenerate bounds tests add independent evidence.
Sensitivity uses lower efficiencies .7/.8/.85/.9/1; zero-width/unit bounds ablate
uncertainty. Single scaling timings at 1/64/2048 zero-power intervals are not
worst-case root timings, timing distributions or a speed advantage claim.

Actual unchanged generic QML Engineer executes four registered tools plus finish,
scripted rather than LLM planning. Trace, versions, installed-agent SHA, fixture
hash and eight seeds are in benchmarks/results/efficiency-box-20261219.json.
Numerical work remains in EnerQit; no energy-agents adapter/PR required.
Install `pip install -e '.[dev,docs]' -r requirements/agent-study.txt` then run
`python -m enerqit.efficiency_box_study` and
`MPLBACKEND=Agg python docs/examples/plot_efficiency_box.py`.
Dependency installation needs network; ordinary study/gallery runs offline.

AI-authored tests are independent mathematical/numerical references, not human
scientific approval. Obtain synchronized AC/DC data to validate bounds next.
Retain measured calibration, state-dependent efficiency, initial SOC/retention
uncertainty, thermal/current limits, adaptive policies and commercial accreditation.
Publication checkpoint is provider exact SHA/CI, not local record. No merge
without current integration claim and all exact-head gates. No deployment/release.
