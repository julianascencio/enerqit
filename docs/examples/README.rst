Example Gallery
===============

All numerical examples run locally on deterministic synthetic data. The battery
and batch-flexibility studies also include frozen factual news-evidence
manifests. Install their optional agent dependency with
``python -m pip install -r requirements/agent-study.txt``. None downloads a
plant dataset, connects to an operational platform, or uses quantum hardware.
Run an individual file from the repository root after installing the package.

The gallery covers three complementary parts of an EnerQit study:

* **Physical inference:** fixed-array orientation, tracker geometry, IV
  reconstruction and inverter response curves.
* **Optimization methods:** coupled configuration benchmarks and a small
  classical QAOA simulation with quantum-model export conventions.
* **Evidence and analysis:** daily ingestion, corrections and immutable
  study snapshots.

Each page includes the source code, generated results and downloadable Python
and notebook versions. Read the :doc:`input requirements </data_contract>` and
:doc:`method limitations </methods>` before adapting an example to real data.

:doc:`Bidirectional battery readiness <plot_storage_headroom>` demonstrates
charging headroom, an exact initial-energy envelope and actual engineer tools.

:doc:`Reservoir water allocation <plot_reservoir_water_budget>` adds a physical
water budget and actual registered engineer execution.

:doc:`Terminal water value <plot_terminal_water_value>` examines reservoir
depletion bias and common policy accounting through actual engineer tools.

The continuous ramp energy example audits energy hidden between setpoints.

Reserve recharge planning compares feasible recovery costs and no-recharge failure.

The standby-reserve example adds continuous standing-loss and auxiliary-load
readiness screening with an actual existing-agent trace.
