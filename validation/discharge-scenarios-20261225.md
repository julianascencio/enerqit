# Paired discharge scenarios validation — 25 December 2026

Base PR28 9304a90a98af17dd54f86cf5e35e1ce7a8ba0f62. Agent installed at
93aca7194007fde19afef86ab2a8c6f9b76568c4. Main remains9095476eb730e580103bca0a85f8a8b267c5f6fc.

Passed locally: 17 targeted tests; 848 full tests with88% coverage; Ruff;
50 offline examples; source/wheel build; fresh full Sphinx/gallery build with
-E -a -W --keep-going. No skipped local tests. No separate configured type checker.
Initial targeted run overlapped dependency installation and failed missing pvlib;
after installation completed, targeted and full tests passed. No failure hidden.
Actual existing-role invocation: four tools plus finish, successful scripted
workflow; no execution authorization. Eight seeded independent cumulative-energy
references plus core ODE coverage. Synthetic nominal shortfall0, paired worst .6ACMWh,
leave-worst-out .5ACMWh. Single 1/16/64-row timings .076/1.262/10.585ms;
not a speedup or worst-case guarantee. No quantum-inspired/hybrid execution.

AI-authored implementation/tests, not independent review or field certification.
Current integration claim absent, reviews empty, branch-protection read403,
rulesets empty. No merge or deployment. Remote exact-head CI is recorded in the
provider result after the one guarded publication; this is local evidence only.

SHA256 provenance:
- enerqit/data/discharge_scenarios_20261225.json: 04eb69618506e0ce88efb71e3a4a530d10c9ac99f2a8c12a878f788132a1bcb1
- benchmarks/results/discharge-scenarios-20261225.json: 4f5bfbb2fa89f2d6fc6a9965a3939cb20522e06eb04bfded647ae11f2a75f90e
