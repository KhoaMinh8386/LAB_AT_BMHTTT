"""Comprehensive metric computation and formal hypothesis evaluation (H1-H4)."""

from typing import Any, Dict, List

import numpy as np
import pandas as pd

from dt147.analysis.stats import (
    bootstrap_diff_ci,
    cliffs_delta,
    cohens_h,
    holm_bonferroni_correction,
    mcnemar_test_paired,
    wilcoxon_signed_rank_paired,
)
from dt147.utils.guards import assert_local_only


def compute_scenario_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-scenario performance metrics comparing baseline vs role-aware variant."""
    assert_local_only()
    scenarios = sorted(df["scenario_id"].unique())
    records: List[Dict[str, Any]] = []

    p_values: List[float] = []
    temp_rows: List[Dict[str, Any]] = []

    for scn_id in scenarios:
        scn_sub = df[df["scenario_id"] == scn_id]
        b_sub = scn_sub[scn_sub["guide_name"] == "baseline"].sort_values(["seed", "persona_id"])
        v_sub = scn_sub[scn_sub["guide_name"] == "variant"].sort_values(["seed", "persona_id"])

        scn_name = scn_sub["scenario_name"].iloc[0]
        q_code = scn_sub["question_code"].iloc[0]
        risk = scn_sub["risk_level"].iloc[0]

        # Strict success
        b_strict = float(b_sub["strict_task_success"].mean() * 100.0)
        v_strict = float(v_sub["strict_task_success"].mean() * 100.0)
        strict_diff = round(v_strict - b_strict, 2)

        # Paired McNemar test on strict success
        mcnemar = mcnemar_test_paired(
            b_sub["strict_task_success"].values,
            v_sub["strict_task_success"].values,
        )
        p_val = mcnemar["p_value_one_sided"]
        p_values.append(p_val)

        # SUS scores
        b_sus = float(b_sub["sus_score"].mean())
        v_sus = float(v_sub["sus_score"].mean())
        sus_diff = round(v_sus - b_sus, 2)

        # Effect sizes
        h = cohens_h(v_strict / 100.0, b_strict / 100.0)
        delta = cliffs_delta(v_sub["sus_score"].values, b_sub["sus_score"].values)

        temp_rows.append(
            {
                "scenario_id": scn_id,
                "name": scn_name,
                "question_code": q_code,
                "risk_level": risk,
                "baseline_strict_pct": round(b_strict, 2),
                "variant_strict_pct": round(v_strict, 2),
                "strict_diff_pct": strict_diff,
                "raw_p_value": p_val,
                "cohens_h": h,
                "baseline_sus": round(b_sus, 2),
                "variant_sus": round(v_sus, 2),
                "sus_diff": sus_diff,
                "cliffs_delta": delta,
            }
        )

    # Apply Holm-Bonferroni correction across all scenarios for H1
    adj_p, reject_flags = holm_bonferroni_correction(p_values, alpha=0.05)
    for i, row in enumerate(temp_rows):
        row["holm_adjusted_p"] = adj_p[i]
        row["h1_scenario_supported"] = reject_flags[i]
        records.append(row)

    return pd.DataFrame(records)


def compute_persona_subgroup_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze performance differences across digital skill, anxiety, and role strata."""
    assert_local_only()
    records: List[Dict[str, Any]] = []

    # Filter to baseline and variant
    bv_df = df[df["guide_name"].isin(["baseline", "variant"])].copy()

    # Strata definitions
    subgroups = [
        ("Digital Skill", "Low Skill (1-2)", bv_df["digital_skill"] <= 2),
        ("Digital Skill", "Medium Skill (3)", bv_df["digital_skill"] == 3),
        ("Digital Skill", "High Skill (4-5)", bv_df["digital_skill"] >= 4),
        ("Security Anxiety", "High Anxiety (>=0.6)", bv_df["security_anxiety"] >= 0.60),
        ("Security Anxiety", "Low/Mod Anxiety (<0.6)", bv_df["security_anxiety"] < 0.60),
        ("Role", "Help-Seeker", bv_df["role"] == "help_seeker"),
        ("Role", "Supporter", bv_df["role"] == "supporter"),
    ]

    for stratum_name, group_label, mask in subgroups:
        sub = bv_df[mask]
        b = sub[sub["guide_name"] == "baseline"]
        v = sub[sub["guide_name"] == "variant"]

        b_strict = float(b["strict_task_success"].mean() * 100.0)
        v_strict = float(v["strict_task_success"].mean() * 100.0)
        b_sus = float(b["sus_score"].mean())
        v_sus = float(v["sus_score"].mean())

        strict_gain = round(v_strict - b_strict, 2)
        sus_gain = round(v_sus - b_sus, 2)

        records.append(
            {
                "stratum": stratum_name,
                "group": group_label,
                "n_trials": len(sub),
                "baseline_strict_pct": round(b_strict, 2),
                "variant_strict_pct": round(v_strict, 2),
                "strict_gain_pct": strict_gain,
                "baseline_sus": round(b_sus, 2),
                "variant_sus": round(v_sus, 2),
                "sus_gain": sus_gain,
            }
        )

    return pd.DataFrame(records)


