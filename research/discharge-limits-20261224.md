# Discharge output limits — 24 December 2026

Resume verified PR28 head 23045790499a89ca7cec05bd6bad6caa2eecabea. Main remains
9095476eb730e580103bca0a85f8a8b267c5f6fc; energy-agents main remains
93aca7194007fde19afef86ab2a8c6f9b76568c4. Reuse unchanged role, 13 skills,
registered external-study tools and safeguards. No active EnerQit editing mission
or integration claim found in company-state. No EDI connector reused; capability
inspection checkpoint f4751cccf55ce444e965657841b8e10d517d6436 retained.

## Evidence comparison

Fresh searches covered the previous 72 hours across PV, wind, storage, hydro,
grids, flexibility, markets, industrial and data-center electricity. Older
sources below are explicitly dated, including one previously recorded source gap.

| Candidate | Publication versus event | Impact, evidence, tractability and novelty decision |
|---|---|---|
| Cappeln battery acquisition | JLL primary announcement 21 December; transaction closed by announcement, exact closing day unspecified. Secondary coverage 24 December is not a new event. | Separate MW and MWh design ratings motivate a high-value power-versus-energy screening question. No operating traces. Selected to advance the one-day-old output-limit gap; avoids duplicating existing constant firm-power optimization. |
| ERCOT data-center demand | Primary reports 10 December, 14 days old; new secondary coverage does not change underlying date. | Material grid/industrial demand, but no licensed facility load trace established. Forecast/connection questions need additional data; defer. |
| Tarnita hydro storage | Secondary publication 24 December; primary transaction details not verified. | Potential storage/adequacy impact, but hydrology, head and cost inputs missing. Defer rather than invent calibration. |
| German generator/storage grid fees | Secondary publication 24 December; primary rule text and applicability not verified. | Potential commercial impact, but tariff implementation would be unsupported. Retain verification gap. |
| ENTSO-E Winter Outlook | Primary publication verified as 13 November, 41 days old. | Resolves previously recorded publication-date gap. Broad PV/wind/hydro/grid context; existing adequacy work overlaps. Retain as background, not new news or battery calibration. |

Primary sources:
- JLL: https://www.jll.com/en-uk/newsroom/axpo-acquires-99-mw-ready-to-build-cappeln-battery-storage-project
- ERCOT: https://www.ercot.com/news/release/12102026-ercot-publishes-data
- ENTSO-E: https://www.entsoe.eu/news/2026/11/13/entso-e-winter-outlook-2026-2027-europe-is-prepared-some-risks-remain-in-specific-areas/

Unverified candidate leads, not factual/calibration inputs:
- https://www.thediplomat.ro/2026/12/24/hidroelectrica-and-edf-power-solutions-take-a-strategic-step-for-the-energy-security-of-romania-and-the-region-by-establishing-tarnita-hydro-storage/
- https://energynews.pro/germany-makes-power-producers-and-storage-operators-pay-for-the-grid

Source response hashes unavailable; exact URLs and publication dates retained.
No articles copied. Only authored synthetic fixture and result bytes are hashed.

## Question and method

A battery designer screens a fixed service request before selecting converter
power and usable storage energy. Over consecutive elapsed UTC intervals, how much
AC energy is delivered under a declared output-power limit, and how much is
unserved due to clipping or subsequent exhaustion? KPI: requested/delivered/unserved
AC MWh, first exhaustion hour and remaining usable DC MWh. Economic objective:
avoid buying additional MWh to address a power bottleneck; no capex optimum,
settlement, tariff or realized revenue is estimated.

Extend the existing typed discharge_survival API with optional interval-aligned
nonnegative AC MW limits. None retains prior behavior. Actual pre-exhaustion
power is min(request, limit), including in the exact standing-loss energy ODE.
Clipping therefore changes exhaustion time, not just output after integration.
Bounds remain 1..4096 intervals, positive elapsed hours, bounded nonnegative
power/energy/loss and explicit efficiency/reserve. No recharge or restart.

Shortfall uses a declared power-first convention: (request-capped)*hours is
power-limited energy over the full horizon; capped*hours-delivered is the remaining
exhaustion shortfall. Their sum equals total unserved energy without double counting,
even after shutdown. This is not unique causal attribution or a settlement rule.
Post-shutdown reserve and auxiliaries remain outside the model.

## Actual results and interpretation

Synthetic MIT inputs; no observations or project-derived calibration. UTC start
2026-12-24T00:00:00Z. Unit efficiency and zero losses/auxiliaries are engineered
assumptions, with nonzero cases covered by independent event-ODE tests.

| Case | Requested AC MWh | Delivered | Power shortfall | Exhaustion shortfall | Terminal usable DC MWh |
|---|---:|---:|---:|---:|---:|
| 2 initial DC MWh, 1 MW for 1 hour, unlimited | 1 | 1 | 0 | 0 | 1 |
| Same, .4 MW cap | 1 | .4 | .6 | 0 | 1.6 |
| .5 initial DC MWh, 1 MW for 2 hours, .5 MW cap | 2 | .5 | 1 | .5 | 0 |

The last case exhausts after one hour. First two cases never exhaust. More MWh
alone cannot cure the .4 MW case. Cap sensitivity 0/.25/.5/1 MW gives shortfall
1/.75/.5/0 AC MWh. Existing no-cap behavior is the ablation/baseline. Independent
SciPy event-ODE references across eight deterministic seeds verify loss, reserve,
auxiliary and efficiency effects. Single 1/64/4096 interval timings approximately
.060/.299/9.978 ms illustrate resource bounds only, not a speedup or worst-case claim.

The actual generic QML role executes inspect_evidence, benchmark_methods,
assess_sensitivity, prepare_handoff and finish in scripted mode. Package metadata
confirms agent commit above. Classical physical integration suffices; no
quantum-inspired, hybrid, circuit or QPU execution. No new adapter or agent PR.
Results and versions: benchmarks/results/discharge-limits-20261224.json.

## Reproduction and retained gaps

Run python -m enerqit.discharge_limits_study after installing .[dev,docs] and
requirements/agent-study.txt; then MPLBACKEND=Agg python docs/examples/plot_discharge_limits.py.
Installation is networked; ordinary execution is offline.

Next obtain licensed converter ratings and synchronized AC/DC/BMS test traces.
Declared limits do not model voltage/current/temperature. Measured calibration,
unsampled retention trajectories, changing capacity, adaptive policies,
recharge/restart, commercial accreditation and independent review remain open.
AI-authored numerical-reference tests are not independent human review. Only this
bounded partition and source-date gap advance; failed/unpublished work stays for retry.
