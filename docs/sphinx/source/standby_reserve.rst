Standby reserve readiness
======================================================================

The :doc:`worked example </gallery/plot_standby_reserve>` finds the initial usable
DC energy needed to track every signed AC activation in declared interval bounds.
It extends the existing :doc:`storage_headroom` model without changing its APIs.
This is a new implementation of standard affine-system reachability, not a claim
of a new scientific algorithm. Open recharge work (PR20) is separate.

Physical convention and exact solution
----------------------------------------------------------------------

Let s be usable DC MWh above inaccessible physical inventory R; total stored
energy is s+R. In each consecutive elapsed UTC interval of length h, request p
is constant signed AC MW (positive discharge), q is constant DC auxiliary MW,
and k is a nonnegative loss rate in 1/hour. With conversion efficiencies:

.. math::

   u = \eta_c\max(-p,0)-\max(p,0)/\eta_d,\qquad
   \dot{s}=u-q-k(s+R).

The exact transition is s_next = a*s+b, a=exp(-k*h),
b=(u-q-k*R)*(1-a)/k; at zero k use b=(u-q)*h. ``expm1`` preserves the small-k
limit. Applying proportional loss only to usable energy would omit losses on R.
An optional terminal usable-energy lower bound is distinct from R.

Because the transition is increasing in initial state and decreasing in request,
all-upper and all-lower requests bound every path in the Cartesian uncertainty
set. Starting with terminal bounds [target, capacity], intersect each backwards
preimage [(L-b_min)/a, (U-b_max)/a] with [0, capacity]. Empty intersection proves
infeasibility. Constant forcing makes each within-interval trajectory monotone,
so checking interval boundaries suffices. This costs O(n) time and memory.

``standby_lp_reference`` independently optimizes initial inventory using explicit
states on both extreme paths (same coefficients, at most 128 intervals).
Independent tests enumerate every endpoint path using matrix exponentials, then
solve scalar LPs. Numerical tolerance in validation is not a physical reserve.
``audit_standby_activation`` reports the requested trajectory without clipping:
negative energy is a violation diagnostic, never physical delivery.

Evidence, results and practical use
----------------------------------------------------------------------

The `28 November NESO report <https://www.neso.energy/document/390851/download>`_
is current context only. `PyPSA's storage documentation
<https://docs.pypsa.org/latest/user-guide/optimization/storage/>`_ documents
standing-loss balances. This implementation integrates constant forcing during
an interval; it does not claim identical discretization to PyPSA. All numerical
inputs are synthetic MIT assumptions. No articles, observations or OEM data are
copied. Raw source-response hashes are unavailable; input bytes are SHA256-hashed.

The 11-hour scenario requires 1.349584 usable DC MWh versus 1.111111 without
standby, with zero gap to the classical LP. Old preparation violates the energy
floor by 0.235864 DC MWh under the requested path. Additional preparation costs
EUR26.497 at an assumed EUR100/MWh and 0.9 charging efficiency, conditional on
separate loss-free preparation and sufficient permission/time. No actual savings,
revenue or reserve settlement is estimated. No quantum method is needed.

The actual generic engineer at 142e941b879f746a3187fadb040640e1cd5f5726 invokes four
bounded callbacks; installed VCS provenance and complete trace accompany the
benchmark record. ``python -m enerqit.standby_study`` reproduces it after installing
``requirements/agent-study.txt``. All default execution is offline.

Limits: fixed parameters, no ramp/thermal/current constraints, no field calibration,
no correlated activation or uncertainty distribution. Measure authorized DC
auxiliary consumption, total inventory and loss versus temperature before choosing
an operational margin. AI-authored; automated validation is distinct from human
scientific review and real-asset validation. Nothing dispatches equipment.
