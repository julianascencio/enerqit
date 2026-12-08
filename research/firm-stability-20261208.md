# Checkpoint — 8 December 2026

EnerQit main ebbae719c1c69abf49c72dc0aae58fd7f2bee402, agent
02130676bf97949840b9bb716457cf6686b097bc and EDI
c0b71c24cce5cb9244b7d7295cdd40643078c0e4 unchanged. Reuse verified architecture,
role/13 skills, safeguards and connector inspection. No EDI connector/data reused.
PR23–27 unchanged. Continue own PR27 head 46085ca51dd103fc5d988fc9eb07c6afb1256873
in isolated worktree; no active EnerQit worker/integration claim found in company
state. One guarded non-force publication, no new duplicate PR.

Fresh 72-hour broad searches covered PV/wind/storage/hydro/grids, flexibility,
markets, industrial demand and data-centre power. Candidate judgments, 1–5 in
order impact/technical/evidence/tractability/novelty/optimization:

| Candidate | Dates and evidence | Scores | Decision |
|---|---|---|---|
| LDES firm commitment numerical reliability | Ofgem 4 Dec, four days old, primary reverified | 5/5/5/5/4/5 | Select reproduced correctness defect in pending PR27 |
| Germany renewable share/drought | Secondary 7 Dec estimates; no primary calibration verified | 4/4/2/3/3/4 | Defer |
| Ontario multi-utility flexibility | Secondary 2 Dec, six days old; no operational contract verified | 4/5/2/3/4/5 | Defer |

Source: https://www.ofgem.gov.uk/press-release/ofgem-gives-green-light-first-wave-long-duration-electricity-storage-projects
The 7 December secondary LDES stories repeat the 4 December event; not new news.
The approval is subject to conditions, not operating-performance evidence.
Advance scientific validity of the existing case rather than inventing calibration.

Reproducer on old head: 1e9 initial/terminal DC MWh, 1e-6 hour, 1e-6 MW bound,
no loss/auxiliary/recharge and unit efficiency returns positive 1e-6 MW. Exact
energy balance requires zero. The 1e-12 MWh withdrawal disappears when two large
floating-point inventory trajectories are subtracted. This is a deliberately
extreme synthetic numerical test, not a realistic asset specification.

Replace that subtraction with a direct unit-power response using existing standby
transition coefficients. Intersect the response with inventory margins and the
power bound. Tests use exact rational lossless accounting and equal-terminal
cases over multiple scales; ordinary physical and scenario results must persist.
No quantum method is relevant. This prevents a false feasible commitment; no
monetary effect is estimated. Double-precision input/margin limits remain explicit.

All inputs authored MIT synthetic. No external dataset/articles copied; raw
source-response hash unavailable. New fixture hash/environment/agent trace in
benchmark record. Retain empirical calibration, thermal/head dynamics, recharge,
settlement, independent review and merge authorization gaps for future work.
