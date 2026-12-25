"""Iterative Proportional Fitting (IPF / raking) against Sein et al. (2026) Table 5 marginals."""

from pathlib import Path
from typing import Callable
import numpy as np
import pandas as pd

from dt147.utils.guards import assert_local_only


def compute_kish_ess(weights: np.ndarray) -> float:
    """Compute Kish effective sample size: (sum w)^2 / sum(w^2)."""
    w = np.asarray(weights, dtype=float)
    denom = float(np.sum(w ** 2))
    if denom <= 0:
        return 0.0
    return float((np.sum(w) ** 2) / denom)


def ipf_rake(
    df: pd.DataFrame,
    targets: dict[str, dict[str, float]],
    weight_cap: float | None = 5.0,
    max_iter: int = 200,
    tol: float = 1e-8,
) -> tuple[np.ndarray, dict]:
    """Perform IPF raking on df to match 1D marginal target proportions.

    Args:
        df: Input DataFrame.
        targets: Mapping {col_name: {category: target_proportion}}.
        weight_cap: Optional cap as multiple of mean weight (e.g. 5.0).
        max_iter: Maximum IPF iterations.
        tol: Convergence tolerance on max marginal error.

    Returns:
        Tuple of (weights array normalized to mean 1.0, diagnostics dict).
    """
    n = len(df)
    w = np.ones(n, dtype=float)

    # Normalize target proportions to sum to 1.0
    norm_targets: dict[str, dict[str, float]] = {}
    for col, tdict in targets.items():
        s = sum(tdict.values())
        norm_targets[col] = {k: v / s for k, v in tdict.items()}

    converged = False
    max_err = float("inf")
    for it in range(max_iter):
        for col, tdict in norm_targets.items():
            col_vals = df[col].astype(str)
            total_w = np.sum(w)
            for cat, target_p in tdict.items():
                mask = (col_vals == cat).values
                cur_w = float(np.sum(w[mask]))
                if cur_w > 0 and target_p > 0:
                    w[mask] *= (target_p * total_w) / cur_w

        if weight_cap is not None:
            mean_w = float(np.mean(w))
            cap_val = weight_cap * mean_w
            w = np.minimum(w, cap_val)

        # Normalize to mean 1.0
        w = w / float(np.mean(w))

        # Check max marginal error
        max_err = 0.0
        for col, tdict in norm_targets.items():
            col_vals = df[col].astype(str)
            total_w = float(np.sum(w))
            for cat, target_p in tdict.items():
                mask = (col_vals == cat).values
                actual_p = float(np.sum(w[mask])) / total_w
                max_err = max(max_err, abs(actual_p - target_p))
        if max_err < tol:
            converged = True
            break

    ess = compute_kish_ess(w)
    diag = {
        "n": n,
        "ess": ess,
        "ess_pct": ess / n * 100.0,
        "w_min": float(np.min(w)),
        "w_max": float(np.max(w)),
        "max_marginal_error": float(max_err),
        "converged": converged,
        "limitation": "L4: raking matches 1D marginals only, not joint distribution",
    }
    return w, diag


def load_table5_targets(
    table5_path: str | Path = "data/raw/paper_tables/table5_demographics.csv",
) -> dict[str, dict[str, float]]:
    """Read Table 5 counts from CSV and compute interpolated targets for external datasets."""
    assert_local_only()
    t5 = pd.read_csv(table5_path)

    def _get_counts(var: str) -> dict[str, float]:
        sub = t5[t5["variable"] == var]
        col_cat = "category_normalized" if "category_normalized" in sub.columns else "category_as_printed"
        counts = {}
        for _, r in sub.iterrows():
            k = str(r[col_cat]).strip().lower()
            if var == "age" and k == "18-34":
                k = "18-24"
            counts[k] = float(r["n"])
        return counts

    age = _get_counts("age")
    gender = _get_counts("gender")
    socio = _get_counts("socioeconomic")

    # Uniform interpolation of Table 5 age bins:
    # 18-24 (42), 25-34 (26), 35-44 (29), 45-54 (36), 55-64 (16), 65-74 (8), 75+ (4)
    # Southampton bins: 18-29, 30-49, 50-69, 70+
    soton_age = {
        "18 to 29": age["18-24"] + age["25-34"] * 0.5,       # 42 + 13 = 55
        "30 to 49": age["25-34"] * 0.5 + age["35-44"] + age["45-54"] * 0.5,  # 13 + 29 + 18 = 60
        "50 to 69": age["45-54"] * 0.5 + age["55-64"] + age["65-74"] * 0.5,  # 18 + 16 + 4 = 38
        "70 or over": age["65-74"] * 0.5 + age["75+"],       # 4 + 4 = 8
    }

    soton_gender = {
        "Male": gender["male"],
        "Female": gender["female"],
    }

    # CyberSafe bins: 18-25, 26-30, 31-40, 41+
    cs_age = {
        "18-25": age["18-24"] + age["25-34"] * 0.1,          # 42 + 2.6 = 44.6
        "26-30": age["25-34"] * 0.5,                         # 13.0
        "31-40": age["25-34"] * 0.4 + age["35-44"] * 0.6,    # 10.4 + 17.4 = 27.8
        "41+": age["35-44"] * 0.4 + age["45-54"] + age["55-64"] + age["65-74"] + age["75+"],  # 75.6
    }

    cs_occ = {
        "Student": socio.get("student", 0.0),
        "Employed": socio.get("employed", 0.0),
        "Other": sum(v for k, v in socio.items() if k not in ("student", "employed")),
    }

    return {
        "southampton": {"age": soton_age, "gender": soton_gender},
        "cybersafe": {"age": cs_age, "occupation": cs_occ},
    }


