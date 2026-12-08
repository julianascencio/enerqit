# Finite-scenario validation — 7 December 2026

AI-authored extension; independent human review and asset calibration outstanding.
Continues PR27 at 3f3752e04af15ac40032d94f6e05111f82353b52; default main and all
other pending heads unchanged. Agent 02130676bf97949840b9bb716457cf6686b097bc
actually ran four callbacks with the existing scripted research planner. No new
adapter, paid model call or equipment action. EDI unchanged, no connector reused.

Fixture SHA256 a85bb392ebad136ee61f4d4a971c8cdc603de9dc1fa9fb560aa2cead3f57866f.
Authored MIT synthetic assumptions; no licensed observations or article copies.
The updated fixture retains the original date and adds explicitly declared stress
scenarios. Prior benchmark is historical; current result is firm-duration-20261207.json.
Environment and agent VCS metadata are embedded there. Seeds 0–7 retained.

452 local tests passed, 88% aggregate coverage, no skipped tests. External AnyIO
pytest deprecation warning remains. Independent lossless scenario accounting,
permutation/singleton invariance, malformed timing, scenario count bounds and
infeasible-zero-service behavior supplement the original independent ODE tests.
Ruff passed. No separate type checker is configured. Wheel/sdist built. Initial
gallery chart-label mismatch was fixed before publication; final strict build,
31-example execution and exact-head GitHub evidence are recorded on the PR.

Commands:

```bash
python -m ruff check .
python -m pytest --cov=enerqit
python -m enerqit.firm_duration_study
MPLBACKEND=Agg python ci/run_examples.py --output results/examples
MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
python -m build
```

Original nominal scenario supports 0.8040031874 MW. A second scenario with 7 MWh
initial inventory, 85% efficiency, 0.03 DC MW auxiliary draw and 0.002/hour loss
reduces the common commitment to 0.6036401550 MW. Both are audited at that common
power. This 0.2003630324 MW reduction is the cost in capacity of the specified
stress assumptions, not realized financial loss, a statistical interval or a
claim about an actual project. The exact finite-scenario solution is classical;
no quantum algorithm is justified. No probabilities or recourse are invented.

Scaling 1/8/128 two-interval scenarios: largest local single run 0.091 seconds,
including per-scenario solution and common-power replay; no speedup claim.
O(sum of interval counts) runtime/memory with at most 128 scenarios. Real measured
bounds, thermal effects, hydraulic heads, recharge, tariffs and independent
review remain unprocessed. No integration claim exists; no merge/deployment.
