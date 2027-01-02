# Interval-valued samples — 2 January 2027

Resumed verified PR29 head 498e122e74d11a6cf8e8e69e4293388ee5417f02.
Main 97fa034a2b89f6d9e66c9c1c979e319b47d98259 and energy-agents main
b2705fb8be6a5e22322d9f686eaa149e778f8916 are unchanged. Reuse inspected role,
13 skills and safeguards. EDI checkpoint f4751cccf55ce444e965657841b8e10d517d6436
retained; no connector is used. Company state has no active editor or integration
claim for this work. Prior exact-head CI evidence is retained in the ledger.

## Candidate refresh

Fresh 72-hour discovery covered PV/wind/storage/hydro/grid flexibility, markets,
industrial demand and data-center power; extend to older context only explicitly.

| Candidate | Dates/evidence | Impact, data, tractability and novelty |
|---|---|---|
| Zelestra/Axpo hybrids | Primary announcement 30 December, opened 2 January; future Q1 2029 operation | Strong storage contracting relevance; no operating traces or accuracy data. Newly verified yesterday's lead. Motivates measurement validation without calibrating it |
| China integrated-project connection rules | Secondary report 31 December | High grid/storage relevance, primary text not verified; no numeric instance, defer |
| AI/nuclear load changes | Secondary article 1 January | Data-center flexibility relevance but no primary load trace; defer |
| REE annual mix | Primary search result dated 21 December, estimates from 17 December | PV/wind/demand background, not a new event or storage calibration; defer |
| Sample uncertainty backlog | Gap recorded 1 January; one day old | Selected tractable missing API: independent interval-valued samples with cross-time rate consistency; distinct from constant bias |

Sources:
- https://zelestra.energy/en/news/zelestra-axpo-three-hybrid-agreements-spain
- https://energynews.pro/china-sets-grid-connection-rules-for-projects-combining-generation-and-storage
- https://oenergetice.cz/en/nuclear-power/nuclear-power-in-the-age-of-ai-sudden-load-changes-heat-for-cooling-and-long-term-contracts
- https://www.ree.es/en/press-office/press-release/news/press-release/2026/12/solar-photovoltaic-power-leads-annual-energy-mix-for-the-first-time-with-21-per-cent-generation

Only Zelestra's primary article was opened this run; the others remain discovery
or background. It announces three Spanish hybrid agreements comprising 291 MW
solar and about 1 GWh storage, expected operational Q1 2029. Announced contracts
are not realized delivery. No parameters or economic terms below are calibrated
from this source. No full article copies; raw HTTP response hashes unavailable.

## Decision, method and results

For a storage designer, can uncertain sampled charging power establish compliance
with a cap under a justified absolute continuous slew rate r? Each sample lies
in [l_i,u_i]. Across elapsed UTC time, every feasible path satisfies
L(t)=max(0,max_i(l_i-r|t-t_i|)) <= P(t) <=
U(t)=min_i(u_i+r|t-t_i|). Max/min of these Lipschitz cones remain Lipschitz.
Forward/backward propagation computes these envelopes at all sample times in
O(N). Feasibility is L(t_i)<=U(t_i); on each interval, adjacent propagated cones
suffice. The extremal paths themselves satisfy all sample constraints, so their
positive-part cap-excess integrals are sharp bounds. No probability is assumed.

The reusable typed audit_charge_sample_bands validates ordered sample bands,
propagates constraints, rejects globally incompatible evidence, then calls the
existing slew audits at tightened endpoints. Limits: <=512 source intervals,
existing bounded AC MW/rate/grid contracts and refined duration >=1e-6 h.
Near-infeasible floating-point inputs can be rejected conservatively. Two existing
bounded integrations follow linear-time propagation; other physical constraints
may tighten these bounds. This is not a general stochastic noise model.

MIT synthetic two-hour fixture from 2027-01-02T00:00:00Z: lower [0,0,0] MW,
upper [0.5,2,0.5] MW, cap 0.5 MW, rate 0.5 MW/h. Tightened upper samples
[0.5,1,0.5] give sharp excess [0,0.5] AC MWh. Independent triangle area is
2 h * 0.5 MW / 2 = 0.5 MWh. Raw upper-sample linear interpolation gives 1.5 MWh
but violates the rate; it is a diagnostic baseline, not feasible dispatch.
Rates 0/0.25/0.5/1 MW/h yield upper excess 0/0.25/0.5/1 MWh.

The economic decision remains whether evidence clears a proposed design. There
is no penalty, realized revenue, savings or advantage estimate. The current QML
Engineer executes four registered callbacks plus finish, scripted and offline.
No adapter change is needed. All numerical methods remain in EnerQit. Classical
physical integration only; no quantum-inspired/hybrid/circuit/QPU run.

Run python -m enerqit.charge_sample_bands_study and
MPLBACKEND=Agg python docs/examples/plot_charge_sample_bands.py after installing
extras and requirements/agent-study.txt. Results record actual agent installation,
fixture SHA256, environment, tool trace and test seeds 0–7.

## Retained gaps

Sixteen tests include eight seeded direct global-cone quadratures, nonlocal
infeasibility, zero-rate intersection, invalid inputs and actual agent invocation.
AI-generated implementation/tests are not independent human scientific review.
Inputs are synthetic; licensed synchronized observations and justified accuracy
and continuous-rate bounds remain necessary. Timing uncertainty, drifting bias,
SOC, thermal constraints, commercial terms and stability remain separate problems.
ACER dataset inspection remains unprocessed. No dispatch, merge or deployment.
