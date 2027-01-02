# Validation — 29 December 2026

AI-authored code and independent mathematical reference tests; no independent
human or field review. Base97fa034a2b89f6d9e66c9c1c979e319b47d98259.
Current agent source inspected and installed from local clone at
b2705fb8be6a5e22322d9f686eaa149e778f8916; requirements pin matches that commit.
Editable install path in result metadata is provenance, not a deployment path.

18 targeted tests passed, including eight seeded independent scipy quad
references, ordered-envelope validation, three screening outcomes and actual role.
Initial full run:920 passed,2 skipped (missing optional dimod/qiskit); installed
both SDKs and reran full suite. Final result recorded below. Initial strict docs
failed heading underlines; corrected and strict build passed. Ruff passed after
splitting one semicolon.54 offline examples passed; source and wheel build passed.
No separate type checker is configured. No claim that warnings or skips passed.
No remote execution, release or deployment. CI evidence follows in PR/provider
result after one branch publication; missing independent review/integration claim
and inaccessible protection details prevent automatic merge.

Sharp bounds follow monotonicity of the positive part. Synthetic independent
triangle: upper ramp crosses1MW at5/6h, area(.2MW)*(1/6h)/2=1/60ACMWh.
This is not confidence coverage or real telemetry calibration. No probability,
optimality gap, quantum advantage or realized economics claim.

Single-call scaling samples (seconds; warm-up/order effects, no speedup claim):
{
  "24": 0.01259723099974508,
  "168": 0.0016530450002392172,
  "4096": 0.029358698000578443
}

enerqit/data/charge_envelope_20261229.json: SHA256 b908e3dbc3bb8d948d94c29d8a9d5962fc1f3a49f416ef1c12aaa3d06b34823b

benchmarks/results/charge-envelope-20261229.json: SHA256 0a5e78f7e67e3e4250fb9b1272b71dc8cac739ba9137328f41c2b41730c10dc9

Final full suite:922 passed,0 skipped,88% coverage in64.77s. One external anyio PytestRemovedIn10Warning; no test failures. Strict Sphinx build succeeded after heading fixes; all54 examples passed.
