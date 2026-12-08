# Firm-duration validation — 6 December 2026

AI-authored code, tests, research and documentation; no independent human review
or field validation claimed. Base ebbae719c1c69abf49c72dc0aae58fd7f2bee402.
Agent 02130676bf97949840b9bb716457cf6686b097bc actually executed the existing
four-tool research runner with scripted planner, no external LLM or plant control.

Fixture and environment hashes/versions are recorded in
benchmarks/results/firm-duration-20261206.json. All inputs are authored synthetic
MIT assumptions, UTC intervals; no external dataset copied. The 4 December UK
announcement is context only. Source-response hash is null, not fabricated.

449 tests passed, 88% aggregate coverage, no skipped local tests. Eight seeded
ODE integrations/root searches independently check firm power to 1e-9 MW.
Additional tests cover lossless behavior, terminal inventory, physical reserve,
invalid masks and infeasible standby. Ruff passed. All 31 offline gallery examples
passed; wheel and sdist built. One external AnyIO pytest deprecation warning.
No separate type-check command is configured. Figure visually inspected.
An initial strict docs build found duplicate API indexing; corrected before
publication. Final strict build and exact-head CI results are recorded on the PR.

Commands:

```bash
python -m ruff check .
python -m pytest --cov=enerqit
python -m enerqit.firm_duration_study
MPLBACKEND=Agg python ci/run_examples.py --output results/examples
MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
python -m build
```

Synthetic benchmark: DC energy/duration ratio 1 MW; efficiency-only 0.9 MW;
continuous loss plus auxiliary draw gives 0.8040031874 MW (6.4320254991 AC MWh)
after 24-hour wait, with no energy-bound violations. Waiting 1/48/168 hours gives
0.875269/0.731366/0.393215 MW. These are assumption sensitivities, not probabilistic
confidence bounds or measured asset performance. No quantum execution needed.
No euro revenue is inferred; the commercial next step is to measure parameters
and confirm duration/settlement obligations before making a capacity promise.

Scaling snapshot: 24/168/8760 intervals recorded separately, largest 0.0473 seconds
including physical replay. O(n) memory/time; single-run timings are not speedup
claims. Uses the existing continuous standby ODE and its limitations; no thermal,
head-dependent hydraulic, ramp or recharge dynamics. Independent review,
asset calibration and merge authorization remain distinct from passing checks.
