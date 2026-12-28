# Efficiency-box validation — 19 December 2026

Prior checkpoint da7b64886fcf1726939bc0aea38c23cce4e64b94. Main
9095476eb730e580103bca0a85f8a8b267c5f6fc and installed QML agent
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged.

18 new tests passed: analytic floor/overflow references, eight independently
integrated AC ODE cases with mixed/interior efficiency pairs, invalid/degenerate
bounds and actual registered role execution. The continuum claim rests on the
positive-kernel ordering argument documented in the API/research record, not
finite sampling. Full suite: 732 passed, no skips; 88% coverage. One environment
anyio/pytest deprecation warning. Ruff passed. No separate configured type checker.
All 44 gallery examples passed. Source archive/wheel build passed. Strict Sphinx
(-E -a -W --keep-going) initially caught one short heading underline; corrected
before publication, full rebuild passed without warnings. No numerical changes
after full-suite validation.

Actual synthetic results: nominal .9 efficiency minimum .022222 MWh passes;
box [.8,1] minimum -.0125 fails. Separate constant charging case has .1 MWh
upper violation at maximum efficiency. Runtime for 1/64/2048 zero-power intervals:
0.0000946/0.001290/0.021230 seconds in the recorded run, single timings only.
This is not worst-case performance, empirical uncertainty or realized savings.
Fixture/results hashes, environment and installed-agent revision are retained.

AI-authored code/tests are independent numerical references, not human scientific
approval. Current integration claim and independent review absent; protection API
returns403, ruleset list empty. Unknown requirements are not a pass. Exact-head
publication/CI checkpoint belongs to provider result and PR metadata. No merge,
release or deployment. Retain all unprocessed physical/calibration/control gaps.
