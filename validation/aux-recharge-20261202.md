# Auxiliary recharge validation — 2 December 2026

Base ebbae719c1c69abf49c72dc0aae58fd7f2bee402; isolated branch
feat/auxiliary-recharge-20261202. Main refreshed and no open PRs at inspection.
Agent current main 02130676bf97949840b9bb716457cf6686b097bc installed and verified
via direct_url.json. QML contract unchanged from prior reviewed revision.

Executed: Ruff passed after formatting; 447 full tests passed (88% coverage),
including 12 new tests, six independent integer-polytope enumeration references,
hand conversion-loss accounting, legacy zero-auxiliary regression, infeasibility,
input validation and actual agent invocation. One external AnyIO pytest warning.
Initial tests before dependency installation completed skipped the optional agent;
final tests executed it with no skips. No separate type checker is configured.
31 offline examples passed; clean Sphinx -E -a -W --keep-going build passed;
wheel and sdist passed; git diff --check passed. Figure visually inspected.

Fixture SHA256 e389dd33c1471bb7ccb8ca96dcf0754617fa4f3da08a1c8b7a50df0205fad9de.
Results/versions/trace/sensitivities/timings are committed in
benchmarks/results/aux-recharge-20261202.json. Nominal cost EUR22.345679012346;
auxiliary-aware EUR39.012345679012346; late-only EUR129.012345679012346.
Nominal requested trajectory violates usable inventory by 0.15 DC MWh under
auxiliary demand. The EUR90 difference between feasible policies is conditional
purchase cost, not realized savings. No quantum/hybrid execution claimed.

All numerical inputs synthetic MIT assumptions. Source context dated 29 Nov,
not plant calibration. Raw response hash unavailable; no provider dataset copied.
AI-authored; human scientific review, measured DC auxiliaries/import rights and
proportional self-discharge integration remain open. No authorized company
integration claim found. Exact-head remote CI recorded on PR/provider result after
single publication batch; no anticipatory CI, merge or deployment claim here.
