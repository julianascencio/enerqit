# Validation — 3 December 2026

Base ebbae719c1c69abf49c72dc0aae58fd7f2bee402 refreshed unchanged before publication.
Isolated feat/common-recharge-20261203 branch; PR23 untouched. Agent installed
02130676bf97949840b9bb716457cf6686b097bc, verified through direct_url metadata.

450 full tests passed, 88% coverage, one external AnyIO pytest deprecation warning;
15 new tests including six independent seeded enumeration references, infeasible
common schedules despite individually feasible paths, efficiency, duplicates,
invalid inputs and actual agent execution. No skips in final local test run.
Ruff passed. 31 offline examples passed. Clean Sphinx -E -a -W --keep-going passed.
Wheel and sdist build passed. git diff --check passed. No separate type checker is
configured. Figure inspected: purchase EUR and per-path usable inventory.

Fixture SHA256 10b413426e5dadf9bdad0499945e15f3c70b4ffe197a68dca28f462df4d4103b.
Trace, environment, timings and sensitivity: benchmarks/results/common-recharge-20261203.json.
Common optimum EUR11; independent perfect-foresight costs EUR10 and EUR2. No
probability-weighted expected cost or realized savings. Scaling two paths at
4/24/168 intervals took approximately .0045/.0059/.0183 seconds in this run;
not a stable performance guarantee. Quantum/hybrid execution not used.

AI-authored, entirely synthetic numerical inputs under MIT. Source context is not
calibration; source response hashes unavailable. Human review and field validation
remain outstanding. No authorized integration mission found. Branch-protection
read returned HTTP403; ruleset list empty. Exact-head remote CI will be recorded
on the PR/provider result after publication. No merge or deployment claim.
