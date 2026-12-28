# Local validation — 15 December 2026

626 tests passed, no skips, 88% coverage; one upstream anyio pytest deprecation warning.
Sixteen new tests include independent exponential/ODE references, invalid inputs,
compatibility and actual registered agent invocation. The first run lacked two
optional quantum-export dependencies; installed them and reran the full suite.
Ruff, all 40 offline examples, sdist/wheel and Sphinx -E -a -W --keep-going passed.
Initial gallery links/title underlines were corrected before the successful build.
No project type checker is configured. No physical or remote quantum execution.

Fixture SHA256 a3a8e39ea53aca1fc63678646f1e2481d25314354b5a3af27f121edc3438888e.
Benchmark: EUR44.20683672302591, zero gap against 40*exp(.1), nominal floor
violation 0.09055917006062719 DC MWh. 2/8/64-path single runtimes
0.0044/0.0143/0.1065 seconds; timing includes baselines and audits and is not a
statistical speed comparison. Versions and installed agent commit are in the
benchmark JSON. Test seeds 0..7. AI-authored, no independent scientific approval.
Publication and exact-head GitHub checks are recorded in the PR/provider result;
local validation alone does not advance the publication checkpoint. No merge or deployment.
