# Discharge output-limit validation — 24 December 2026

Parent PR28 head 23045790499a89ca7cec05bd6bad6caa2eecabea; main unchanged at
9095476eb730e580103bca0a85f8a8b267c5f6fc. Installed generic agent commit
93aca7194007fde19afef86ab2a8c6f9b76568c4 confirmed from package metadata.

Actually passed locally:
- python -m pytest tests/test_discharge_limits.py: 19 tests.
- python -m pytest --cov=enerqit: 831 tests, 88% overall coverage, no skipped tests.
- python -m ruff check .
- python -m enerqit.discharge_limits_study: four registered tools plus finish.
- MPLBACKEND=Agg python ci/run_examples.py --output results/examples: 49 examples.
- python -m build: source archive and wheel.
- MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html:
  fresh full warnings-as-errors documentation/gallery build.

No separately configured type checker. Eight seeded independent event-ODE
references (seeds 0..7), accounting conservation, compatibility, zero/changing
caps and malformed inputs. No field validation or independent human review.
Results: unlimited delivers 1 AC MWh; .4 MW cap delivers .4 with .6 unserved,
while 1.6 DC MWh remains. Combined cap/exhaustion case has 1.5 AC MWh shortfall,
partitioned 1 power + .5 exhaustion under the documented power-first convention.
Single scaling samples .060/.299/9.978 ms for 1/64/4096 intervals; no speedup claim.
All inputs synthetic; no quantum-inspired/hybrid results or revenue claims.

Local validation is not remote CI. Provider result records the exact published
head and verified workflow/jobs after the single guarded branch update. Current
integration claim absent; reviews empty; branch-protection read returns 403,
rulesets empty. Unknown requirements are not a pass. No merge or deployment.
Unprocessed evidence/physical partitions remain listed in the research record.

SHA-256 provenance:
- enerqit/data/discharge_limits_20261224.json: a2d1c89c4fefe06fb50e1d2c20b3705dcbd0da7cc48e280ddd4ebeb2e7176906
- benchmarks/results/discharge-limits-20261224.json: 55aacdaf5f5df0ba5cf12d90a2d0b1269c12f20828aef105e414c2c9ba2e448e
