# Sample-band validation — 2 January 2027

973 full tests passed, zero skips, 88% coverage, 82.93 seconds. Sixteen new
sample-band tests passed. All 57 offline examples, Ruff and source/wheel build
passed. No separately configured type checker. External anyio pytest deprecation
warning remains. The initial agent test ran before dependency installation
finished; its rerun passed. Strict docs initially found four short heading
underlines; these were corrected before publication.

Commands: python -m pytest --cov=enerqit; python -m ruff check .;
python ci/run_examples.py --output results/examples; python -m build;
python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html.

Eight seeds 0–7 compare against independent global-cone quadrature. Analytic
triangle, nonlocal infeasibility, zero-rate intersection and invalid inputs are
covered. Actual role trace has four callbacks and finish at agent commit
b2705fb8be6a5e22322d9f686eaa149e778f8916. Installation provenance and package
versions are in the structured results. Synthetic rate-consistent bound is
[0,0.5] AC MWh; raw upper-sample interpolation gives 1.5 MWh but is rate-infeasible.
Rates 0/0.25/0.5/1 give upper 0/0.25/0.5/1 MWh. No quantum or financial claims.

Single timing samples during concurrent checks, not repeated speed benchmarks:

```json
[
  {
    "intervals": 24,
    "seconds": 0.05066011800045089,
    "bounds": [
      0.0,
      3.0
    ]
  },
  {
    "intervals": 168,
    "seconds": 0.0661172029995214,
    "bounds": [
      0.0,
      21.0
    ]
  },
  {
    "intervals": 512,
    "seconds": 0.1653383520006173,
    "bounds": [
      0.0,
      64.0
    ]
  }
]
```

enerqit/data/charge_sample_bands_20270102.json: SHA256 b6cfc6cfd1d3ac9ecbc75230c725972e0005bc5fbb960dc66b4a13ecebcec33d

benchmarks/results/charge-sample-bands-20270102.json: SHA256 06e7e4212f62239235641be3b580bda38769bd0d3a1119e01d035ab9d5df3d60

No independent human review or field certification. Retain calibrated accuracy,
continuous rate, licensed traces, physical/commercial validation, timing error,
ACER dataset inspection and integration claim. Branch protection read returns
403, rulesets empty, reviews absent. Exact published head and CI are recorded
separately in provider result and PR metadata. No merge or deployment asserted.

Clean warnings-as-errors documentation/gallery rebuild passed after the heading fix.
