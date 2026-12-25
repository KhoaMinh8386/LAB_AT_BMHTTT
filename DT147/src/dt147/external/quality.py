"""External dataset quality audit (WP1) producing reports/external/data_quality.json."""

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

from dt147.utils.guards import assert_local_only


def _encode_cybersafe_ordinal(df: pd.DataFrame) -> pd.DataFrame:
    """Encode CyberSafe behavioral/awareness columns to numeric ordinal scores."""
    out = pd.DataFrame(index=df.index)
    for col in df.columns:
        if col.startswith(("Q1.", "Q2.", "Q3.", "Q4.")):
            continue
        s = df[col].astype(str).str.strip()
        # Use categorical codes or known orderings; for Spearman monotonicity check,
        # map common frequency/agreement/yes-no scales
        freq_map = {
            "Never": 1, "Rarely": 2, "Sometimes": 3, "Often": 4, "Always": 5,
            "No": 1, "Not sure": 2, "Don't know": 2, "I don't know": 2, "Yes": 3,
            "Very Low": 1, "Low": 2, "Moderate": 3, "High": 4, "Very High": 5,
            "Not confident at all": 1, "Slightly confident": 2, "Moderately confident": 3,
            "Very confident": 4, "Extremely confident": 5,
            "Not important": 1, "Slightly important": 2, "Moderately important": 3,
            "Very important": 4, "Extremely important": 5,
        }
        mapped = s.map(freq_map)
        if mapped.notna().sum() > len(df) * 0.5:
            out[col] = mapped.fillna(mapped.median())
        else:
            out[col] = pd.Categorical(s).codes.astype(float)
    return out


def run_external_quality_audit(
    cybersafe_raw_path: str | Path = "data/raw/external/cybersafe/CyberSafe_Raw_Dataset.csv",
    cybersafe_clean_path: str | Path = "data/raw/external/cybersafe/CyberSafe_Cleaned_Dataset.csv",
    output_path: str | Path = "reports/external/data_quality.json",
) -> dict:
    """Run quality audit on CyberSafe dataset and export JSON report."""
    assert_local_only()
    raw = pd.read_csv(cybersafe_raw_path)
    clean = pd.read_csv(cybersafe_clean_path)

    # Drop Timestamp from raw to compare 382 x 25 = 9550 cells
    raw_cmp = raw.drop(columns=["Timestamp"], errors="ignore")
    diff_cells = int((raw_cmp.values != clean.values).sum()) if raw_cmp.shape == clean.shape else -1
    missing_cells = int(clean.isna().sum().sum())
    dup_rows = int(clean.duplicated().sum())

    # Gender Other + Prefer not to say
    g_col = "Q2. What is your gender?"
    g_vals = clean[g_col].astype(str).str.strip().str.lower()
    other_pns_pct = float(g_vals.isin(["other", "prefer not to say"]).mean() * 100.0)

    # Below 18
    a_col = "Q1. What is your age group?"
    n_below_18 = int((clean[a_col].astype(str).str.strip() == "Below 18").sum())
    below_18_pct = float(n_below_18 / len(clean) * 100.0)

    # Spearman correlations across 17 behavioral/ordinal items (Q5..Q21 or Q5..Q25)
    # 17 items -> 17*16/2 = 136 pairs
    ord_df = _encode_cybersafe_ordinal(clean)
    beh_cols = [c for c in ord_df.columns if any(c.startswith(f"Q{i}.") for i in range(5, 22))]
    rhos = []
    for i in range(len(beh_cols)):
        for j in range(i + 1, len(beh_cols)):
            r, _ = stats.spearmanr(ord_df[beh_cols[i]], ord_df[beh_cols[j]])
            if not np.isnan(r):
                rhos.append(float(r))

    pct_positive = float(np.mean(np.array(rhos) > 0) * 100.0) if rhos else 0.0
    mean_rho = float(np.mean(rhos)) if rhos else 0.0

    # Opposite-keyed pair: Q8 (guessable) vs Q5 (different password)
    q5_col = [c for c in clean.columns if c.startswith("Q5.")][0]
    q8_col = [c for c in clean.columns if c.startswith("Q8.")][0]
    rho_q5_q8, _ = stats.spearmanr(ord_df[q5_col], ord_df[q8_col])

    # Password manager (Q7) vs 2FA (Q9) chi-square
    q7_col = [c for c in clean.columns if c.startswith("Q7.")][0]
    q9_col = [c for c in clean.columns if c.startswith("Q9.")][0]
    ct = pd.crosstab(clean[q7_col], clean[q9_col])
    _, p_pw_2fa, _, _ = stats.chi2_contingency(ct)

    # Self-rated awareness (Q23) vs 2FA (Q9)
    q23_col = [c for c in clean.columns if c.startswith("Q23.")][0]
    rho_q23_2fa, _ = stats.spearmanr(ord_df[q23_col], ord_df[q9_col])

    report = {
        "cybersafe_audit": {
            "quality_label": "suspect",
            "role": "sensitivity_only",
            "raw_vs_clean_diff_cells": diff_cells,
            "total_cells_compared": int(clean.size),
            "missing_cells": missing_cells,
            "duplicate_rows": dup_rows,
            "gender_other_or_prefer_not_to_say_pct": round(other_pns_pct, 2),
            "below_18_count": n_below_18,
            "below_18_pct": round(below_18_pct, 2),
            "behavioral_pairs_count": len(rhos),
            "behavioral_pairs_positive_pct": round(pct_positive, 2),
            "behavioral_pairs_mean_spearman_rho": round(mean_rho, 4),
            "guessable_vs_different_pwd_rho": round(float(rho_q5_q8), 4),
            "pwd_manager_vs_2fa_chi2_p": round(float(p_pw_2fa), 4),
            "awareness_q23_vs_2fa_rho": round(float(rho_q23_2fa), 4),
        }
    }

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report
