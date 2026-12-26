Shared import recharge planning
======================================================================

:doc:`/gallery/plot_shared_import` coordinates independent battery inventories
behind a gross charging cap. It extends the existing single-asset recharge model;
shared-export dispatch addresses a different constraint and remains unchanged.

In the default lossless model, for asset i and interval t:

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
No inference of import rights from old export infrastructure is permitted. Tariffs, negative prices, probabilistic reliability, internal power exchange
and operational control are not modeled. Optional standby losses and auxiliary
demand are described below. Unit
conversion efficiency in the example is an assumption; nonunit values are tested.

Loss-aware portfolio recharge
-------------------------------------

:doc:`/gallery/plot_shared_loss_recharge` allocates scarce charging capacity among
stores with different continuous loss rates. Asset dictionaries optionally accept
``loss_rate_per_hour``, ``auxiliary_dc_mw`` and ``reserved_dc_mwh`` following
:doc:`loss_recharge`. Losses apply during charging too. Defaults preserve the
legacy zero-loss model. Reserve is excluded from usable capacity but its losses
are replenished. Rates and auxiliaries are deterministic per-asset profiles.

The sparse LP uses exact constant-input transitions and separate per-asset states;
all charging flows share the gross import cap. Outputs add ``energy_dc_mwh``
(asset-by-boundary) and total ``purchase_ac_mwh``. Loss-aware audits expose
unclipped requested trajectories; legacy audits are unchanged for zero physics.

The synthetic example costs EUR2.136433, matching an analytic allocation reference.
Independent schedules violate the site cap; early-only charging is a feasible
EUR2.241604 baseline. No real savings or observed battery performance is claimed.
Eight seeded matrix-exponential threshold references and continuous ODE checks
validate nonunit efficiencies, unequal durations, auxiliaries and physical reserve.
This remains gross import accounting without internal transfers or network flows.
