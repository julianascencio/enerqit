Common recharge commitments
======================================================================

:doc:`/gallery/plot_common_recharge` chooses a single charging vector before the
service path is known. Every declared path has its own inventory trajectory but
shares initial energy, charging permissions and purchase prices. No probabilities
are needed. This is open-loop robust feasibility, not adaptive recourse.

For path j and interval t, with elapsed UTC duration h:

.. math::

   s_{j,t+1}=s_{j,t}+h_t(\eta_c q_t-d_{j,t}/\eta_d).

Minimize sum(h*q*price), subject to 0 <= q <= import permission, usable inventory
between zero and capacity, and terminal inventory above the declared minimum.
Charge permission must be zero wherever any path requests discharge. The sparse
LP is bounded to 64 paths and 4096 path-interval entries; its size is O(m*n).
Independent activation replay checks every path. Individual single-path optima
are optimistic information-relaxed bounds, not implementable common policies.
No expected-cost claim is possible without justified path probabilities.

Units are AC MW, DC MWh, hours and EUR/AC MWh. Terminal surplus has no sale or
salvage credit. Negative prices, simultaneous charge/discharge, standby losses,
adaptive feedback and unseen paths are excluded. Unit efficiency in the gallery
is an illustrative assumption, not measured performance; nonunit conversion is
tested. No quantum advantage is claimed. Operator validation remains necessary.
