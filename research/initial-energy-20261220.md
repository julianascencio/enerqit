# 20 December: joint initial-energy and efficiency uncertainty

Resumed verified PR28 da9dd9e6f1b3669b68f0279a75ece1d106d041b8.
Main 9095476eb730e580103bca0a85f8a8b267c5f6fc and energy-agents main
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged. Reused verified generic role,
13 skills, safeguards and registered callbacks. No active editing lease/current
integration claim. No EDI connector reused; capability inspection checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 retained. No intake or duplicate PR.

## Candidate comparison and freshness

Fresh searches covered PV/wind/storage/hydro/grids/flexibility and industrial,
market/data-center electricity in 72 hours; extended context to seven days.
No newly calibrated operating data established. Reuse unchanged verified sources.

| Candidate | Date evidence | Impact, evidence, tractability and novelty |
|---|---|---|
| [IEA Renewables 2026](https://www.iea.org/reports/renewables-2026) | Verified 6 November publication reused; recent search timestamp is not publication | High renewable/hybrid integration relevance, no local SOC calibration; background only |
| [ENTSO-E Winter Outlook](https://www.entsoe.eu/outlooks/seasonal/) | Existing winter 2026–27 page; exact publication day not established | High adequacy relevance, existing methods overlap; local sensor uncertainty not supplied |
| [CBRE grid flexibility](https://www.cbre.com/insights/reports/countries-seek-more-grid-flexibility-solutions) | Verified 16 December issuer commentary; underlying events earlier | Storage/connection relevance, no sensor data; retain context, not legal or financial claims |
| Initial-energy backlog | Retained 19 December, one day old | Selected: joint readiness can fail despite a valid efficiency-only result; reusable API and independent energy-balance/ODE evidence |

Search also surfaced 19 December data-center investment commentary and older
7 December Ameren coverage; neither provided verified new operating inputs for
this contribution. No source body or third-party observations copied. Source
response hashes unavailable; authored fixture/result hashes retained. No novelty
or calibration is inferred from news alone.

## Decision and method

A storage engineer audits the same prescribed instantaneous AC response across
all initial usable energy/constant directional efficiency triples in a declared
rectangular set. Supply exactly one initial_dc_mwh scalar (compatible existing
API) or ordered initial_dc_mwh_bounds within usable capacity. These are DC MWh,
not SOC percent. Any measurement conversion must account for usable capacity and
inaccessible reserve upstream. The range must be valid at commitment time.

Initial energy contributes exp(-integral(k dt))*E0, a positive coefficient.
Together with increasing DC forcing in each efficiency, this puts the pointwise
lower/upper envelopes at the all-low/all-high joint corners. Check floor at the
lower corner and capacity at the upper. Two O(n) audits, reusing sign-aware AC
conversion and continuous extrema. At most 2048 original/4096 refined intervals;
all inherited magnitude/time bounds and 1e-8 MWh feasibility tolerance apply.
No optimizer, clipping, dispatch or probabilistic interpretation. A rectangle may
be conservative where combinations are physically correlated. It does not cover
uncertain retention/capacity, adaptive control or state-dependent efficiency.

## Synthetic results and actual role execution

MIT authored inputs, no measurements: UTC hour starting 20 December 00:00Z,
constant -.8 AC MW, capacity 2 DC MWh, initial energy [.9,1.1], both efficiency
ranges [.8,1], zero losses/reserve/auxiliaries. At efficiency .8, withdrawal
is .8/.8=1 MWh. Scalar initial 1 just passes; lower initial .9 fails by .1 MWh.
Separate constant +.8 MW charging with capacity 1.8 and initial upper 1.1 reaches
1.9 at unit efficiency, failing by .1. Negative inventory is an infeasibility
diagnostic, never actual delivery. No tariff, penalty, expected revenue or
realized savings estimated. Classical physical propagation suffices; no
quantum-inspired, hybrid, circuit or QPU execution/advantage claim.

Eight seeded independent AC ODE references test mixed/interior triples under
unequal durations, reserve, loss and auxiliaries. Hand energy balances test both
limits; zero-width bounds preserve scalar behavior, malformed/ambiguous inputs
are rejected. Sampling supports implementation, not proof of continuum coverage.
The positive-coefficient argument supplies the ordering. Half-width sweep
0/.025/.05/.1/.2 is deterministic sensitivity, not statistical uncertainty.
One timing at 1/64/2048 zero-power intervals is not worst-case performance.

The existing pinned QML Engineer executes four registered callbacks plus finish
in scripted mode; no new role/adapter/energy-agents PR needed. Trace, versions,
installed agent SHA, fixture hash and seeds are recorded in benchmark JSON.
Install `pip install -e '.[dev,docs]' -r requirements/agent-study.txt`; run
`python -m enerqit.initial_energy_study` and
`MPLBACKEND=Agg python docs/examples/plot_initial_energy.py`.
Dependency installation needs network; ordinary study/gallery runs offline.

AI-authored tests are independent numerical references, not human scientific
approval. Retain measurement calibration, retention/usable-capacity uncertainty,
state-dependent efficiency, adaptive policies, thermal/current limits and
commercial accreditation. Next calibrate synchronized AC/DC energy and sensor
error. Publication checkpoint is provider exact SHA/CI, not the local record.
No merge without current integration claim and all exact-head gates. No deployment.
