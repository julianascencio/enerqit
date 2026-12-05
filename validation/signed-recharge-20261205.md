# Signed recharge validation — 5 December 2026

AI-authored code, tests, documentation and research synthesis. Independent human
review and real-asset validation remain outstanding. No dispatch or deployment.
Base: ebbae719c1c69abf49c72dc0aae58fd7f2bee402. Installed agent:
02130676bf97949840b9bb716457cf6686b097bc. Its existing research runner executed
four registered callbacks using the default scripted planner; this is not an
LLM-planned autonomous experiment. No energy-agents changes were necessary.
EDI c0b71c24cce5cb9244b7d7295cdd40643078c0e4 unchanged: prior connector inspection
reused, no external observations or connector incorporated.

Fixture SHA256:
a055175c06825c9792888bea347b003342ed69c1f45a6332a75ff8b2c76c2db3.
Numerical inputs are authored MIT synthetic assumptions, consecutive UTC intervals.
News supplies context only, not calibration or disclosed battery settlement terms.
No article or third-party dataset redistributed; raw source-response hashes are
unavailable. The benchmark JSON records inputs, trace, environment and agent VCS
metadata. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, pvlib 0.16.1.

Independent integer enumeration for eight seeds and three terminal caps checks
24 small-instance LP optima. These lossless integer instances have integral
vertices; the reference enumerates feasible physical charging choices without
using the LP formulation. Regression, fractional duration, conversion losses,
invalid bounds, and infeasible terminal obligations are also tested. Every optimal
schedule is independently replayed through the existing physical model.

Validation commands:

```bash
python -m ruff check .
python -m pytest --cov=enerqit --cov-report=term-missing
python -m enerqit.signed_recharge_study
MPLBACKEND=Agg python ci/run_examples.py --output results/examples
MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
python -m build
```

Full local suite: 451 passed, 88% aggregate coverage. Exact published-head CI
is recorded in the PR. Ruff, all
31 offline examples, clean warnings-as-errors Sphinx/gallery, wheel and sdist
passed locally. Gallery figure visually inspected. No separate type checker is
configured. One external AnyIO pytest deprecation warning remains; no local tests
were skipped. The final added edge test changes no runtime or gallery behavior.

Results: surplus allowed buys 2 AC MWh for -EUR40 and retains 1 DC MWh; exact zero
terminal inventory buys 1 AC MWh for -EUR20. The EUR20 difference comes from a
different terminal obligation, not solver improvement or realized savings. Clipped
prices produce EUR0 under a different objective, not an economic benchmark.
Price sensitivity is deterministic, not probabilistic uncertainty. Classical LP
matches exact references; no simulated annealing, quantum-inspired, circuit or
hardware run is justified by this linear problem. No quantum advantage claimed.
The 8760-interval case has 17521 variables and took 0.282 s locally including
construction/solve/replay; single-run timing is not comparative speed evidence.

Known prices/service, fixed efficiencies and granted charging permissions limit
this screening method. No degradation, tariffs, PV origin or tax/GoO settlement.
Obtain actual import compensation and terminal obligations before a reviewed pilot.
Retain these unprocessed gaps and prior PR23–25 for future work; do not mark field
validation complete. No authorized integration claim found; protection reads are
unavailable (HTTP403). Publication, CI and review status remain separate from merge.
