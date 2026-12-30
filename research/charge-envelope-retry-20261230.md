# Charging-envelope validation retry — 30 December 2026

Resume PR29 at bc99b5995c56de4c93a1a3f603727dcefc129ab2. Main remains
97fa034a2b89f6d9e66c9c1c979e319b47d98259; energy-agents main remains
b2705fb8be6a5e22322d9f686eaa149e778f8916. Reuse verified unchanged role,
13-skill contract, numerical methods, source evidence and fixture. Company state
has no active EnerQit editor or integration claim. No new adapter/connector.
EDI capability checkpoint f4751cccf55ce444e965657841b8e10d517d6436 remains
unused; no external observations acquired.

## Priority and candidate refresh

Fresh 72-hour searches covered PV/wind/storage/hydro/grid flexibility, markets,
industrial demand and data-center power. No quantitative search claim below is
adopted as verified evidence or calibration. Prior primary CEN24December context
is now six days old; the one-day-old failed validation partition takes priority.

| Candidate | Publication versus event | Decision |
|---|---|---|
| Charging uncertainty validation | PR29 published29December; CEN primary24December | Selected retry: substantive method already implemented; unblock reproducible agent invocation rather than duplicate it |
| Spain renewable curtailment | Secondary30December, annual2026 claim | High investment relevance; primary APPA/REE definitions and data still required; backlog |
| GB wind/hydro curtailment | Dashboard30December, provisional29December data | High grid/flexibility relevance; source licensing and settlement definitions unverified; backlog |
| Battery November revenues | Article29December about November | Economic relevance, retrospective aggregated trading results; no reusable calibrated asset constraints; backlog |
| Data-center demand reporting | Search surfaced freshly, article11December | Outside seven-day window; primary proposal and data contract verification required; no new numerical study |

Discovery URLs (not independently validated source claims):
- https://energynews.pro/spain-curtails-around-25-of-its-renewable-potential-in-2026
- https://www.ukgrid.info/renewables
- https://www.ess-news.com/2026/12/29/battery-revenues-in-november/
- https://www.industrialinfo.com/news/article/us-plans-to-mandate-that-data-centers-report-their-power-demand--365480

## Implementation

The Python core matrix installed only .[dev], but the new agent test correctly
required energy-agents. Install requirements/agent-study.txt in each core matrix
job, retaining all tests and existing packaging/integration jobs. The exact
pinned Git dependency is the same one used by the integration job. No numerical
method, data assumption, tolerance, fixture or scientific result changes.

The existing synthetic case remains nominal zero versus envelope[0,1/60]ACMWh,
indeterminate under the declared continuous power band. No probabilities,
observed accuracy, penalty, realized revenue or quantum advantage. Methods are
classical monotone-envelope integration; no quantum-inspired/hybrid execution.
Continuous containment, calibration, licensed measurements, physical/commercial
constraints and independent review remain unresolved. Source hashes are not
available for discovery search snippets; no article bodies copied.

Required validation and fresh exact-head CI are recorded separately. Advance
only completed validation/publication partitions. No merge without current
integration claim and all exact-head evidence gates. No deployment or release.
