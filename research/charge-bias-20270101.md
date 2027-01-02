# Constant sensor bias and charging-cap screening — 1 January 2027

Resumed verified PR #29 head e96cd62c23d1c9444414b2a524386303c644e689.
Main 97fa034a2b89f6d9e66c9c1c979e319b47d98259 and current energy-agents
b2705fb8be6a5e22322d9f686eaa149e778f8916 are unchanged. Reuse inspected role,
13 skills, safeguards and executable study runner. EDI capability checkpoint
f4751cccf55ce444e965657841b8e10d517d6436 is retained; no connector is reused.
No active editor or authorized integration claim was found in company state.

## Candidate refresh and selection

72-hour discovery covered PV, wind, storage, hydro, grids, flexibility, markets,
industrial demand and data-center power. No newly verified calibrated instance
superseded the one-day-old measurement-accuracy gap. Publication/crawl and event
periods are kept separate. The following comparison does not imply a comprehensive
news census. Secondary discovery leads remain unprocessed for primary verification.

| Candidate | Dates and evidence | Impact, data, tractability and novelty decision |
|---|---|---|
| CEN preventive measures / sample accuracy backlog | Primary 24 December 2026; unchanged evidence reused, now eight days old. Gap recorded 31 December | High charging-feasibility importance; no numeric calibration. Selected: a bounded, independently testable uncertainty method missing from the current API |
| Zelestra/Axpo Spanish hybrid announcement | Secondary discovery dated 31 December; commissioning/event details not independently verified | Potential solar-storage contracting impact; primary terms and operational data missing. Defer, do not adopt reported capacity values |
| ACER electricity security monitoring | Primary landing page opened 1 January; publication day not established; retrospective 2025 adequacy and future projections | High market/adequacy relevance, linked dataset available for later inspection. Calibration and licensing not assessed; existing adequacy methods reduce immediate novelty. Retain for separate data-backed study |
| POWER electricity-era trends | Secondary discovery dated 31 December, annual outlook | Broad grid/industrial/data-center relevance; not a calibrated optimization instance. Defer |
| India solar/storage annual review | Secondary discovery dated 31 December, retrospective 2026 | Sector relevance, but asset-level data and primary verification missing. Defer |

Sources (links and brief factual metadata only; no article bodies copied):
- https://www.coordinador.cl/novedades/coordinador-adopta-medidas-preventivas-para-resguardar-la-seguridad-del-sistema-ante-acelerada-transformacion-tecnologica/
- https://energynews.pro/zelestra-and-axpo-pair-291-mw-of-solar-with-1-gwh-of-storage
- https://www.acer.europa.eu/monitoring/security-of-eu-electricity-supply-2026
- https://www.powermag.com/the-intensifying-pursuit-of-power-six-forces-shaping-the-electricity-era-in-2027/
- https://www.pv-magazine-india.com/2026/12/31/indias-solar-and-energy-storage-sectors-enter-a-new-growth-phase/

ACER's page describes resource adequacy, flexibility and cross-border coordination;
its fresh crawl is not evidence of publication within 72 hours. None of these
sources supplies the bias, slew rate, cap or measurements used below. Source HTTP
response hashes are unavailable; input/result hashes are in the validation record.

## Decision and reusable method

A storage designer deciding whether a proposed charging profile clears a power
cap needs to account for calibration uncertainty. True endpoint power is reported
power plus one constant b in [b_min,b_max] across the entire UTC horizon. Assume
nonnegative continuous power and a justified global absolute slew rate r.

For endpoint samples a,b over h hours, admissible upper power is
min(a+rt,b+r(h-t)); lower power is max(0,a-rt,b-r(h-t)). A constant calibration
shift preserves endpoint differences and slew feasibility. Both cone envelopes
are monotone in that shift. Integrating positive-part power above the cap yields
a sharp lower bound at b_min and a sharp upper bound at b_max; each extremal path
is attainable under the stated assumptions. They are conditional bounds, not
confidence intervals. No optimization, penalty objective or optimality-gap claim.

`audit_charge_bias` reuses three bounded `audit_charge_slew` calls (reported
reference plus two endpoints). It validates finite ordered bias bounds and
nonnegative bounded reported/shifted power; it never clips invalid inputs.
Limits inherit the existing elapsed-hour and cap contracts, at most 512 source
intervals, and minimum refined duration 1e-6 h. Numerically coincident crossings
within 16 machine epsilons times the interval duration are coalesced, preventing
roundoff-generated zero intervals; genuinely short segments still fail validation.

## Actual synthetic study and economics

MIT fixture: reported power 0.8 MW at 2027-01-01T00:00:00Z and one hour later,
cap 1 MW, slew 1.2 MW/h, constant additive bias [-0.1,0.1] MW. These are engineered
assumptions, not observations, licensed OEM specifications or CEN requirements.

| Model | Excess AC energy (MWh) |
|---|---:|
| Linear interpolation of reported endpoints | 0 |
| Exact reported endpoints with a slew bound | [0, 0.1333333333] |
| Common calibration bias plus slew bound | [0, 0.2083333333] |

Independent reference: upper-bias endpoints are 0.9 MW, peak 1.5 MW; excess
triangle width 5/6 h times height 0.5 MW divided by two is 5/24 MWh. Bias half-widths
0, 0.05, 0.1, 0.2 MW give upper bounds 2/15, 0.16875, 5/24, 0.3 MWh.
The 0.075 MWh increase in possible exposure is not realized cost, revenue or
savings. The practical decision is to obtain traceable calibration and tighter
continuous-rate evidence before accepting an indeterminate design.

The existing QML Engineer role actually executes four registered callbacks and
finish through `run_quantum_research_study`. This is a deterministic scripted
workflow, not autonomous LLM reasoning. Numerical work remains in EnerQit; no
energy-agents change is necessary. It uses classical physical integration; no
quantum-inspired, hybrid, circuit-simulation or physical quantum execution occurs.

Run `python -m enerqit.charge_bias_study` and
`MPLBACKEND=Agg python docs/examples/plot_charge_bias.py` after installing the
repository extras and pinned requirements/agent-study.txt. Ordinary execution
is offline. Results contain the actual agent commit, installation provenance,
fixture SHA256, environment, tool trace and test seeds 0–7.

## Remaining validation boundaries

Independent quadrature checks the direct cone formulas across eight seeds;
analytic, zero-bias, zero-slew, invalid-input and roundoff regression tests cover
edge behavior. This is AI-generated implementation and test evidence, not an
independent human scientific review. See validation/charge-bias-20270101.md.

Independent sample noise, timing error, drifting bias and unknown slew are outside
this model. SOC, thermal, energy-budget and commercial constraints can tighten
bounds and must be validated separately. No stability certification or dispatch.
Retain licensed measurements, calibrated bias/rate, field validation, independent
review and an authorized integration claim. Current protection access returns 403;
empty rulesets do not prove absence of protections. Published PR, merged main and
deployed documentation remain distinct states.
