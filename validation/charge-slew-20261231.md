# Slew envelopes — 31 December 2026

Local validation:939 full tests passed,zero skipped,88% coverage,89.77s.
17 targeted tests passed again after handoff wording update.55 offline examples
passed; Ruff, source/wheel build and strict Sphinx/gallery build passed.
Initial docstring vertical-bar warning corrected; one ambiguous test variable
renamed for Ruff. External anyio pytest deprecation warning remains. No separately
configured type checker. No independent human review or field certification.

Actual current agent commit b2705fb8be6a5e22322d9f686eaa149e778f8916 executes
four registered callbacks plus finish. Numerical methods remain in EnerQit.
Synthetic baseline interpolation0MWh; slew bounds[0,2/15]ACMWh. Independent
triangle and eight seeded direct-cone quadratures agree. Sensitivity rates
0/.4/.8/1.2MW/h -> upper0/0/.05/.133333MWh. No quantum/hybrid execution,
penalty or realized revenue. Same endpoint readings do not establish equal energy.

Single bounded timing samples (seconds, warm-up/order effects; no speedup claim):
{"24": 0.04319772599956195, "168": 0.021428070000183652, "512": 0.05186323199995968}

enerqit/data/charge_slew_20261231.json: SHA256 1bb2613edbdb7d774db305535d9766681da053e409f81cee318ad3564729d87b

benchmarks/results/charge-slew-20261231.json: SHA256 a69934618542845a91a01c741dba282e4fb7acd33811912e375e73cd5f8e7b79

Publication/CI checkpoint follows in provider result and PR metadata. No merge: integration claim/review absent; protection403,rulesets empty. No deployment. Retain calibrated rates, measurement uncertainty and physical/commercial validation.
