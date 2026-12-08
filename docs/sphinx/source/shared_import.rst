Shared import recharge planning
======================================================================

:doc:`/gallery/plot_shared_import` coordinates independent battery inventories
behind a gross charging cap. It extends the existing single-asset recharge model;
shared-export dispatch addresses a different constraint and remains unchanged.

For asset i and interval t:

.. math::

   s_{i,t+1}=s_{i,t}+h_t(\eta_{c,i}q_{i,t}-d_{i,t}/\eta_{d,i}),
   \qquad \sum_i q_{i,t}\le C_t.

Minimize sum(h*price*q) with per-asset charge permissions, capacity, initial and
terminal inventory bounds. All service obligations occur simultaneously and are
known. Independent asset optima omit the shared cap and form an optimistic lower
bound. Each resulting trajectory is checked with the existing activation replay.
The sparse LP has O(assets*intervals) size, bounded to 32 assets/4096 entries.

Units: AC MW, usable DC MWh, elapsed consecutive UTC hours, EUR/AC MWh. Usable
inventory excludes minimum SOC/reservations. Gross charging cannot be offset by
another asset's export: this is not a net point-of-connection power-flow model.
No inference of import rights from old export infrastructure is permitted. No
standby losses, tariffs, auxiliary demand, negative prices, probabilistic
reliability, internal power exchange or operational control is modeled. Unit
conversion efficiency in the example is an assumption; nonunit values are tested.
