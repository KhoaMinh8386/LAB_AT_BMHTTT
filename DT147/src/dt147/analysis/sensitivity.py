"""Sensitivity analysis sweeping cognitive simulation parameters by +/- 20%."""

from typing import Any, Dict, List

import numpy as np
import pandas as pd

from dt147.guides.baseline import BaselineGuide
from dt147.guides.variant import RoleAwareGuide
from dt147.personas.generator import PersonaGenerator
from dt147.scenarios.catalog import SCENARIOS_CATALOG
from dt147.simulation.agent import AgentParameters
from dt147.simulation.sus_model import SimulatedSUSModel
from dt147.simulation.usability_sim import UsabilitySimulator
from dt147.utils.guards import assert_local_only


def run_parameter_sensitivity_sweep(
    seed: int = 2026,
    n_personas: int = 15,
    n_scenarios: int = 5,
) -> pd.DataFrame:
    """Evaluate stability of H1 and H2 when shifting behavioral parameters by +/- 20%."""
    assert_local_only()
    base_params = AgentParameters()

    # Parameter sweep grid (+/- 20%)
    sweeps = [
        ("Nominal (Baseline Parameters)", {}),
        ("Skill +20%", {"beta_skill": base_params.beta_skill * 1.20}),
        ("Skill -20%", {"beta_skill": base_params.beta_skill * 0.80}),
        ("Anxiety +20%", {"beta_anxiety": base_params.beta_anxiety * 1.20}),
        ("Anxiety -20%", {"beta_anxiety": base_params.beta_anxiety * 0.80}),
        ("Trust +20%", {"beta_trust": base_params.beta_trust * 1.20}),
        ("Trust -20%", {"beta_trust": base_params.beta_trust * 0.80}),
        ("Guide Clarity +20%", {"gamma_guide": base_params.gamma_guide * 1.20}),
        ("Guide Clarity -20%", {"gamma_guide": base_params.gamma_guide * 0.80}),
        (
            "Adverse Environment (Anxiety +20%, Skill -20%)",
            {
                "beta_anxiety": base_params.beta_anxiety * 1.20,
                "beta_skill": base_params.beta_skill * 0.80,
            },
        ),
    ]

    gen = PersonaGenerator()
    personas = gen.generate_personas(n=n_personas, seed=seed)
    scenarios = SCENARIOS_CATALOG[:n_scenarios]
    baseline_guide = BaselineGuide()
    variant_guide = RoleAwareGuide()
    sus_model = SimulatedSUSModel()

    records: List[Dict[str, Any]] = []

    for sweep_label, overrides in sweeps:
        # Construct perturbed parameters
        p_dict = base_params.model_dump()
        p_dict.update(overrides)
        pert_params = AgentParameters(**p_dict)

        sim = UsabilitySimulator(agent_params=pert_params)

        b_strict_list: List[bool] = []
        v_strict_list: List[bool] = []
        b_sus_list: List[float] = []
        v_sus_list: List[float] = []

        for p in personas:
            for scn in scenarios:
                b_res = sim.run_trial(p, scn, baseline_guide, run_id="B", seed=seed)
                v_res = sim.run_trial(p, scn, variant_guide, run_id="V", seed=seed)

                b_strict_list.append(b_res.strict_task_success)
                v_strict_list.append(v_res.strict_task_success)

                b_sus = sus_model.generate_sus(b_res, seed=seed)
                v_sus = sus_model.generate_sus(v_res, seed=seed)

                b_sus_list.append(b_sus.sus_score)
                v_sus_list.append(v_sus.sus_score)

        b_strict_pct = float(np.mean(b_strict_list) * 100.0)
        v_strict_pct = float(np.mean(v_strict_list) * 100.0)
        strict_delta = round(v_strict_pct - b_strict_pct, 2)

        b_sus_mean = float(np.mean(b_sus_list))
        v_sus_mean = float(np.mean(v_sus_list))
        sus_delta = round(v_sus_mean - b_sus_mean, 2)

        # Check preregistered criteria under sensitivity
        h1_holds = strict_delta > 0.0
        h2_holds = sus_delta >= 5.0

        records.append(
            {
                "parameter_variation": sweep_label,
                "baseline_strict_pct": round(b_strict_pct, 2),
                "variant_strict_pct": round(v_strict_pct, 2),
                "strict_advantage_pct": strict_delta,
                "baseline_mean_sus": round(b_sus_mean, 2),
                "variant_mean_sus": round(v_sus_mean, 2),
                "sus_advantage": sus_delta,
                "h1_robust": h1_holds,
                "h2_robust": h2_holds,
                "overall_conclusion_robust": h1_holds and h2_holds,
            }
        )

    return pd.DataFrame(records)
