# Shared-import losses — 13 December 2026

Parent PR28 head: `515a447c490dae5497e3d047d491cebfb506cd28`.
Main: `9095476eb730e580103bca0a85f8a8b267c5f6fc`.
Agent actually run: `93aca7194007fde19afef86ab2a8c6f9b76568c4`.
This record covers local validation; exact published head and CI are recorded
separately in PR28/provider result. No merge or deployment is implied.

Passed using `.venv/bin/python`:

- `-m pytest tests/test_shared_loss.py tests/test_shared_import.py -q`: 26 passed.
- `-m pytest --cov=enerqit`: 595 passed, 88% coverage, no skips. Eight external
  deprecation warnings: one AnyIO pytest warning and seven pvlib/pandas warnings.
- `-m ruff check .`: passed; `git diff --check`: passed.
- `-m enerqit.shared_loss_study`: passed, four actual registered tool calls plus
  finish; human review required, execution not authorized.
- `ci/run_examples.py --output results/examples`: all 38 examples executed.
- `-m build`: wheel and sdist passed.
- `-m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html`:
  passed with MPLBACKEND=Agg, including gallery execution.
- No required type checker is configured. No dependency change was needed.

Python 3.12.16; NumPy 2.3.5, SciPy 1.17.0, pandas 3.1.2, pvlib 0.16.1.
The benchmark stores versions and installed VCS provenance. Thirteen new tests
include eight independent matrix-exponential threshold calculations, continuous
ODE interior/boundary checks, legacy/None behavior, invalid inputs and real agent
execution with the analytic allocation reference. Initial local implementation
and lint failures were fixed before this final passing validation batch.

All numeric inputs are MIT-authored synthetic stress assumptions, not measurements.
No QPU/circuit/quantum-inspired/hybrid run, real revenue or asset dispatch occurred.
Independent scientific review, field calibration and verified connection rights
remain necessary. No current company integration claim was found; protection reads
return HTTP403. No merge is authorized by these local checks alone.

- `enerqit/data/shared_loss_20261213.json` SHA256 `d5c5bbcd15bc1d563d84d625ab892ff68cdce7eea82047d2379eac0c0ffd29ae`
- `benchmarks/results/shared-loss-20261213.json` SHA256 `6cc01f9151a5d648fa9bef0f2cc44160a717d8b3ec9bf6b05d925789c5584fb2`
