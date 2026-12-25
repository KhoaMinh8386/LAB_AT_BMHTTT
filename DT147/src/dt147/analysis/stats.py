"""Inferential statistics, bootstrap confidence intervals, and multiplicity corrections."""

import math
from typing import Callable, Dict, List, Tuple

import numpy as np
import scipy.stats as sp_stats

from dt147.utils.guards import assert_local_only
from dt147.utils.seed import set_global_seed


def bootstrap_ci(
    data: np.ndarray | List[float],
    stat_fn: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2000,
    ci: float = 0.95,
    seed: int = 2026,
) -> Tuple[float, float, float]:
    """Calculate point estimate and non-parametric percentile bootstrap confidence interval."""
    assert_local_only()
    set_global_seed(seed)
    rng = np.random.default_rng(seed)

    arr = np.asarray(data, dtype=float)
    if len(arr) == 0:
        return 0.0, 0.0, 0.0

    point_estimate = float(stat_fn(arr))
    boot_indices = rng.integers(0, len(arr), size=(n_boot, len(arr)))
    boot_stats = np.empty(n_boot)

    for i in range(n_boot):
        sample = arr[boot_indices[i]]
        boot_stats[i] = stat_fn(sample)

    alpha_half = (1.0 - ci) / 2.0
    lower_pct = alpha_half * 100.0
    upper_pct = (1.0 - alpha_half) * 100.0

    ci_lower = float(np.percentile(boot_stats, lower_pct))
    ci_upper = float(np.percentile(boot_stats, upper_pct))

    return round(point_estimate, 4), round(ci_lower, 4), round(ci_upper, 4)


def bootstrap_diff_ci(
    data_a: np.ndarray | List[float],
    data_b: np.ndarray | List[float],
    stat_fn: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2000,
    ci: float = 0.95,
    seed: int = 2026,
) -> Tuple[float, float, float]:
    """Calculate bootstrap CI for the paired difference: stat(B) - stat(A)."""
    assert_local_only()
    set_global_seed(seed)
    rng = np.random.default_rng(seed)

    arr_a = np.asarray(data_a, dtype=float)
    arr_b = np.asarray(data_b, dtype=float)
    n = min(len(arr_a), len(arr_b))

    point_diff = float(stat_fn(arr_b[:n]) - stat_fn(arr_a[:n]))
    boot_stats = np.empty(n_boot)

    for i in range(n_boot):
        idx = rng.integers(0, n, size=n)
        sample_a = arr_a[idx]
        sample_b = arr_b[idx]
        boot_stats[i] = stat_fn(sample_b) - stat_fn(sample_a)

    alpha_half = (1.0 - ci) / 2.0
    ci_lower = float(np.percentile(boot_stats, alpha_half * 100.0))
    ci_upper = float(np.percentile(boot_stats, (1.0 - alpha_half) * 100.0))

    return round(point_diff, 4), round(ci_lower, 4), round(ci_upper, 4)


def cohens_h(p1: float, p2: float) -> float:
    """Calculate Cohen's h effect size for comparing two proportions.

    h = 2 * arcsin(sqrt(p1)) - 2 * arcsin(sqrt(p2))
    Benchmarks: 0.20 = small, 0.50 = medium, 0.80 = large.
    """
    assert_local_only()
    p1 = max(1e-6, min(1.0 - 1e-6, p1))
    p2 = max(1e-6, min(1.0 - 1e-6, p2))
    phi1 = 2.0 * math.asin(math.sqrt(p1))
    phi2 = 2.0 * math.asin(math.sqrt(p2))
    return round(phi1 - phi2, 4)


def cliffs_delta(x: np.ndarray | List[float], y: np.ndarray | List[float]) -> float:
    """Calculate Cliff's delta non-parametric effect size for ordinal/continuous metrics.

    Benchmarks: 0.147 = small, 0.33 = medium, 0.474 = large.
    """
    assert_local_only()
    arr_x = np.asarray(x, dtype=float)
    arr_y = np.asarray(y, dtype=float)
    n_x, n_y = len(arr_x), len(arr_y)
    if n_x == 0 or n_y == 0:
        return 0.0

    # Vectorized comparison matrix
    diff_matrix = np.sign(arr_x[:, None] - arr_y[None, :])
    delta = float(np.sum(diff_matrix) / (n_x * n_y))
    return round(delta, 4)


