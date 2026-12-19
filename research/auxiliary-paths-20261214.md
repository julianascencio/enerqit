# 14 December 2026 — joint auxiliary and service scenarios

## Checkpoint and candidate comparison

Resume PR28 at `f63dec3b1ee3829fb3af3c4897f4b60298ccda91`. Main remains
`9095476eb730e580103bca0a85f8a8b267c5f6fc`, energy-agents main remains
`93aca7194007fde19afef86ab2a8c6f9b76568c4`. Reuse verified unchanged role/13
skills/tool contracts and prior EDI inspection at
`f4751cccf55ce444e965657841b8e10d517d6436`; no data connector reused. The actual
existing QML Engineer runs four registered callbacks plus finish. No agent PR.
Current company state showed no active EnerQit worker/integration claim. An initial
local environment recovery timeout resolved; no work/checkpoint was lost.

Fresh searches cover PV, wind, storage, hydro, grids, flexibility, markets,
industrial and data-center demand over 72 hours, extending to seven days to
verify primary dates. No article/paper bodies or observed datasets are copied.

| Candidate | Publication versus event | Impact and technical relevance | Evidence/data, tractability and novelty decision |
|---|---|---|---|
| [Alight Eurajoki BESS](https://www.alight-energy.com/alight-adds-30-mw-battery-to-solar-park-in-finland/) | Primary publication 10 Dec; construction started, operation targeted Q4 2027. Secondary coverage 13 Dec is not commissioning | High co-located PV/storage and scarce connection relevance | Primary developer source opened; shared connection does not establish import rights or auxiliary calibration. Existing shared-import/export work overlaps. Retain field-data gap |
| [NESO status report](https://www.neso.energy/document/391596/download) | Dated 13 Dec, forecast next 24h and prior-day market summary are distinct | High wind/PV forecast, grid margin and flexibility relevance | Primary report opened. Aggregate charts are not battery scenarios or licensed site time series. Do not digitize imprecise plot values into calibration. Existing forecasting/reserve methods overlap |
| [Pacifico Oita financing / Aurora advisor statement](https://prtimes.jp/main/html/rd/p/000000014.000167879.html) | Indexed issuer release 7 Dec describes construction 30 Nov; secondary 13 Dec coverage is later | Storage economics/financing relevance | Issuer-distributed search text found; direct retrieval failed. No full financial inputs or measured dispatch; retain retrieval/calibration gap, no new revenue model inferred |
| Uncertain auxiliary profiles | Explicit backlog 2 Dec, 12 days old | Affects both storage depletion and overflow under fixed charging commitments | Selected: finite joint scenarios extend the already-tested common-control LP, independent affine references are available, no duplicate PR. Disclose backlog age rather than invent news |

## Decision and implementation

Before auxiliary/service realization, choose one AC charging vector minimizing
purchase EUR that satisfies usable DC energy bounds in every declared joint
scenario. Add optional `auxiliary_paths_dc_mw`, same shape as service paths,
mutually exclusive with `auxiliary_dc_mw`. Rates, efficiencies and physical reserve
remain known/common. Existing shared-profile calls retain their behavior. The
solver intersects every scenario's capacity/floor/terminal constraints, not only
the scenario with maximum consumption. Individual optima remain information-
relaxed bounds. No adaptive controls or empirical probabilities are introduced.

Numerical methods remain in EnerQit. The new offline fixture/gallery and actual
registered-agent study reuse established scientific/Sphinx-Gallery conventions.
Preprocessing is explicit alignment of consecutive UTC intervals. No ML fitting.
No extra dependency or lock change is needed.

## Results and independent evidence

MIT-authored synthetic fixture starts 2026-12-14T00:00Z: two one-hour intervals,
identical [0,1] AC MW service paths, DC auxiliary profiles [0,0]/[.1,.1], usable
capacity 1.3 MWh, initial/terminal minimum zero, import permission [2,0] MW, unit
efficiencies, zero standing loss and price 40 EUR/MWh. None is observed project
data. Auxiliaries of .1 MW are illustrative, not calibrated battery performance.

High-auxiliary terminal floor requires q>=1.2 MW, while the low-auxiliary first
boundary requires q<=capacity. At capacity 1.3, the optimum costs EUR48; nominal
zero-auxiliary planning costs EUR40 but violates the high-auxiliary requested
energy floor by .2 DC MWh. EUR8 is extra modeled purchase for the declared guarantee,
not expected cost, realized savings or unserved AC energy. At capacity 1.1 both
scenarios are individually feasible but no shared schedule exists. A high-auxiliary-
only shortcut would miss overflow in the low-consumption case.

Eight seeded independent references propagate states with matrix exponentials,
intersect affine lower/upper intervals and verify feasible interior trajectories
using ODE integration. One seeded case is independently infeasible. Tests include
nonunit efficiencies, unequal durations, standing losses, physical reserve,
malformed/negative/nonfinite auxiliaries, mutual exclusion, shared-input equivalence
and actual role invocation. Sensitivity varies capacity and auxiliary magnitude;
scaling uses 2/8/64 scenarios, two intervals, one local timing each. The 4096-entry
limit is not benchmarked. All methods are classical; no quantum-inspired, hybrid,
circuit or QPU execution, advantage or field-performance claim.

## Remaining work and publication boundaries

This completes finite joint auxiliary/service scenarios only. Retain measured
calibration, arbitrary parameter uncertainty, adaptive information sets, net
connection/internal sharing, thermal/ramp/current constraints, hydro-head modeling,
commercial accreditation and independent review. Next measure DC auxiliary demand,
approve joint paths and commitment timing, verify import rights, then prospectively
validate. Source HTTP hashes are unavailable (null), distinct from fixture hashes.
AI-generated code/tests/docs do not substitute for independent scientific approval.
One validated batch updates PR28 with exact-head guard. Publication and CI are
recorded separately in the PR/provider result; no merge without all gates and a
current integration claim, no deployment or release.

## Local validation, 14 December 2026

- Full suite: `python -m pytest --cov=enerqit`: 610 passed, 88% coverage;
  eight upstream warnings (one anyio pytest deprecation and seven pvlib pandas
  deprecations), no skips in this installed-agent environment.
- `ruff check .`: passed. No project-required type checker is configured.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`: all 39 passed.
- `python -m enerqit.auxiliary_paths_study`: passed; actual role trace and environment
  saved in `benchmarks/results/auxiliary-paths-20261214.json`.
- `python -m build`: source distribution and wheel built.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html
  docs/sphinx/source docs/_build/html`: passed, including gallery.
- Seed 7 independently has an empty feasible intersection; its regression checks
  infeasibility. The initial test incorrectly assumed every seeded case feasible;
  that assumption was corrected before the successful full run.

Fixture SHA256: `05f16c0ac94792a1a69c0c970e55e3f534a2cd59207e8313005920724f8de1f6`.
The saved benchmark records eight test seeds, package versions and the installed
agent VCS commit. Its reference objective gap is 7.1e-15 EUR (roundoff). Recorded
2/8/64-scenario local runtimes are 0.0061/0.0187/0.1660 seconds, including individual
baselines and audits; one run each, not a statistical speed benchmark.

GitHub CI, publication, independent review and any merge remain separate from
these local results. Failed/unpublished partitions must be retried; the provider
result records the final published SHA rather than assuming this local batch is
on main. No integration claim was present; branch-protection visibility is restricted.
