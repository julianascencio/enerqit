Common recharge commitments
======================================================================

:doc:`/gallery/plot_common_recharge` chooses a single charging vector before the
service path is known. Every declared path has its own inventory trajectory but
shares initial energy, charging permissions and purchase prices. No probabilities
are needed. This is open-loop robust feasibility, not adaptive recourse.

For path j and interval t, with elapsed UTC duration h:

.. math::

   s_{j,t+1}=e^{-k_{j,t} h_t}s_{j,t}+\phi_{j,t}(\eta_c q_t-d_{j,t}/\eta_d-a_{j,t}-k_{j,t}R).

Here a is auxiliary DC MW, k is a continuous loss rate (1/hour), R is an
inaccessible physical DC reserve, and phi=(1-exp(-k*h))/k (h when k=0).
Rates default to aligned known common values; optional paired rate rows are described below. Auxiliaries default to a shared profile;
optional ``auxiliary_paths_dc_mw`` pairs one auxiliary profile with each service
path, mutually exclusive with ``auxiliary_dc_mw``. Both inventory bounds apply
to every joint scenario. These optional inputs default to zero, preserving the original
lossless model. Losses apply during charging too. Capacity/initial/terminal
inventory exclude R; its losses still require replenishment. Constant forcing
makes each interval monotone, so endpoint constraints suffice.

Minimize sum(h*q*price), subject to 0 <= q <= import permission, usable inventory
between zero and capacity, and terminal inventory above the declared minimum.
Charge permission must be zero wherever any path requests discharge. The sparse
LP is bounded to 64 paths and 4096 path-interval entries; its size is O(m*n).
Independent activation replay checks every path. Individual single-path optima
are optimistic information-relaxed bounds, not implementable common policies.
No expected-cost claim is possible without justified path probabilities.

Units are AC MW, DC MWh, hours and EUR/AC MWh. Terminal surplus has no sale or
salvage credit. Negative prices, simultaneous charge/discharge, unseen loss
rates, adaptive feedback and unseen paths are excluded. Unit efficiency in the gallery
is an illustrative assumption, not measured performance; nonunit conversion is
tested. No quantum advantage is claimed. Operator validation remains necessary.

Loss-aware example and validation
-------------------------------------

:doc:`/gallery/plot_common_loss_recharge` combines service-path uncertainty with
known standing losses and auxiliaries. The synthetic common purchase costs
EUR14.3641 versus information-relaxed path optima EUR13.0553/EUR2.9792. The
EUR13.6914 loss/auxiliary-unaware plan violates the energy floor; it is not a
feasible saving. No statistical probabilities or realized revenue are claimed.

The API additionally returns path-by-boundary ``energy_dc_mwh`` and common
``purchase_ac_mwh``. Legacy zero-loss audits retain their original structure;
nonzero loss/auxiliary audits expose unclipped requested trajectories and
violations. Twelve seeded matrix-exponential polygon references independently
check optimality, and ODE integration checks every path within each interval.
Individual feasibility is insufficient: the shared feasible intersection can
be empty. See ``research/common-loss-20261212.md`` and the dated benchmark.

Auxiliary scenario uncertainty
-------------------------------------

:doc:`/gallery/plot_auxiliary_paths` shows why a high-consumption scenario alone
is insufficient: low consumption can exceed capacity with the same charging
commitment. In the synthetic example, EUR48 purchases feasibility for both
scenarios versus an infeasible EUR40 nominal plan. At 1.1 DC MWh capacity both
individual optima exist but their shared feasible intersection is empty.
The API checks auxiliary matrix shape and each row's finite/nonnegative bounds
through the existing single-path contract. This is a declared joint-scenario
guarantee, not a probability or arbitrary combination guarantee. See
``research/auxiliary-paths-20261214.md`` for independent validation and provenance.

Uncertain retention
-------------------

``loss_rate_paths_per_hour`` accepts one constant-rate-per-interval row per
service scenario, in 1/hour. It is mutually exclusive with shared
``loss_rate_per_hour``. Pair rows with auxiliary scenarios where appropriate;
this does not generate arbitrary cross-combinations. Each row has its own
exact transition and physical audit. Efficiencies and reserve remain common.
See :doc:`/gallery/plot_loss_paths` for the low-loss overflow counterexample.

Discrete charging steps
------------------------

``charge_step_limit_mw[t]`` bounds the absolute difference between consecutive
charging setpoints, using ``previous_charge_mw`` before interval zero. Values
are MW per boundary, independent of interval duration; they are not MW/hour
slew rates. No post-horizon transition is imposed. Individual optima relax these
limits and provide optimistic bounds only. Each successful common schedule
receives a separate numerical step audit. Default None preserves old behavior.
See :doc:`/gallery/plot_charge_steps`. Continuous net-power ramp dynamics,
thermal/current limits and equipment/grid-code certification remain excluded.
