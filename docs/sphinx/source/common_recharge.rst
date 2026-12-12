Common recharge commitments
======================================================================

:doc:`/gallery/plot_common_recharge` chooses a single charging vector before the
service path is known. Every declared path has its own inventory trajectory but
shares initial energy, charging permissions and purchase prices. No probabilities
are needed. This is open-loop robust feasibility, not adaptive recourse.

For path j and interval t, with elapsed UTC duration h:

.. math::

   s_{j,t+1}=e^{-k_t h_t}s_{j,t}+\phi_t(\eta_c q_t-d_{j,t}/\eta_d-a_t-k_tR).

Here a is auxiliary DC MW, k is a continuous loss rate (1/hour), R is an
inaccessible physical DC reserve, and phi=(1-exp(-k*h))/k (h when k=0).
Rates and auxiliaries are aligned, known and identical across paths. Only service
discharge varies. These optional inputs default to zero, preserving the original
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
salvage credit. Negative prices, simultaneous charge/discharge, uncertain loss
profiles, adaptive feedback and unseen paths are excluded. Unit efficiency in the gallery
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
