# Continuous inventory audit — 17 December 2026

Base checkpoint: PR28 0c4471d8923594c2dd555166732a31736a1ed078.
Default branch: 9095476eb730e580103bca0a85f8a8b267c5f6fc.
Existing role: energy-agents 93aca7194007fde19afef86ab2a8c6f9b76568c4.

## Scientific evidence

47 new tests: independent hand quadratics, DOP853 ODE/event extrema across four
seeds and six loss scales, unequal durations/reserve, constant and zero forcing,
zero capacity, touching bounds, decay product 50, initially stationary response,
4096-interval bound, invalid inputs and actual registered agent execution.
The analytic minimum is -0.15 DC MWh at 0.5 h; mirrored maximum 1.15 DC MWh.
Endpoint-only baseline misses both violations. No quantum-inspired/hybrid run;
classical continuous integration suffices. Extrapolation beyond physical bounds
is diagnostic only, never delivered energy or a savings estimate.

## Local checks

- `python -m ruff check .`: passed.
- `python -m pytest --cov=enerqit`: 690 passed, no skips; 88% overall coverage.
  One environment anyio/pytest deprecation warning; no test failure.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`: 42 examples passed.
- `python -m enerqit.ramp_inventory_study`: passed, actual four tools + finish.
- `python -m build`: source archive and wheel passed.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html`: passed, no warnings/errors.
- No separate type checker is configured by the repository.

Input hash, package versions, installed-agent revision, seeds and results are in
`benchmarks/results/ramp-inventory-20261217.json`. Result hashes are in the ledger.
Tests are independent reference implementations, not independent human approval.
Required CI includes the three Python matrix jobs, packaging/quantum exports,
agent integration and PR documentation build; inspect each published exact head.
Pages deployment is not part of PR delivery. This file records local checks;
publication and GitHub CI evidence belong to the provider result/PR metadata.

## Outstanding gates

No authorized current integration claim. No independent review recorded.
Branch-protection API returns 403 through the existing connection; rulesets
list is empty, which does not establish absence of other protection rules.
Do not merge on unknown requirements. No release or documentation deployment.
Field calibration, nonlinear response, current/thermal constraints, adaptive
control and commercial accreditation remain outstanding. Keep these partitions
for retry rather than advancing them with this bounded audit.
