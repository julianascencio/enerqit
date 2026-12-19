Continuous inventory audit
========================================

Use ``audit_ramp_inventory`` for instantaneous net DC boundary power, positive
into storage, interpolated linearly over elapsed UTC hours. Interval-average
observations and raw AC setpoints are not interchangeable with these inputs.
Conversion and auxiliary accounting belong upstream. Usable inventory and
capacity exclude inaccessible reserve; both usable and reserved energy incur
interval-constant standing loss.

The analytic solution of ``dE/dt=u(t)-k*(E+R)`` is evaluated at endpoints and
any interior stationary point. The derivative obeys ``v'=b-k*v`` and is monotone
or constant within each interval, so there is at most one interior extremum.
Stable exponential and series evaluation handles zero and near-zero loss rates.
The returned extrema times are relative to each interval start, in hours.

Negative inventory is extrapolation used to reject the request, not delivered
energy. No clipping, dispatch, optimizer or controller executes. After a floor
breach, extrapolated standing loss can become negative; do not interpret later
values or loss sensitivity as physically achieved operation or mitigation.
Feasibility tolerance is 1e-8 DC MWh and numerical accuracy still depends on
input scale. Inputs permit at most 4096 intervals and bound each decay product
to 50. Runtime and storage grow linearly; root solving adds work only where
an interior extremum exists.

The endpoint ablation passes the synthetic [-1,+1] MW ramp with initial 0.1 MWh
and one-hour duration. The continuous audit rejects its -0.15 MWh interior
minimum. A mirrored case reaches 1.15 MWh against 1 MWh capacity. These are
analytic counterexamples, not field observations, tariffs or realized savings.

See :doc:`gallery/plot_ramp_inventory` for the actual registered QML role trace,
sensitivity and reproduction. Existing :doc:`common_recharge` charging-step
constraints operate on piecewise-constant setpoints; this audit does not make
that optimizer ramp-aware. The earlier ``audit_linear_ramps`` audits power
shortage/spill, not battery inventory. Thermal/current limits, nonlinear control,
measured calibration and grid certification remain outside this audit.

.. automodule:: enerqit.ramp_inventory
   :members:
