# Discharge survival validation — 23 December 2026

Base PR28 c810286e5fd71d79de8752f289599630d94876b4; main unchanged at
9095476eb730e580103bca0a85f8a8b267c5f6fc. Installed generic agent commit
93aca7194007fde19afef86ab2a8c6f9b76568c4 verified from package metadata.

Actually passed:
- Targeted pytest tests/test_discharge_survival.py: 20 tests.
- Full `python -m pytest --cov=enerqit`: 812 tests, 88% overall coverage.
- `python -m ruff check .`: passed after splitting semicolon-separated statements.
- `python -m enerqit.discharge_survival_study`: actual four tools plus finish.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`: 48 examples.
- `python -m build`: source archive and wheel.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html`:
  fresh full documentation/gallery build with warnings as errors.

One environment anyio/pytest CallSpec2 deprecation warning; no skipped local
tests. No separate configured type checker. Eight seeded independent ODE event
references and analytic/edge tests; AI-authored, not independent human review.
All numerical inputs synthetic. Stress result 1.823216 hours until exhaustion,
.911608 AC MWh delivered and .088392 AC MWh unserved. Lossless baseline completes
1 AC MWh exactly at horizon. No quantum-inspired/hybrid execution or revenue claim.
Single 1/64/4096 interval timings .000102/.000345/.011585 seconds; no speedup claim.

Local validation is not GitHub CI. Provider result records exact published head
and workflow/job verification. No current integration claim or independent review;
branch-protection read returns403. Unknown requirements are not a pass. No merge,
deployment, equipment operation or paid execution. Retain all unresolved physical
and evidence gaps listed in research/discharge-survival-20261223.md.
