"""Offline capacity/SOC readiness study through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.capacity_soc import audit_capacity_soc_box
from enerqit.efficiency_box import audit_efficiency_box


def run_capacity_soc_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/capacity_soc_20261221.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        nominal=audit_efficiency_box(a['net_ac_mw'],a['hours'],initial_dc_mwh=.8,
            capacity_dc_mwh=1,charge_efficiency_bounds=[.8,1],discharge_efficiency_bounds=[.8,1])
        coupled=audit_capacity_soc_box(**a)
        overflow=audit_capacity_soc_box(**dict(a,net_ac_mw=[.2,.2]))
        idle=audit_capacity_soc_box(**dict(a,net_ac_mw=[0,0],initial_usable_soc_bounds=[.8,.8]))
        return dict(nominal=nominal,coupled=coupled,overflow=overflow,idle=idle,
                    hand_reference=dict(worst_initial_dc_mwh=.75*.8,
                        required_discharge_dc_mwh=.6/.8,available_ac_mwh=.75*.8*.8,
                        requested_ac_mwh=.6,undeliverable_ac_mwh=.6-.75*.8*.8,
                        false_independent_idle_excess_dc_mwh=.8*1.2-.8),
                    methods='Classical physical audits only; no quantum-inspired, hybrid, circuit or hardware execution',
                    economics='0.12 AC MWh cannot be supplied in the worst declared case; no market price, tariff, penalty or realized revenue modeled')

    def sensitivity(_):
        return dict(capacity_lower_bound={str(v):audit_capacity_soc_box(**dict(a,
                    usable_capacity_dc_mwh_bounds=[v,1.2])) for v in (.6,.8,1.,1.2)},
                    scaling={str(n):audit_capacity_soc_box(**dict(a,net_ac_mw=[0]*(n+1),
                    hours=[1]*n))['runtime_s'] for n in (1,64,2048)})

    r=run_quantum_research_study(
        dict(objective='Screen a fixed battery service while preserving capacity/SOC dependence',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/capacity-soc.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_capacity_soc_study(),indent=2,allow_nan=False)+'\n')
    print(path)
