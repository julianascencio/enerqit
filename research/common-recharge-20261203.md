# Selection and checkpoint — 3 December 2026

Main ebbae719c1c69abf49c72dc0aae58fd7f2bee402 unchanged. PR23 head
b3f6cfa79f0be3ce9850d00dd340e65c1de8565c unchanged and left untouched. Its auxiliary
integration remains proposed, not a merged capability. New work starts from main
and advances the finite-path recharge gap recorded 30 November (three days old).

Agent main 02130676bf97949840b9bb716457cf6686b097bc unchanged; role, 13 skills,
runner and safeguards reused by verified commit and runner/docs re-read. Actual
registered study execution uses this commit. No agent repository edit needed.
EDI main c0b71c24cce5cb9244b7d7295cdd40643078c0e4 unchanged: reuse inspected
connector contracts at this commit. Generation observations do not define service
paths or commitment timing; no connector is reused.

Fresh 72-hour searches covered PV/wind/storage/hydro/grids/flexibility, markets,
industrial demand and data centres. Scores are judgment, 1..5, in order business,
technical, evidence, tractability, novelty, optimization relevance.

| Candidate | Dated evidence | Scores | Selection |
|---|---|---|---|
| Common reserve recharge commitment | [NESO](https://www.neso.energy/document/391026/download), published2Dec, same-day status/forward forecasts | 5/5/4/5/4/5 | Select source-backed backlog; context only, no service calibration |
| Norwegian industrial power exposure | [DNV](https://www.dnv.com/news/2026/norway-electricity-demand/), published2Dec, outlook to2060 | 5/5/4/3/3/5 | New primary evidence, but site contracts and decision inputs absent |
| US demand/market change | [EIA](https://www.eia.gov/electricity/monthly/update/print-version.php), released24Nov, September observations | 4/4/5/3/2/4 | Nine-day-old release outside preferred window, avoid labeling current event |
| Texas data-centre grid limits | [secondary2Dec](https://thetexasdispatch.com/ercot-batch-zero-data-centers-gas-generation-private-network/) | 4/4/2/2/3/4 | Primary plant constraints not verified; no calibration inferred |

Question: can a reserve operator choose one open-loop charging vector before the
mandatory service path is known, minimizing purchases while respecting import,
DC inventory, conversion and terminal bounds on every declared path? Four UTC
hours, deterministic synthetic inputs. Independent per-path optima relax the
information constraint and are not implementable common policies. Six independent
integer enumeration references quantify zero objective gap on small instances.
A separate example shows individual feasibility does not imply common feasibility.

All numerical inputs are authored MIT; news is not calibration. No source bytes
are redistributed; response hashes unavailable, explicitly null. Fixture hash,
versions, seeds, actual tool trace and timings accompany the benchmark. No actual
savings, quantum advantage or statistical confidence is asserted. Classical LP
is sufficient; no heuristic quantum-inspired comparison is forced.

Remaining: calibrated paths, unseen-path stress support, adaptive information sets,
auxiliary/proportional-loss coupling after review of PR23. No field checkpoint
advances. Publication and checks are recorded on PR/provider result; unresolved
review and integration requirements remain retry work. No automatic merge.
