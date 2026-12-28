# Loss-aware recharge validation — 10 December 2026

AI-authored implementation and checks. Independent human scientific review and
asset validation remain outstanding. Base main:
`9095476eb730e580103bca0a85f8a8b267c5f6fc`. Actual registered QML Engineer:
`93aca7194007fde19afef86ab2a8c6f9b76568c4` (13-skill contract unchanged from
previous pin). Four tool callbacks plus finish succeeded, scripted planner,
`execution_authorized=false`. No LLM, QPU or field tests performed.

## Checks actually completed locally

- 549 full-suite tests passed, 88% aggregate coverage; no skipped tests in this
  installed environment. One external AnyIO pytest deprecation warning remains.
- 93 focused recharge/standby tests passed, including 28 new tests: 12 independent
  feasible-vertex enumerations using matrix-exponential transitions, continuous
  ODE/dense trajectory and integrated-loss checks; hand analytic reserve/terminal
  case, zero/tiny-loss regressions, infeasible and invalid-input cases, actual agent.
- Ruff and `git diff --check` passed. No repository type-check command configured.
- New gallery executed directly; all 36 offline examples passed the repository
  runner. Inspected the rendered cost/inventory figure and sensitivity figure.
- Wheel and sdist built; wheel bytes for modified numerical modules, new study
  and fixture match local validated source.
- Clean full Sphinx/Gallery `-E -a -W --keep-going` passed. An initial short title
  underline warning was fixed before the successful clean rebuild. No warning
  suppression or reduced checks.

## Reproduction

```bash
python -m pip install -e '.[dev,docs,examples,quantum]' -r requirements/agent-study.txt
python -m ruff check .
python -m pytest --cov=enerqit --cov-report=term-missing
python -m enerqit.loss_recharge_study
MPLBACKEND=Agg python docs/examples/plot_standing_loss_recharge.py
MPLBACKEND=Agg python ci/run_examples.py --output results/examples
MPLBACKEND=Agg python -m sphinx -E -a -W --keep-going -b html docs/sphinx/source docs/_build/html
python -m build
```

Fixture SHA256:
`dfc096d96c18cf761982883d55ff1551c3e6f053950538dddb45dfd671476451`.
Stored benchmark SHA256:
`fd244bf0e26f16d02013045025c05fd8c458b3742f9b5e19ee5cc3a21b3112bd`.
Source file hashes: recharge
`1ac834f305eb1e4b10037e4a25d434d8801e465da807c95ca6d25747b0daf2ae`,
standby `f69051956b4cdcc91844a78cd4414ff2aa85ae33ea14b6c578783d06f0415d1a`,
study `39041d81e7b01e687e0125f6e43845e6e477b4a749c6ae3ffaa5ceeab64e0137`.
Versions, seeds 0..11 and agent VCS install are in the benchmark JSON.
News HTTP response hashes are unavailable; authored fixture hash is not a source
response hash. No observation or proprietary data is bundled.

Analytic optimum EUR62.348775745936294 versus LP EUR62.348775745936315;
independent small-instance objective tolerance 1e-7 EUR and ODE state/loss
checks 1e-8 MWh. Production replay and terminal checks use 1e-7 absolute MWh
and state-comparison relative tolerance 1e-9. Extreme scales can produce numerical
failure; errors are not turned into feasible recommendations. These tolerances
are numerical, not operator delivery tolerances. Single local 8760-slot run
was 0.164 s including construction/solve/audit, 17521 variables.

Publication: one batched branch publication is intended. Exact-head remote CI,
PR/review state and any publication failure are recorded on the PR and provider
result; local success does not imply remote CI completion. No active authorized
integration claim was found. Protection read returned HTTP403, ruleset list was
empty. Neither absence of rulesets nor green CI proves all merge gates satisfied.
No merge, release or deployment is performed by this contribution.
