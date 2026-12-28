"""Offline heterogeneous-loss portfolio study using the existing QML Engineer."""
import hashlib
import importlib.metadata
import json
from importlib.resources import files
from pathlib import Path

import numpy as np

from enerqit.benchmarking import environment
from enerqit.shared_import import plan_shared_import


def run_shared_loss_study() -> dict:
    """Execute four registered tools; scripted planning, no network/LLM/QPU."""
    from energy_agents.quantum_ml import run_quantum_research_study
    raw=files('enerqit').joinpath('data/shared_loss_20261213.json').read_bytes()
    data=json.loads(raw)
    a=data['inputs']

    def benchmark(_):
        aware=plan_shared_import(**a)
        early=plan_shared_import(**dict(a,site_import_mw=[3,0,0]))
        # Terminal constraints: q_early*exp(-2k)+q_late*exp(-k)>=1.
        # Marginal expense saved per late MW is exp(k)-1; allocate scarce late
        # import to k=.1 first. Capacity is slack and early import remains <3.
        reference=float(np.exp(.2)-np.exp(.1)+np.exp(.02)+1)
        individual=np.sum([r['charge_mw'] for r in aware['individual']],axis=0)
        return dict(shared=aware,early_only=early,analytic_cost_eur=reference,
                    gap_eur=aware['cost_eur']-reference,
                    independent_site_mw=individual.tolist(),
                    independent_cap_violation_mw=float(max(individual-np.array(a['site_import_mw']))),
                    independent_cost_eur=sum(r['cost_eur'] for r in aware['individual']),
                    economics='Synthetic purchase expense. Independent minima violate the connection cap; their lower expense is not attainable. No revenue or realized savings.',
                    solver_class='Classical sparse LP; analytic reference, no quantum/hybrid execution')

    def sensitivity(_):
        def compact(r):
            return {k:r[k] for k in ('status','cost_eur','variables','runtime_s') if k in r}
        return dict(late_cap={str(c):compact(plan_shared_import(**dict(a,site_import_mw=[3,c,0]))) for c in (0,.5,1,2,3)},
                    scaling={str(m):compact(plan_shared_import(a['assets']*(m//2),a['hours'],a['price_eur_mwh'],[3*m/2,m/2,0])) for m in (2,8,32)},
                    limits='Deterministic cap sensitivity, not probabilistic uncertainty; identical time grid required.')
    r=run_quantum_research_study(dict(objective='Allocate scarce shared import under heterogeneous standing losses',classification='synthetic'),
        dict(inspect_evidence=lambda _:data,benchmark_methods=benchmark,assess_sensitivity=sensitivity,
             prepare_handoff=lambda _:dict(quantum_used=False,hybrid_used=False,next_action='Verify gross import rights, meter boundaries, measured losses and simultaneous obligations.',limits='No internal energy transfers, network flows, stochastic service, thermal/ramp/current constraints or dispatch authority.')))
    if not r['success']:
        raise RuntimeError(r['trace'])
    r.update(fixture_sha256=hashlib.sha256(raw).hexdigest(),environment=environment(),agent_commit=data['agent_commit'],test_seeds=list(range(8)),agent_install=json.loads(importlib.metadata.distribution('energy-agents').read_text('direct_url.json') or '{}'))
    return r


if __name__=='__main__':
    p=Path('results/shared-loss.json')
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(run_shared_loss_study(),indent=2,allow_nan=False)+'\n')
    print(p)
