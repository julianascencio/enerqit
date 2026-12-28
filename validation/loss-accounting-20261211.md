# Stable loss accounting — 11 December 2026

Continues PR28 at 0df00d146f6626a0a1549f2cbec26a6d4a5d58cb. Agent commit
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged and actually executed through
four registered callbacks plus finish. No live LLM or quantum hardware run.

560 full tests passed, 88% coverage, no skips with the installed agent and quantum
extras. Eleven new 70-digit Decimal references cover free decay and auxiliary
forcing, tiny rates and both sides of the series threshold. The initial focused
run using system Python skipped the optional agent; the final installed-environment
full suite executed it successfully. One external AnyIO deprecation remains.
Ruff, all 36 offline examples, wheel/sdist and clean strict Sphinx/Gallery passed.
No type checker is configured. No checks were suppressed.

Reproduce using the commands in loss-recharge-20261210.md. The new benchmark is
benchmarks/results/loss-recharge-20261211.json, SHA256
1358f3ac629866cb600ae1a53eb7960677af6cda8827cf90eef75585539fc3dd.
The authored synthetic fixture hash remains
dfc096d96c18cf761982883d55ff1551c3e6f053950538dddb45dfd671476451.
Historical results remain untouched. Versions, agent VCS metadata and tool trace
are retained. Source response hashes are unavailable; no articles are copied.

Previously the extreme zero-flow test reported 0; analytic integration reports
1e-14 DC MWh, agreeing with the independent Decimal reference. This has no claimed
commercial significance and does not increase inventory/LP precision. Existing
costs remain unchanged to rounding. Direct integration still uses double precision;
this is not arbitrary-precision dispatch or a guarantee of tiny service feasibility.

Research selection and remaining partitions: research/loss-accounting-20261211.md.
One guarded batch publication is planned; exact published-head CI is recorded in
PR28 and the provider result, not inferred from local results. No current integration
claim or independent approval found; protection reads return HTTP403. No merge,
deployment, release, spending or equipment action.