def holm_bonferroni_correction(
    p_values: List[float],
    alpha: float = 0.05,
) -> Tuple[List[float], List[bool]]:
    """Apply Holm-Bonferroni step-down procedure to control Family-Wise Error Rate (FWER).

    Returns:
        Tuple[List[float], List[bool]]: (adjusted_p_values, reject_null_flags)
    """
    assert_local_only()
    m = len(p_values)
    if m == 0:
        return [], []

    # Sort p-values while preserving original indices
    sorted_pairs = sorted(enumerate(p_values), key=lambda x: x[1])
    orig_indices = [pair[0] for pair in sorted_pairs]
    sorted_p = [pair[1] for pair in sorted_pairs]

    adjusted_p = [0.0] * m
    reject_flags = [False] * m

    # Step-down adjustments
    curr_adj = 0.0
    for k in range(m):
        raw_p = sorted_p[k]
        multiplier = m - k
        step_adj = min(1.0, raw_p * multiplier)
        # Ensure monotonicity of adjusted p-values
        curr_adj = max(curr_adj, step_adj)
        adjusted_p[orig_indices[k]] = round(curr_adj, 6)
        reject_flags[orig_indices[k]] = bool(curr_adj < alpha)

    return adjusted_p, reject_flags


def mcnemar_test_paired(
    baseline_success: np.ndarray | List[bool],
    variant_success: np.ndarray | List[bool],
) -> Dict[str, float]:
    """Execute McNemar test for paired binary task success outcomes.

    Contingency table:
      b = Baseline Fail & Variant Pass
      c = Baseline Pass & Variant Fail
    """
    assert_local_only()
    b_arr = np.asarray(baseline_success, dtype=bool)
    v_arr = np.asarray(variant_success, dtype=bool)
    assert len(b_arr) == len(v_arr)

    b = int(np.sum(~b_arr & v_arr))  # Discordant pairs: Variant won
    c = int(np.sum(b_arr & ~v_arr))  # Discordant pairs: Baseline won

    total_discordant = b + c
    if total_discordant == 0:
        return {
            "statistic": 0.0,
            "p_value_two_sided": 1.0,
            "p_value_one_sided": 0.5,
            "discordant_variant_won": 0,
            "discordant_baseline_won": 0,
        }

    # Chi-square with Edwards continuity correction
    stat = ((abs(b - c) - 1.0) ** 2) / total_discordant
    p_two_sided = float(1.0 - sp_stats.chi2.cdf(stat, df=1))
    p_one_sided = p_two_sided / 2.0 if b > c else 1.0 - (p_two_sided / 2.0)

    return {
        "statistic": round(float(stat), 4),
        "p_value_two_sided": round(p_two_sided, 6),
        "p_value_one_sided": round(p_one_sided, 6),
        "discordant_variant_won": b,
        "discordant_baseline_won": c,
    }


def wilcoxon_signed_rank_paired(
    scores_baseline: np.ndarray | List[float],
    scores_variant: np.ndarray | List[float],
) -> Dict[str, float]:
    """Execute paired Wilcoxon signed-rank test for continuous usability metrics (e.g. SUS)."""
    assert_local_only()
    x = np.asarray(scores_baseline, dtype=float)
    y = np.asarray(scores_variant, dtype=float)
    assert len(x) == len(y)

    diff = y - x
    non_zero = diff[diff != 0]
    if len(non_zero) == 0:
        return {
            "statistic": 0.0,
            "p_value_two_sided": 1.0,
            "p_value_one_sided": 0.5,
        }

    stat, p_two = sp_stats.wilcoxon(diff, alternative="two-sided")
    # One-sided test (variant > baseline)
    _, p_one = sp_stats.wilcoxon(diff, alternative="greater")

    return {
        "statistic": round(float(stat), 4),
        "p_value_two_sided": round(float(p_two), 6),
        "p_value_one_sided": round(float(p_one), 6),
    }
