"""Offline discharge power-limit study through the existing QML Engineer role."""

import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

from enerqit.benchmarking import environment
from enerqit.charge_windows import ChargeRestriction, compile_charge_windows
from enerqit.recharge import plan_recharge


def run_charge_windows_study() -> dict:
    """Execute a declared synthetic fixed-response audit with four registered tools."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/charge_windows_20261226.json').read_bytes()
    data=json.loads(raw)
    def solve(hours,caps,parents):
        return plan_recharge([data['discharge'][i] for i in parents],caps,hours,
            [data['prices'][i] for i in parents],capacity_dc_mwh=1,initial_dc_mwh=0,
            discharge_limit_mw=1,charge_efficiency=1,discharge_efficiency=1,
            terminal_dc_mwh=0,terminal_max_dc_mwh=0)

    def benchmark(_):
        grid=compile_charge_windows(data['hours'],data['caps'],[ChargeRestriction(*data['restriction'])])
        return dict(unrestricted=solve(data['hours'],data['caps'],[0,1,2]),
            refined=solve(grid['hours'],grid['charge_limit_mw'],grid['parent_index']),
            conservative=solve(data['hours'],grid['conservative_charge_limit_mw'],[0,1,2]),
            grid=grid,analytic_cost_eur=50,
            economics='Synthetic purchase expense only; unrestricted schedule violates declared window',
            methods='Classical LP and exact time partition; no quantum-inspired or hybrid execution')

    def sensitivity(_):
        return {str(t):compile_charge_windows(data['hours'],data['caps'],[ChargeRestriction(t,1,0)])
                for t in (0,.25,.5,.75)}

    r=run_quantum_research_study(
        dict(objective='Plan recharge with subinterval charging restrictions',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(next_action='Calibrate usable capacity and convert BMS SOC into the declared usable-energy fraction, then validate synchronized AC/DC response; retain commercial and independent review.',execution_authorized=False)))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),
             agent_commit=data['agent_commit'],test_seeds=list(range(8)),
             agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    path=Path('results/charge-windows.json')
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run_charge_windows_study(),indent=2,allow_nan=False)+'\n')
    print(path)
