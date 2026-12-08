# Selection and checkpoint — 4 December 2026

Main ebbae719c1c69abf49c72dc0aae58fd7f2bee402 unchanged; PR23 auxiliaries and PR24
common path commitments remain open and are not duplicated or imported. This
contribution handles simultaneous assets sharing a gross import limit, unlike
existing shared-export dispatch or alternative-path uncertainty.

Agent 02130676bf97949840b9bb716457cf6686b097bc unchanged: verified contract/13skills
reused, runner/docs fetched again; actual bounded callbacks execute that commit.
EDI c0b71c24cce5cb9244b7d7295cdd40643078c0e4 unchanged: reuse inspected generation
connector contracts. They cannot establish import permissions; no connector reused.

Fresh 72-hour search covered solar/wind/storage/hydro/grids, flexibility, markets,
industrial demand and data-centre power. Publication dates differ from underlying
event/observation periods. Scores are judgment, 1..5, ordered business/technical/
evidence/tractability/repository novelty/optimization relevance.

| Candidate | Evidence and dates | Scores | Decision |
|---|---|---|---|
| Brownfield battery connections | [Ember original analysis](https://ember-energy.org/latest-insights/battery-storage-is-plugging-in-at-a-third-of-britains-retired-coal-power-sites/),3Dec, project status Nov2026 | 5/5/4/5/4/5 | Select bounded shared-import planning; no real connection calibration |
| US summer demand and generation | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68564),3Dec, Jun-Sep observations and 2027 outlook | 5/4/5/3/2/4 | Aggregate demand does not identify plant constraints; existing adequacy work |
| Norway industry/DC exposure | [DNV](https://www.dnv.com/news/2026/norway-electricity-demand/),2Dec, outlook to2060; prior verified unchanged source reused | 5/5/4/3/3/5 | Contract assumptions missing; retain backlog |
| Kyushu battery operation | [secondary4Dec](https://energynews.pro/en/tekoma-energy-hands-tokyo-gas-market-operation-of-two-kyushu-batteries) | 4/4/2/3/2/4 | No verified primary dispatch terms; do not infer them |

Operator decision: minimize recharge purchase EUR while delivering all known
asset obligations over consecutive UTC intervals. Gross import is the sum of
charging power, not net exchange after exports; independent inventories cannot
share energy. Required evidence for practical use: signed import permissions,
asset power/energy/efficiency and service timing, measured auxiliary loads.
News supplies none of that calibration. All numerical inputs are authored MIT
synthetic assumptions. No third-party observations copied. Source-byte hashes
unavailable; fixture bytes hashed. Unit efficiency is an illustrative benchmark,
not measured BESS performance. Nonunit conversion/fractional intervals are tested.

Baselines: independent asset LPs (omit site constraint) and exact enumeration on
six small integer cases. Independent total EUR2 is infeasible at the shared cap;
coordinated EUR11 respects it. No realized revenue/savings or quantum advantage.
Sensitivity changes site cap; scaling varies assets 2/8/32. Classical LP suffices.

Retain unprocessed: net point-of-connection flow model, measured connection terms,
forecast uncertainty, auxiliary coupling after PR23 review. No field checkpoint
advances. No authorized integration mission found. Publication/check outcomes
recorded on PR/provider result; unresolved review/protection access remain blockers.
