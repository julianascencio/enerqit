# Continuous charging-ramp validation — 28 December 2026

Parent1c479b2983f394c2a914a826f1ac0517597e7bca; main9095476eb730e580103bca0a85f8a8b267c5f6fc.
Agent93aca7194007fde19afef86ab2a8c6f9b76568c4 verified from installed metadata.
Passed:19 targeted tests;904 full tests,88% coverage;53 offline examples;Ruff;
source/wheel build;fresh full Sphinx/gallery build with -E -a -W --keep-going.
One import-order lint issue fixed before publication; final Ruff and package
build passed. No skipped local tests, no separate configured type checker.
Eight seeded independent quadrature references and analytic triangular .25MWh
reference. Actual role executed four tools plus finish. Inputs synthetic.
Mean/flat baseline excess0; ramp excess.25MWh, duration.5h, onset.5h, peak1MW.
No realized saving or quantum-inspired/hybrid execution. Single timing samples
are not speedup or worst-case evidence.

SHA256 and single-run timings in seconds:
{
  "hashes": {
    "enerqit/data/charge_ramps_20261228.json": "1308c1195e00fd53883ecd5bddb090e16695fb20ff0949ce39ce169088123faa",
    "benchmarks/results/charge-ramps-20261228.json": "68d205d24849dbd0a9cad3f281aabaa19f2fcb92255d461a0bc4bbb3234d2f40"
  },
  "scaling": {
    "24": 0.007148475000576582,
    "168": 0.000558522002393147,
    "4096": 0.00767928499772097
  }
}

AI-authored tests are not independent review. No integration claim; reviews empty;
branch-protection read403; rulesets empty. No merge/deployment. Exact published
head/CI recorded in provider result after one guarded update without second push.
Observed high-resolution ramps, authorized limits and physical calibration remain open.