def calibrate_southampton(
    df_soton: pd.DataFrame,
    table5_path: str | Path = "data/raw/paper_tables/table5_demographics.csv",
    weight_cap: float | None = 5.0,
) -> tuple[pd.DataFrame, dict]:
    """Rake Southampton dataset on Q12 (gender) x Q13 (age) to Table 5 marginals."""
    targets_all = load_table5_targets(table5_path)["southampton"]
    df = df_soton.copy()
    df["_rake_gender"] = df["Q12"].astype(str).str.strip()
    df["_rake_age"] = df["Q13"].astype(str).str.strip()
    # Restrict to Male/Female for raking (others keep weight 1.0 if any)
    targets = {"_rake_gender": targets_all["gender"], "_rake_age": targets_all["age"]}
    w, diag = ipf_rake(df, targets, weight_cap=weight_cap)
    df["rake_weight"] = w
    return df, diag


def calibrate_cybersafe(
    df_cs: pd.DataFrame,
    table5_path: str | Path = "data/raw/paper_tables/table5_demographics.csv",
    weight_cap: float | None = 5.0,
) -> tuple[pd.DataFrame, dict]:
    """Rake CyberSafe (adult) dataset on age x occupation (NOT gender) to Table 5 marginals."""
    targets_all = load_table5_targets(table5_path)["cybersafe"]
    df = df_cs.copy()

    def _map_age(val: str) -> str:
        v = str(val).strip().replace("–", "-")
        if v in ("18-20", "21-25"):
            return "18-25"
        if v == "26-30":
            return "26-30"
        if v == "31-40":
            return "31-40"
        return "41+"

    def _map_occ(val: str) -> str:
        v = str(val).strip().lower()
        if "student" in v:
            return "Student"
        if "employed" in v or "self-employed" in v:
            return "Employed"
        return "Other"

    df["_rake_age"] = df["Q1. What is your age group?"].map(_map_age)
    df["_rake_occ"] = df["Q3. What is your current occupation?"].map(_map_occ)
    targets = {"_rake_age": targets_all["age"], "_rake_occ": targets_all["occupation"]}
    w, diag = ipf_rake(df, targets, weight_cap=weight_cap)
    df["rake_weight"] = w
    return df, diag


def bootstrap_raked_estimate(
    df: pd.DataFrame,
    targets: dict[str, dict[str, float]],
    stat_fn: Callable[[pd.DataFrame, np.ndarray], float],
    n_boot: int = 1000,
    seed: int = 42,
    weight_cap: float | None = 5.0,
) -> tuple[float, float, float]:
    """Compute point estimate and 95% CI by re-raking in each bootstrap resample."""
    rng = np.random.default_rng(seed)
    w0, _ = ipf_rake(df, targets, weight_cap=weight_cap)
    point = float(stat_fn(df, w0))

    boots = np.empty(n_boot, dtype=float)
    n = len(df)
    for b in range(n_boot):
        idx = rng.integers(0, n, size=n)
        dfb = df.iloc[idx].reset_index(drop=True)
        wb, _ = ipf_rake(dfb, targets, weight_cap=weight_cap)
        boots[b] = float(stat_fn(dfb, wb))

    ci_low, ci_high = np.percentile(boots, [2.5, 97.5])
    return point, float(ci_low), float(ci_high)
