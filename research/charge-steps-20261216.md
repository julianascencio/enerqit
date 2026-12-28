# 16 December 2026: discrete charging commitments

## Checkpoint and evidence selection

Resumed PR28 at ec6f3f7b5ab9721259331d07f77e45a9edd5c313; main remains
9095476eb730e580103bca0a85f8a8b267c5f6fc and energy-agents main remains
93aca7194007fde19afef86ab2a8c6f9b76568c4. Reused verified unchanged role,
13 skills and registered tool contracts. No active EnerQit worker/integration
claim in current company state. Missing local checkout recovered by cloning;
certificate failure resolved using the environment CA bundle, without disabling
TLS verification. No EDI connector reused; retain capability inspection at
f4751cccf55ce444e965657841b8e10d517d6436. No duplicate PR or agent integration PR.

Fresh searches covered PV/wind/storage/hydro/grids/flexibility and electricity,
industrial/data-center demand in 72 hours, extending to seven days for dates.

| Candidate | Publication versus event evidence | Impact, tractability and selection |
|---|---|---|
| [NIB Danish battery financing](https://www.nib.int/news/nib-finances-battery-energy-storage-systems-in-denmark) | Primary release 14 Dec; [loan record](https://www.nib.int/loan/bmedf-aps-86829) dated 11 Dec. Both opened | High storage/flexibility relevance, four-site portfolio; no controller limits or dispatch data. Retain commercial/operational calibration gap; used as context only |
| [Qair Polish storage supply](https://www.qair.energy/qair-signs-for-200-mw-800-mwh-of-battery-storage-in-poland-and-scales-its-european-storage-portfolio/) | Primary release opened: 10 Dec, despite 15 Dec secondary coverage; refers to 2024 capacity auction | High storage/renewables integration relevance; nominal capacities and contract announcements cannot calibrate operating limits. Existing duration/adequacy examples overlap |
| [US demand and gas-to-nuclear](https://www.reuters.com/business/energy/surging-us-power-demand-bolsters-gas-to-nuclear-strategy--reeii-2026-12-15/) | Secondary report indexed 15 Dec; cited EIA data older, primary engineering inputs not verified here | High data-center/industrial demand relevance, low immediate tractability for a calibrated new quantum/optimization case; retain primary-data gap |
| Charging-transition backlog | Ramp limitations explicitly retained 15 Dec, one day old | Selected bounded partition: discrete charging-setpoint changes. Reusable sparse constraints, independent small-instance reference and clear purchase-cost consequence. Does not complete continuous ramp/thermal/current modeling |

## Decision and implementation

Before service, a storage engineer commits one charging vector to minimize purchase
EUR subject to inventory, charging permission and discrete charging-change limits.
charge_step_limit_mw[t] bounds abs(q[t]-q[t-1]), q[-1]=previous_charge_mw.
Units are MW per boundary, independent of elapsed interval duration. No
post-horizon transition is imposed. These constraints do not limit net discharge
changes or represent a physical continuous ramp. Do not infer grid-code compliance.
Sparse paired inequalities add O(n) storage/rows. Successful output separately
audits step differences. Previous setpoint requires explicit limits. Shape,
finite/nonnegative and bounded-value validation applies before feasibility exits.
The optional None default preserves existing behavior and public output schema.
Individual path optima relax step limits as well as common-control restrictions;
they remain optimistic bounds and must not be presented as implementable policies.

Numerical methods remain in EnerQit. Existing generic QML Engineer executes four
registered callbacks plus finish (scripted, not LLM). No new role or adapter.
The offline gallery covers context, explicit UTC alignment, API/trace, benchmark,
figures, sensitivity, independent evidence and practical next action.

## Synthetic inputs and results

MIT-authored assumptions, not NIB/Qair observations: three consecutive one-hour
UTC intervals starting 16 Dec 00:00Z; discharge [0,0,1] AC MW; charging permission
[2,2,0] MW; price [10,100,0] EUR/MWh; capacity 2 usable DC MWh; initial zero;
unit efficiencies; no losses/auxiliaries. Previous charging zero, limits .5 MW.
Unrestricted [1,0,0] costs EUR10 but exceeds the step bound by .5 MW.
With q0<=.5 and q1<=.5 (because q2=0), energy requires both equal .5; cost EUR55.
The EUR45 additional purchase is not expected cost, realized savings or revenue.
At .49 MW the service is infeasible; .75 MW gives EUR32.50; 1 MW gives EUR10.
Zero-limit ablation is infeasible. Negative prices remain outside the API.

Eight seeded independent references enumerate 2D feasible-polygon vertices
without an LP solver, covering prior setpoint, nonunit efficiency, unequal
hours and infeasibility. Additional checks cover loss-scenario coupling,
single-interval/no-implicit-shutdown semantics, invalid inputs, compatibility
and actual role invocation. Scaling duplicates 1/8/64 paths with three intervals;
single timings include baselines/audits, not statistical speed or realism claims.
No test of the full 4096-entry bound. Classical LP suffices; no quantum-inspired,
hybrid, circuit or QPU execution in this case.

## Reproduction and limitations

Install `pip install -e '.[dev,docs]' -r requirements/agent-study.txt`, then
`python -m enerqit.charge_steps_study` and
`MPLBACKEND=Agg python docs/examples/plot_charge_steps.py`.
Dependency installation requires network; ordinary runs are offline/key-free.
Fixture SHA256, seeds, package versions, installed-agent commit and actual trace
are in benchmarks/results/charge-steps-20261216.json. Source response hashes are
unavailable/null; source bodies and third-party observations are not copied.
AI-authored code/tests/docs do not constitute independent scientific approval.

Next obtain controller limits and establish transition timing; separately model
and validate continuous net-power response, thermal/current constraints and
import rights. Retain measured calibration, arbitrary efficiency/reserve
uncertainty, adaptive information sets, net connection/internal sharing and source
gaps. Only discrete charging-step partition is complete. Validation is recorded
in validation/charge-steps-20261216.md. Publication/CI checkpoint is the provider
result exact SHA; no merge without all gates and current integration claim.
No release, deployment, paid quantum jobs, equipment action or third-party contact.
