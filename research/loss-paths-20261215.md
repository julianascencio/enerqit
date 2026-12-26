# 15 December 2026: finite retention scenarios

Resumed verified PR28 head aa9616ed9d7ba71e16959cdfcf01139f1242dfe7.
Main 9095476eb730e580103bca0a85f8a8b267c5f6fc and agent main
93aca7194007fde19afef86ab2a8c6f9b76568c4 are unchanged. Reused the verified
role/13-skill/registered-tool contracts. No EDI connector reused; retain last
capability inspection f4751cccf55ce444e965657841b8e10d517d6436. The prior local
checkout was unavailable; recovered the published branch into an isolated
checkout. No active EnerQit worker/integration claim appeared in company state.

## Candidate comparison

Searches covered PV, wind, storage, hydro, grids, flexibility, markets and
industrial/data-center demand in the preceding 72 hours, extending to seven days.

| Candidate | Dates/evidence | Importance, tractability and decision |
|---|---|---|
| [NESO status report](https://www.neso.energy/document/391601/download) | Dated 14 December, primary PDF opened; next-24-hour forecasts separate from yesterday's market summary | High grid/flexibility importance; aggregate information is not storage retention calibration. Existing reserve/forecasting work overlaps. Retain observations gap |
| [Innergex wind commissioning](https://www.innergex.com/en/media/mmbc-and-innergex-announce-commercial-operation-of-the-mesgig-ugjusn-2-wind-project) | Search indexed as fresh; primary page exposes title but no event/publication date or technical body | Operationally relevant but insufficient verified engineering inputs; retain full-release retrieval gap, do not infer commissioning date |
| [IEA flexibility](https://www.iea.org/reports/electricity-2026/flexibility) | 2026 report, primary chapter opened; exact publication day not established here, not claimed as fresh news | High cross-sector flexibility relevance; general context and no asset calibration. Existing methods cover broad dispatch topics |
| Retention parameter uncertainty | Backlog explicitly retained 14 December, one day old | Selected bounded extension of common recharge: paired finite loss-rate paths, independently soluble reference and clear overflow counterexample; no duplicate PR |

## Question and method

A storage engineer chooses one AC charging vector before the effective loss path
is known. Minimize purchase EUR, satisfy every declared scenario's usable DC
floor/capacity/terminal minimum and common charging permission. The optional
loss_rate_paths_per_hour matrix is aligned with service/auxiliary rows and
mutually exclusive with shared loss_rate_per_hour. Exact exponential transitions
and each replay use that row's rate. Defaults preserve the existing public API.
Efficiencies/reserve remain common. This is finite-scenario feasibility, not a
probabilistic guarantee or arbitrary parameter uncertainty. No adaptive controls.

For ds/dt = eta_c*q - d/eta_d - aux - k*(s+reserve), constant interval inputs
permit exact propagation. The independent small-instance reference eliminates
states with 2x2 matrix exponentials, intersects affine bounds on the only charging
variable, and checks continuous ODE trajectories. Eight seeds 0..7 cover nonunit
efficiencies, reserve, variable durations and paired auxiliaries. Invalid shape,
negative/nonfinite/too-large rates, input exclusion and compatibility are tested.

## Reproduction, data and economic limits

`python -m enerqit.loss_paths_study` and
`MPLBACKEND=Agg python docs/examples/plot_loss_paths.py` after
`pip install -e '.[dev,docs]' -r requirements/agent-study.txt`.
The ordinary study runs offline; actual existing generic QML role executes four
registered callbacks plus finish (scripted, not LLM). Numerical methods remain
in EnerQit. No integration PR or credential needed.

Inputs are MIT-authored synthetic assumptions, not observations: two one-hour UTC
intervals starting 15 December 00:00Z, [0,1] AC MW service, [2,0] MW charging caps,
40 EUR/MWh, 1.5 usable DC MWh capacity, zero initial/terminal minimum, unit
conversion efficiencies and zero auxiliaries/reserve. Rate alternatives [0,0]
and [.1,.1] 1/hour are a stress test, not typical battery self-discharge.
The high-rate path requires q>=exp(.1), the zero-rate peak requires q<=capacity.
The optimum is 40*exp(.1) EUR versus nominal EUR40, which violates the high-rate
floor. At capacity 1.08 MWh both individual schedules are feasible but no common
schedule exists. Additional purchase is not expected cost or realized savings.

Capacity and rate sensitivities include a zero-rate ablation; 2/8/64-scenario
scaling has two intervals and one timing per size, including individual baselines
and audits. No robust guarantee for unseen scenarios, no performance claim at
the 4096-entry bound. Classical LP and independent references only; no
quantum-inspired, hybrid, circuit or physical QPU execution.

Source response hashes unavailable (null); no articles or observed datasets
copied. Fixture hash, seeds, package versions, installed-agent commit and actual
trace are recorded in benchmarks/results/loss-paths-20261215.json. NESO PDF states
OGL v1.0; IEA page states CC BY4.0; neither is used as numerical calibration.

AI-authored code/tests/documentation do not constitute independent scientific
approval. Retain measured calibration, arbitrary efficiency/reserve uncertainty,
adaptive information sets, net connection/internal sharing, thermal/ramp/current
constraints and source retrieval gaps. Next measure retention and jointly approve
scenarios, import rights and commitment timing. Publication/CI are separate from
local validation; provider result records the exact published head. No merge
without current integration claim and all evidence gates; no release/deployment.

Local checks and measured outputs: `validation/loss-paths-20261215.md`.
