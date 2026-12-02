# Selection and resumed checkpoint — 2 December 2026

Main ebbae719c1c69abf49c72dc0aae58fd7f2bee402 now includes PR20 recharge,
PR21 standby and PR22 complete paths. No open PRs at inspection. This contribution
advances their documented coupled standby/recharge gap from 29 Nov (three days old).
Only constant DC auxiliary demand is integrated; proportional loss remains open.

Agent main 02130676bf97949840b9bb716457cf6686b097bc was inspected; QML role, skills,
runner and documentation are unchanged versus previously reviewed 142e941.
Actual execution uses the new pinned commit. No agent adapter/code changes needed.
EDI main c0b71c24cce5cb9244b7d7295cdd40643078c0e4 inspected; generation connector
contract blob 223e8ea0184e7c5224b146b9d91e4fe16ae73f9f unchanged. Those observations
cannot identify DC auxiliary load; no connector or provider data reused.

Freshness search covered PV/wind/storage/hydro/grid/flexibility/markets and
industrial/data-centre power, initially 72h then seven days. No new primary story
with plant calibration justified replacing this substantive backlog item. Dates
below are publication dates, not claims that an event occurred today.

| Candidate and primary evidence | Impact / technical / evidence / tractability / novelty / optimization (1–5 judgment) | Decision |
|---|---|---|
| [NESO 29 Nov report](https://www.neso.energy/document/390856/download), same-day status/forward forecasts | 5/5/4/5/4/5 | Select recharge feasibility backlog; report is context only, not current 2 Dec status |
| [NVE week47](https://www.nve.no/media/20570/2026_47_kraftsituasjonen.pdf), 25 Nov retrospective47/outlook48 | 4/5/4/4/1/5 | Existing water-value work; no duplicate |
| [Scatec solar release](https://www.scatec.com/en/?p=8912), 26 Nov construction/financial close | 4/4/3/3/2/4 | Existing matching; plant contracts unavailable |
| Data-centre energy campus, secondary 1 Dec update to 24 Nov story | 4/4/1/2/2/4 | No verified new primary operating data; do not infer calibration from capacity announcements |

Operator decision: minimize recharge purchases while serving mandatory known AC
requests and continuous DC auxiliary loads. KPI: inventory/power/terminal
feasibility and purchase EUR. Three synthetic elapsed UTC hours starting 2 Dec
00:00Z, constant per-interval forcing. Baselines: nominal no-auxiliary optimization
(a different model, then audited under auxiliaries), late-only permission for the
same physical obligations, and independent small integer enumeration.

All numerical inputs are authored MIT assumptions. No actual savings, revenue,
quantum advantage or field readiness. Raw source bytes unavailable: source hash
null; fixture bytes hashed. No article/dataset redistribution. Sources reused
unchanged when verified; no repeated calibration claim. No source establishes
import permissions or DC auxiliary measurement scope.

Remaining backlog: proportional self-discharge during recharge, uncertain
auxiliaries, operator calibration, coupled multi-path policy. No field-validation
checkpoint advances. Publication/check outcomes recorded on PR/provider result;
failed or unpublished work remains retry work. No authorized integration claim
found in company state; no automatic merge without the required evidence.
