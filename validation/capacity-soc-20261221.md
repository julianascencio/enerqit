# Capacity/SOC validation — 21 December 2026 (Atlantic/Canary)

Base EnerQit PR28 f66d5e470674a5fabecaf50b1708d67cb6728e5d; main unchanged at
9095476eb730e580103bca0a85f8a8b267c5f6fc. Registered role installed from
energy-agents 93aca7194007fde19afef86ab2a8c6f9b76568c4. All data synthetic;
source/date/provenance and limitations in research/capacity-soc-20261221.md.

Checks actually executed on the local batch:

- `python -m pytest tests/test_capacity_soc.py -q`: 26 passed.
- `python -m pytest --cov=enerqit`: 776 passed, 88% total coverage.
- `python -m ruff check .`: passed.
- `python -m enerqit.capacity_soc_study`: passed; four tools + finish, execution
  authorization false, actual installed agent commit recorded.
- `MPLBACKEND=Agg python docs/examples/plot_capacity_soc.py`: passed.
- `MPLBACKEND=Agg python ci/run_examples.py --output results/examples`: 46 passed.
- `python -m build`: source archive and wheel passed.
- `MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html`:
  full fresh gallery/documentation build passed, no warnings/errors.
- No separate type-check command is configured by the repository.

One test-environment warning: anyio imports pytest CallSpec2, deprecated for
pytest 10. No skipped local tests. Initial new test incorrectly interpreted the
refined AC crossing as an original endpoint; corrected to test original-boundary
indices, retaining the .05 MWh interior-dip assertion. Full suite passed afterward.

Results: nominal discharge passes; coupled range floor violation .15 DC MWh;
separate charging overflow .08 DC MWh; idle coupled family feasible while an
invalid independent cross-pair invents .16 DC MWh excess. Worst-case .48 AC MWh
available versus .6 requested, .12 undeliverable. No revenue calculation.
Sensitivity lower capacity .6/.8/1/1.2 gives .3/.15/0/0 DC MWh floor violations.
Single 1/64/2048 interval timings: .000237/.001163/.028093 seconds; not repeated
performance estimates or quantum speedups. No quantum-inspired/hybrid execution.

Tests use separate analytic balances and seeded ODE integration; they are
AI-authored, not independent human scientific review. An integration claim is
absent; branch-protection read returns 403 and rulesets list is empty, which does
not prove an absence of protections. PR is nondraft/mergeable with no reviews.
No merge or deployment. Local validation is not GitHub CI: provider result must
supply exact published head, workflow/job evidence and final publication status.
Retain failed/unpublished items for retry if publication does not complete.
