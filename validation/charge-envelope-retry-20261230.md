# Charging-envelope CI retry — 30 December 2026

Prior published head bc99b5995c56de4c93a1a3f603727dcefc129ab2; main unchanged
97fa034a2b89f6d9e66c9c1c979e319b47d98259. One-line core matrix installation
fix includes the pinned agent requirements; no tests skipped or weakened by this
change. Existing integration and packaging jobs remain required.

Checks actually executed locally:
- Full pytest coverage:922 passed,zero skipped,88% coverage,71.77seconds.
- 54 offline gallery examples passed through ci/run_examples.py.
- Fresh Sphinx -E -a -W --keep-going HTML/gallery build succeeded.
- Ruff,source/wheel build and git diff --check passed.
- Actual charge_envelope_study executed four registered tools plus finish.
- Installed direct_url VCS commit verified:b2705fb8be6a5e22322d9f686eaa149e778f8916.
- No separate type checker is configured.

One external anyio PytestRemovedIn10Warning remains; not a failed test. Optional
quantum export SDKs were installed and their tests executed; this is not QPU use.
The original eight seeded independent mathematical reference tests are reused.
No changed numerical method or claim of independent human review.

Results unchanged:nominal0ACMWh; pointwise envelope[0,0.01666666666666666]ACMWh.
Synthetic MIT inputs; actual continuous containment and calibration unresolved.
No probability/penalty/revenue claim; no quantum-inspired or hybrid execution.

Fresh exact-head CI must follow publication. Provider result/PR metadata records
the published head and final checks without a second push. No merge: current
integration claim absent,review absent,protection read403. No deployment/release.

enerqit/data/charge_envelope_20261229.json: SHA256 b908e3dbc3bb8d948d94c29d8a9d5962fc1f3a49f416ef1c12aaa3d06b34823b

benchmarks/results/charge-envelope-retry-20261230.json: SHA256 08b27c379f66b97dad289321d923013e88c1584e9e161d605301241336f82f90
