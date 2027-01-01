# Common sensor bias — 1 January 2027

Local validation passed: 957 full tests, zero skips, 88% coverage, 86.05 seconds.
35 targeted bias/slew tests passed, including 18 new bias tests. All 56 offline
examples passed. Ruff, git diff whitespace check, wheel/source build and clean
warnings-as-errors Sphinx/gallery build passed. No separately configured type
checker. One external anyio pytest deprecation warning remains in tests.

Commands executed:
- python -m pytest --cov=enerqit
- python -m pytest tests/test_charge_bias.py tests/test_charge_slew.py -q
- python -m ruff check .
- python ci/run_examples.py --output results/examples
- python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
- python -m build
- python -m enerqit.charge_bias_study

The first targeted run found a roundoff-generated near-zero interval at the
widest bias sensitivity. Coalescing machine-roundoff duplicate cone crossings
fixed the failure; a dedicated regression test now covers it. Genuine refined
intervals below the existing minimum resolution remain rejected.

Actual agent commit b2705fb8be6a5e22322d9f686eaa149e778f8916 was installed from
the pinned VCS requirement. Four callbacks plus finish completed. This is a
scripted invocation of the existing role, not an LLM inference claim. Numerical
code is in EnerQit; no separate integration PR is needed.

Reported interpolation: 0 AC MWh excess. Exact endpoint/slew bounds: [0,2/15].
Common bias [-0.1,0.1] MW with slew: [0,5/24] AC MWh. Independent triangle and
eight seeded direct-cone quadratures agree. Bias widths 0/0.05/0.1/0.2 MW yield
upper bounds 2/15,0.16875,5/24,0.3 MWh. No quantum-inspired/hybrid execution,
financial penalty, revenue or speedup claim. All numerical inputs are MIT synthetic.

Single bounded timing observations during concurrent validation (seconds;
order/warm-up/load effects, not repeated performance benchmarks):

```json
[
  {
    "intervals": 24,
    "seconds": 0.015078946000357973,
    "bounds": [
      0.0,
      5.0
    ]
  },
  {
    "intervals": 168,
    "seconds": 0.059576949000984314,
    "bounds": [
      0.0,
      35.0
    ]
  },
  {
    "intervals": 512,
    "seconds": 0.2843307500006631,
    "bounds": [
      0.0,
      106.66666666666666
    ]
  }
]
```

Hashes:

- enerqit/data/charge_bias_20270101.json: SHA256 400d8dcbeac8d1262420a95aba132f160a0666bd747f63505ff2367336186bef
- benchmarks/results/charge-bias-20270101.json: SHA256 1f2addfeca7ee3aa800ad04e1297fa0cd284322752d041f891572ef6e0c32219

Package versions and seeds are in the structured result. Maximum source horizon
is 512 intervals; three existing bounded audits are evaluated. Exact timing,
constant bias and continuous-rate evidence remain necessary. Independent sample
noise, drifting bias and coupled physical constraints are outside this model.

Publication and exact-head CI evidence are recorded separately in the provider
result and PR metadata after the single guarded batch publication. No merge or
deployment is asserted here. No integration claim or independent review was found;
branch-protection read returns 403 and rulesets are empty. Retain all these gaps.
