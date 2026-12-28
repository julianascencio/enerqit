# Common-path loss recharge — 12 December 2026

Base main: `9095476eb730e580103bca0a85f8a8b267c5f6fc`.
Resumed PR28 head: `5b619415248b8edf855c83721512cb26875d4acb`.
Agent actually executed: `93aca7194007fde19afef86ab2a8c6f9b76568c4`.
Local branch: `review/common-loss-20261212`; validated batch publication is
separately recorded by the exact GitHub head and provider result. This file
records local evidence, not a claim that main or deployed documentation changed.

## Checks actually passed

- `python -m ruff check .`: passed.
- `python -m pytest tests/test_common_loss.py tests/test_common_recharge.py -q`:
  37 passed; includes 22 new tests and actual agent invocation.
- `python -m pytest --cov=enerqit --cov-report=term-missing`: 582 passed,
  88% aggregate coverage, no skips in this installed environment. One external
  AnyIO pytest-plugin deprecation warning; no failing tests.
- `python -m enerqit.common_loss_study`: passed, all four registered research
  tools plus finish completed; execution_authorized=false, human review required.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`:
  all 37 examples executed successfully, including both new figures.
- `python -m build`: wheel and sdist built successfully.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html
  docs/sphinx/source docs/_build/html`: passed, all source pages rebuilt;
  unchanged gallery MD5 cache reused after the separate full example execution.
- `git diff --check`: passed. No repository-required type checker is configured.

Commands used `.venv/bin/python`, with dev/docs/quantum and pinned agent installed.
Python 3.12.16; NumPy 2.3.5; SciPy 1.17.0; pandas 2.2.3; pvlib 0.16.1.
Exact package provenance and numerical outputs are in the dated benchmark.

## Scientific evidence

Independent state elimination with matrix exponentials and exhaustive polygon
vertex enumeration validates 12 seeded nonuniform continuous LPs with all path
constraints intersected, not independently optimized. ODE replay samples interior
states for every path. Edge/regression cases cover zero physics/backward audit
compatibility, duplicate/single paths, finite-set infeasibility despite individual
feasibility, auxiliary-only obligations, physical-reserve losses and bad inputs.
The fixture-specific hand reference agrees with EUR14.364144043375399 to floating-
point precision. Perfect-foresight costs and the physically infeasible unaware
plan are labeled separately. No quantum or field experiment was run.

## Data, hashes and limits

All numeric data are authored MIT synthetic stress inputs. The 2%/hour continuous
loss rate is not a calibrated typical battery value. Source pages are contextual,
not input observations; response hashes unavailable, recorded null. No empirical
probabilities, field validation, hardware execution, realized revenue or human
review is claimed. Known physics is identical across declared paths. Adaptive
recourse, omitted paths, thermal/ramp/current limits and shared connections remain
outside this model.

- `enerqit/data/common_loss_20261212.json` SHA256: `e0e90803456b18cf2f632d1cbf504aaf33d6ca0ca20fdf5a78d6f5a33aa201a5`
- `benchmarks/results/common-loss-20261212.json` SHA256: `c81434ffa4211b388284981b002752b137dd4c6e9aa2dafc36ad4fbaa40f6848`

No integration claim is present. Required independent review/protection evidence
must still be checked before any merge. CI publication status belongs to the
exact published head, not this local validation checkpoint.
