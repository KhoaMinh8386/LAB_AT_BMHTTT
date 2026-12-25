"""Ablation study module assessing marginal contribution of each role-aware guide component."""

from typing import Any, Dict, List

import numpy as np
import pandas as pd

from dt147.analysis.stats import bootstrap_diff_ci
from dt147.utils.guards import assert_local_only


def compute_ablation_contributions(df: pd.DataFrame) -> pd.DataFrame:
    """Assess marginal performance drop when removing individual guide components."""
    assert_local_only()
    records: List[Dict[str, Any]] = []

    # Reference condition: full variant
    full_var = df[df["guide_name"] == "variant"].sort_values(["seed", "persona_id", "scenario_id"])
    full_strict = float(full_var["strict_task_success"].mean() * 100.0)
    full_sus = float(full_var["sus_score"].mean())

    ablation_map = {
        "variant_ablate_scripts": "Communication Scripts (Anxiety Reduction)",
        "variant_ablate_escalation": "Escalation Decision Tree (Emergency Gate)",
        "variant_ablate_privacy": "Zero-Credential Protocol (PIN Protection)",
        "variant_ablate_self_reliance": "Self-Reliance Keywords (Coaching Prompt)",
        "variant_ablate_reverification": "Reverification & Clean Remote Exit",
    }

    for abl_guide, module_desc in ablation_map.items():
        abl_sub = df[df["guide_name"] == abl_guide].sort_values(
            ["seed", "persona_id", "scenario_id"]
        )
        if abl_sub.empty:
            continue

        abl_strict = float(abl_sub["strict_task_success"].mean() * 100.0)
        abl_sus = float(abl_sub["sus_score"].mean())

        # Marginal drop = Full Variant - Ablated Variant
        drop_strict = round(full_strict - abl_strict, 2)
        drop_sus = round(full_sus - abl_sus, 2)

        # Bootstrap 95% CI on SUS drop
        _, ci_low_sus, ci_high_sus = bootstrap_diff_ci(
            abl_sub["sus_score"].values,
            full_var["sus_score"].values,
            n_boot=1500,
        )

        records.append(
            {
                "ablated_guide_condition": abl_guide,
                "removed_component": module_desc,
                "full_variant_strict_pct": round(full_strict, 2),
                "ablated_strict_pct": round(abl_strict, 2),
                "marginal_strict_drop_pct": drop_strict,
                "full_variant_sus": round(full_sus, 2),
                "ablated_sus": round(abl_sus, 2),
                "marginal_sus_drop": drop_sus,
                "sus_drop_ci_95_low": ci_low_sus,
                "sus_drop_ci_95_high": ci_high_sus,
                "relative_importance_rank": 0,  # will assign below
            }
        )

    res_df = pd.DataFrame(records)
    if not res_df.empty:
        # Rank by marginal SUS drop descending
        res_df = res_df.sort_values(by="marginal_sus_drop", ascending=False).reset_index(drop=True)
        res_df["relative_importance_rank"] = np.arange(1, len(res_df) + 1)

    return res_df
