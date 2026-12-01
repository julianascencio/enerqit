Complete-path reserve readiness
======================================================================

:doc:`/gallery/plot_path_reserve` compares declared complete activation paths
with the existing Cartesian :doc:`storage_headroom` envelope. Each path starts
from the same inventory; state is never reset between intervals. This advances
an existing limitation, independently of open recharge and standby PRs.

For path j, cumulative DC change at boundary t is c[j,t], using the existing
signed AC power/efficiency balance. Intersect all inequalities
0 <= initial + c[j,t] <= capacity. Thus the admissible initial interval is
[-min(c), capacity-max(c)], including initial c=0 for every path. Minimum
capacity ignoring power limits is max(c)-min(c). Complexity is O(paths*intervals),
bounded to one million entries. The explicit state LP reference has at most
4096 entries. Power feasibility is checked separately. This is standard interval
intersection, not a novel scientific algorithm or quantum method.

Only listed complete paths are guaranteed. No probabilities, convex interpolation
or unseen-path coverage are claimed. Different paths can bind the lower and upper
initial bounds; taking the largest per-path capacity alone is incorrect.
No standby/ramp/thermal model is introduced. Boundary states suffice because
power is constant within each interval. Inputs are elapsed UTC hours, AC MW,
usable DC MWh and dimensionless efficiencies.

The `29 November NESO report <https://www.neso.energy/document/390856/download>`_
is context only. All numerical inputs are synthetic MIT assumptions. The
source-response hash is unavailable; authored fixture bytes are SHA256-hashed.
The two exclusive one-hour requests require 1.111111 DC MWh versus 2.222222
under the hourly box. The LP agrees. Adding the missing double-activation path
makes the 1.5 MWh case infeasible; direct replay at the smaller initial inventory
misses 1 AC MWh. This illustrates the consequence of an incomplete scenario set.

An assumed EUR100000/DC MWh gives EUR111111.11 difference in capacity cost across
DIFFERENT guarantees, not realized savings. Sensitivities and environment/trace
are stored under ``benchmarks/results/path-reserve-20261130.json``. The actual
QML Engineer commit is 142e941b879f746a3187fadb040640e1cd5f5726; four bounded tools
run offline with ``python -m enerqit.path_reserve_study``.

Next: verify complete admissible requests with an operator and validate missing
paths. AI-authored; independent human scientific review and field validation
remain outstanding. No deployment or dispatch authority.
