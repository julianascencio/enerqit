# Retention-path validation — 22 December 2026

Base PR28 72c74ee47591c32d9b135d9ec27a7f4c88633c22; main unchanged at
9095476eb730e580103bca0a85f8a8b267c5f6fc. Agent commit
93aca7194007fde19afef86ab2a8c6f9b76568c4, unchanged scripted four-tool protocol.

Executed successfully:
- `python -m pytest tests/test_retention_audit.py -q`: 16 passed.
- `python -m pytest --cov=enerqit`: 792 passed, 88% overall coverage.
- `python -m ruff check .`: passed.
- `python -m enerqit.retention_audit_study`: passed, trace four tools plus finish.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`: 47 passed,
  including the new gallery.
- `python -m build`: source archive and wheel passed.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html`:
  fresh full documentation/gallery build passed.

One environment anyio/pytest CallSpec2 deprecation warning; no skipped local
tests. No separate configured type-check command. Analytic balances and five
seeded independent ODE references; not independent human scientific review.
All numerical data synthetic. Two-hour discharge: zero-loss baseline passes,
severe .1/hour stress path fails with .08761548 DC MWh terminal deficit.
Actual unserved post-depletion request .08839222 AC MWh; no revenue estimate.
Separate charging test has .1 MWh overflow at zero loss, passes stress loss.
No quantum-inspired/hybrid execution. See research record and benchmark JSON
for limits, hashes, sensitivity, single timings and package versions.

Publication and exact-head GitHub CI must be confirmed by provider result.
No integration claim or independent review; branch protection read returns403.
Do not treat unknown merge requirements as passing. No merge/deployment.
Finite declared retention paths complete; unsampled retention continuum,
calibration, adaptive policies and other recorded limitations remain outstanding.
