# Complete-path validation — 30 November 2026

Base main 054a128d81f88b6a7893cdd5e6cab05d33c4bc47, refreshed before publication.
Isolated branch feat/path-reserve-20261130. PR20 and PR21 heads remain unchanged;
neither branch was edited. Agent installed commit verified from direct_url.json:
142e941b879f746a3187fadb040640e1cd5f5726. No agent-repository changes needed.

Executed local checks:
- Ruff and git diff --check passed.
- Full pytest --cov=enerqit: **398 passed**, 88% coverage, one external AnyIO
  pytest deprecation warning. Includes 17 new tests and actual agent execution.
  An initial check before optional dependencies finished skipped the agent test;
  the final full run includes it and has no skips.
- Eight seeded comparisons with independent explicit state LP; every path replayed
  at both admissible initial bounds; incompatible per-path initial states, omitted
  activation, permutation/duplicates, power limits, zero capacity and bad inputs.
- 28 offline examples passed.
- Clean Sphinx -E -a -W --keep-going build passed, all 28 gallery scripts executed.
- Wheel and sdist build passed. No separate type checker configured.
- Figure inspected: distinct guarantees and actual per-path boundary inventories.

Input SHA256 0dbc333d9bb52042a771fc2a23772a5751104fe6f817aa67a85b1d369e5f6769.
Full trace, versions, timings and sensitivity are in
benchmarks/results/path-reserve-20261130.json. Complete paths and LP both require
1.111111111111 DC MWh; gap zero. Cartesian bounds require 2.222222222222 DC MWh.
Omitted [1,1] path misses 1 AC MWh at the smaller inventory. The EUR111111.11
capacity-cost difference is conditional on DIFFERENT guarantees and an authored
EUR100000/DC MWh coefficient, not savings. No quantum/hybrid execution.

AI-authored. Source context is not calibration; all numerical inputs synthetic.
Raw source-response hashes unavailable, no provider data redistributed. Human
scientific review and operator-approved path support are outstanding. No authorized
integration claim found. Exact published-head CI is recorded on PR/provider result
after publication; this record makes no anticipatory CI claim. No merge/deployment.
