# Numerical validation — 8 December 2026

AI-authored correction; independent human review and asset validation remain
outstanding. Continues PR27 at 46085ca51dd103fc5d988fc9eb07c6afb1256873 with
main ebbae719c1c69abf49c72dc0aae58fd7f2bee402 unchanged. Agent
02130676bf97949840b9bb716457cf6686b097bc actually executes the existing four
callbacks with scripted planner, including the new numerical regression.

Old-head reproducer returns 1e-6 MW with equal initial/terminal 1e9 DC MWh,
no recharge/loss/auxiliary, unit efficiency and 1e-6-hour service. Exact energy
balance requires zero: a 1e-12 MWh withdrawal rounds away in large inventories.
New direct unit-power recurrence returns exactly zero without relaxing constraints.
It reuses the standby coefficients, rather than subtracting near-equal states.
This deliberately extreme numerical case is synthetic, not an asset specification.

465 local tests passed, 88% aggregate coverage, no skipped tests. Nine equal-
terminal cases across inventory/duration scales, three adjacent-float cases using
exact Fraction arithmetic, and zero-power regression supplement the prior ODE
and finite-scenario references. All previous tests retained. Ruff passed; wheel
and sdist built; clean warnings-as-errors documentation passed. The first example
runner used the previous checkout's editable install and failed the new trace
assertion; reinstalling this worktree resolves that environment mismatch. Final
example/doc completion and exact published-head CI are recorded on the PR.
One external AnyIO pytest deprecation warning remains. No type checker configured.

Commands:

```bash
python -m pip install -e '.[dev,docs,quantum]' -r requirements/agent-study.txt
python -m ruff check .
python -m pytest --cov=enerqit
python -m enerqit.firm_duration_study
MPLBACKEND=Agg python ci/run_examples.py --output results/examples
MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
python -m build
```

Fixture SHA256 60f0b7f17835447b3ce1f9f5e4910313497f7fbd0a6b9c79fdfde27dd55d5145.
Authored MIT synthetic inputs only; no article/data copies or observed calibration.
Source-response hash unavailable. New benchmark records environment, agent VCS
metadata and trace; previous dated benchmarks remain historical snapshots.
Ordinary outputs unchanged to rounding: 0.8040031874 MW nominal physical case,
0.6036401550 MW common two-scenario commitment. No quantum execution or monetary
benefit inferred. Exact references support a correctness claim, not advantage.
8760-interval scaling took 0.0417 seconds locally including replay (single timing,
not speed comparison). O(n) work and memory. Double-precision input and inventory
margin limitations persist; no guarantee for distinctions not represented in input.

No active integration claim found; protection reads remain a merge evidence gate.
Retain field calibration, thermal/head dynamics, recharge, tariffs and independent
review as unresolved. No merge, release, deployment or equipment operation.
