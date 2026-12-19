# Local validation — 16 December 2026

643 tests passed, no skips, 88% coverage; one upstream anyio pytest deprecation warning.
Seventeen new tests cover independent 2D vertex references (seeds 0..7), loss-scenario
coupling, invalid inputs, compatibility, prior setpoint, horizon semantics and actual
registered-agent invocation. Ruff, all 41 offline examples, sdist/wheel and
Sphinx -E -a -W --keep-going passed. No project-required type checker configured.

Fixture SHA256 a12a96f403e8021995c191535cd57bd8fd016f3e53b8b81f0b997d55cb6f17c3.
Benchmark: unrestricted EUR10, constrained EUR55, analytic gap zero, unrestricted
step violation .5 MW. Limits .49 infeasible, .75 cost EUR32.50, 1 cost EUR10.
Recorded 1/8/64-path single runtimes .0034/.0166/.1204 seconds include baselines/audits;
not a statistical speed claim. Versions and installed agent commit are in the saved
benchmark JSON. Discrete charging differences do not certify continuous net-power ramps.
AI-authored code and tests are not independent scientific approval or field validation.

One guarded publication intended; provider result and PR body record the final exact
head and CI outcomes separately. No release/deployment or merge without all gates and
current authorized integration claim. Failed or unpublished work remains retryable.
