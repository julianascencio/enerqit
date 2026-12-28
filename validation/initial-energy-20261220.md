# Initial-energy uncertainty validation — 20 December 2026

Prior checkpoint da9dd9e6f1b3669b68f0279a75ece1d106d041b8. Main
9095476eb730e580103bca0a85f8a8b267c5f6fc and installed QML agent
93aca7194007fde19afef86ab2a8c6f9b76568c4 unchanged.

18 new tests: analytic discharge/charge energy balances, eight independently
integrated AC ODE references across mixed/interior initial-energy/efficiency
triples, invalid bounds, exclusive inputs, scalar/zero-width compatibility and
actual registered role execution. Full suite: 750 passed, no skips; 88% coverage.
Ruff passed. One environment anyio/pytest deprecation warning. No separate
repository-configured type checker. Package/gallery/Sphinx logs verified below.

Synthetic discharge: scalar initial 1 MWh passes; lower initial .9 fails by .1
MWh. Separate charging case exceeds capacity by .1 MWh at upper initial 1.1.
Positive initial-state coefficient and forcing monotonicity bound the continuum;
finite sampling alone does not. No empirical confidence or realized savings.
Recorded zero-power 1/64/2048 interval timings: .0000905/.0006078/.0168116 s,
one timing each, not worst-case performance. Fixture/result hashes, versions,
agent revision and actual trace retained in benchmark record.

AI-authored tests are independent numerical references, not human scientific
approval. Current integration claim/review absent; protection API returns403,
rulesets list empty. Unknown requirements are not a pass. Exact-head publication
and CI checkpoint belongs to provider result/PR metadata. No merge/deployment.
Retain measured calibration, retention/capacity uncertainty, nonlinear response,
thermal/current limits, adaptive policies and commercial accreditation.

Final verification: 45 gallery examples passed; source archive/wheel build
passed; full Sphinx build with -E -a -W --keep-going passed, no warnings.
No numerical changes after the full test suite.
