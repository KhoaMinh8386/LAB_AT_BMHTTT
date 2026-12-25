"""Error analysis module identifying procedural failure points and escalation confusion."""

from typing import Any, Dict, List

import pandas as pd

from dt147.utils.guards import assert_local_only


def compute_error_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze failure points, vulnerability patterns, and escalation confusion matrices."""
    assert_local_only()
    records: List[Dict[str, Any]] = []

    # Scenario error rates
    for scn_id, scn_sub in df.groupby("scenario_id"):
        scn_name = scn_sub["scenario_name"].iloc[0]
        q_code = scn_sub["question_code"].iloc[0]
        risk = scn_sub["risk_level"].iloc[0]

        total_trials = len(scn_sub)
        total_errors = int(scn_sub["error_count"].sum())
        error_rate = round(float(total_errors / total_trials), 3)

        # Baseline vs Variant error counts
        b_err = int(scn_sub[scn_sub["guide_name"] == "baseline"]["error_count"].sum())
        v_err = int(scn_sub[scn_sub["guide_name"] == "variant"]["error_count"].sum())

        # Escalation breakdown
        esc_counts = scn_sub["escalation_appropriateness"].value_counts().to_dict()
        tp = esc_counts.get("true_positive", 0)
        fp = esc_counts.get("false_positive", 0)
        tn = esc_counts.get("true_negative", 0)
        fn = esc_counts.get("false_negative", 0)

        records.append(
            {
                "scenario_id": scn_id,
                "name": scn_name,
                "question_code": q_code,
                "risk_level": risk,
                "total_trials": total_trials,
                "total_errors": total_errors,
                "avg_errors_per_trial": error_rate,
                "baseline_errors": b_err,
                "variant_errors": v_err,
                "error_reduction_count": b_err - v_err,
                "true_positives": tp,
                "false_positives": fp,
                "true_negatives": tn,
                "false_negatives": fn,
            }
        )

    return pd.DataFrame(records)


def compute_escalation_confusion_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Generate overall escalation appropriateness confusion table comparing Baseline vs Variant."""
    assert_local_only()
    bv_df = df[df["guide_name"].isin(["baseline", "variant"])]
    ct = pd.crosstab(
        bv_df["guide_name"],
        bv_df["escalation_appropriateness"],
        margins=True,
    )
    return ct.reset_index()