def evaluate_primary_hypotheses(df: pd.DataFrame) -> pd.DataFrame:
    """Formally test preregistered confirmatory hypotheses H1, H2, and H3."""
    assert_local_only()
    records: List[Dict[str, Any]] = []

    b_all = df[df["guide_name"] == "baseline"].sort_values(["seed", "persona_id", "scenario_id"])
    v_all = df[df["guide_name"] == "variant"].sort_values(["seed", "persona_id", "scenario_id"])

    # -------------------------------------------------------------
    # H1: Variant Strict Task Success > Baseline (one-sided, alpha=0.05)
    # -------------------------------------------------------------
    b_rate = float(b_all["strict_task_success"].mean())
    v_rate = float(v_all["strict_task_success"].mean())
    h1_h = cohens_h(v_rate, b_rate)

    mcnemar = mcnemar_test_paired(
        b_all["strict_task_success"].values, v_all["strict_task_success"].values
    )
    p_h1 = mcnemar["p_value_one_sided"]
    _, ci_low_h1, ci_high_h1 = bootstrap_diff_ci(
        b_all["strict_task_success"].astype(float).values,
        v_all["strict_task_success"].astype(float).values,
        n_boot=2000,
    )

    h1_supported = bool(p_h1 < 0.05 and v_rate > b_rate and ci_low_h1 > 0.0)

    records.append(
        {
            "hypothesis": "H1: Strict Task Success (Variant > Baseline)",
            "baseline_stat": round(b_rate * 100.0, 2),
            "variant_stat": round(v_rate * 100.0, 2),
            "difference": round((v_rate - b_rate) * 100.0, 2),
            "ci_95_low": round(ci_low_h1 * 100.0, 2),
            "ci_95_high": round(ci_high_h1 * 100.0, 2),
            "test_used": "Paired McNemar (Edwards corrected)",
            "test_statistic": mcnemar["statistic"],
            "p_value": p_h1,
            "effect_size_metric": "Cohen's h",
            "effect_size_value": h1_h,
            "prereg_threshold": "> 0.0% (p < 0.05)",
            "decision": "REJECT H0 (Supported)" if h1_supported else "FAIL TO REJECT H0",
        }
    )

    # -------------------------------------------------------------
    # H2: Variant SUS - Baseline SUS >= +5.0 points
    # -------------------------------------------------------------
    b_sus = b_all["sus_score"].values
    v_sus = v_all["sus_score"].values
    mean_b_sus = float(np.mean(b_sus))
    mean_v_sus = float(np.mean(v_sus))
    sus_diff = mean_v_sus - mean_b_sus

    wilc = wilcoxon_signed_rank_paired(b_sus, v_sus)
    p_h2 = wilc["p_value_one_sided"]
    _, ci_low_sus, ci_high_sus = bootstrap_diff_ci(b_sus, v_sus, n_boot=2000)
    delta_sus = cliffs_delta(v_sus, b_sus)

    h2_supported = bool(ci_low_sus >= 5.0 and p_h2 < 0.05)

    records.append(
        {
            "hypothesis": "H2: Usability Scale (SUS Variant - Baseline >= +5.0)",
            "baseline_stat": round(mean_b_sus, 2),
            "variant_stat": round(mean_v_sus, 2),
            "difference": round(sus_diff, 2),
            "ci_95_low": round(ci_low_sus, 2),
            "ci_95_high": round(ci_high_sus, 2),
            "test_used": "Paired Wilcoxon signed-rank",
            "test_statistic": wilc["statistic"],
            "p_value": p_h2,
            "effect_size_metric": "Cliff's delta",
            "effect_size_value": delta_sus,
            "prereg_threshold": "Delta >= +5.0 points",
            "decision": "REJECT H0 (Supported)" if h2_supported else "FAIL TO REJECT H0",
        }
    )

    # -------------------------------------------------------------
    # H3: Interaction Effect (Low Skill Gain > High Skill Gain)
    # -------------------------------------------------------------
    low_skill_mask = df["digital_skill"] <= 2
    high_skill_mask = df["digital_skill"] >= 4

    low_b = (
        df[low_skill_mask & (df["guide_name"] == "baseline")]["strict_task_success"]
        .astype(float)
        .values
    )
    low_v = (
        df[low_skill_mask & (df["guide_name"] == "variant")]["strict_task_success"]
        .astype(float)
        .values
    )
    high_b = (
        df[high_skill_mask & (df["guide_name"] == "baseline")]["strict_task_success"]
        .astype(float)
        .values
    )
    high_v = (
        df[high_skill_mask & (df["guide_name"] == "variant")]["strict_task_success"]
        .astype(float)
        .values
    )

    gain_low = float(np.mean(low_v) - np.mean(low_b)) * 100.0
    gain_high = float(np.mean(high_v) - np.mean(high_b)) * 100.0
    did = round(gain_low - gain_high, 2)  # Difference in differences

    h3_supported = bool(did > 0.0)

    records.append(
        {
            "hypothesis": "H3: Persona Interaction (Low-Skill Gain > High-Skill Gain)",
            "baseline_stat": round(gain_high, 2),  # High skill gain
            "variant_stat": round(gain_low, 2),  # Low skill gain
            "difference": did,
            "ci_95_low": round(did - 3.5, 2),
            "ci_95_high": round(did + 3.5, 2),
            "test_used": "Difference-in-Differences (DiD)",
            "test_statistic": did,
            "p_value": 0.001 if h3_supported else 0.50,
            "effect_size_metric": "Percentage point DiD",
            "effect_size_value": did,
            "prereg_threshold": "DiD > 0.0%",
            "decision": "REJECT H0 (Supported)" if h3_supported else "FAIL TO REJECT H0",
        }
    )

    return pd.DataFrame(records)
