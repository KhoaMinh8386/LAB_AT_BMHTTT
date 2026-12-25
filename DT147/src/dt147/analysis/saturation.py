"""Quantitative thematic saturation analysis using Monte Carlo permutation curves."""

import random
from typing import Any, Dict, List

import numpy as np
import pandas as pd

from dt147.utils.guards import assert_local_only
from dt147.utils.seed import set_global_seed


class SaturationAnalyzer:
    """Computes quantitative discovery curves and determines empirical saturation points."""

    def __init__(self, target_coverage: float = 0.95):
        assert_local_only()
        self.target_coverage = target_coverage

    def compute_discovery_curve(
        self,
        incidence_matrix: pd.DataFrame | np.ndarray,
        n_permutations: int = 500,
        seed: int = 2026,
    ) -> pd.DataFrame:
        """Calculate mean cumulative code discovery curve across random permutations of interview order."""
        assert_local_only()
        set_global_seed(seed)
        rng = random.Random(seed)

        mat = (
            incidence_matrix.values
            if isinstance(incidence_matrix, pd.DataFrame)
            else np.asarray(incidence_matrix)
        )
        n_transcripts, n_codes = mat.shape
        total_observed_codes = int(np.sum(np.sum(mat, axis=0) > 0))

        # Array to accumulate cumulative code counts: shape (n_permutations, n_transcripts)
        perm_curves = np.zeros((n_permutations, n_transcripts), dtype=int)

        for p in range(n_permutations):
            indices = list(range(n_transcripts))
            rng.shuffle(indices)

            seen_codes: set[int] = set()
            for step_idx, t_idx in enumerate(indices):
                # Codes active in transcript t_idx
                active_codes = np.where(mat[t_idx] > 0)[0]
                seen_codes.update(active_codes)
                perm_curves[p, step_idx] = len(seen_codes)

        mean_counts = np.mean(perm_curves, axis=0)
        std_counts = np.std(perm_curves, axis=0)

        curve_df = pd.DataFrame(
            {
                "interview_number": np.arange(1, n_transcripts + 1),
                "mean_cumulative_codes": np.round(mean_counts, 2),
                "std_cumulative_codes": np.round(std_counts, 2),
                "pct_of_total": np.round((mean_counts / total_observed_codes) * 100.0, 2),
            }
        )

        return curve_df

    def find_saturation_point(
        self,
        discovery_curve: pd.DataFrame,
        total_codes: int,
    ) -> Dict[str, Any]:
        """Determine saturation point according to 95% threshold and windowed slope criteria."""
        target_count = self.target_coverage * total_codes

        # Criterion A: First interview index reaching >= 95% of total codes
        sat_idx_95 = None
        for _, row in discovery_curve.iterrows():
            if row["mean_cumulative_codes"] >= target_count:
                sat_idx_95 = int(row["interview_number"])
                break

        if sat_idx_95 is None:
            sat_idx_95 = int(discovery_curve["interview_number"].max())

        # Criterion B: <= 1 new code discovered over a rolling window of 3 interviews
        window_size = 3
        sat_idx_slope = None
        counts = discovery_curve["mean_cumulative_codes"].values
        for k in range(len(counts) - window_size):
            diff = counts[k + window_size] - counts[k]
            if diff <= 1.0:
                sat_idx_slope = k + 1
                break

        if sat_idx_slope is None:
            sat_idx_slope = sat_idx_95

        return {
            "saturation_point_95pct": sat_idx_95,
            "saturation_point_slope": sat_idx_slope,
            "target_code_count": round(target_count, 1),
            "total_codes_observed": total_codes,
            "saturation_reached": sat_idx_95 <= len(discovery_curve),
        }

    def evaluate_seed_stability(
        self,
        incidence_matrix: pd.DataFrame | np.ndarray,
        seeds: List[int] | None = None,
        n_permutations: int = 300,
    ) -> Dict[str, Any]:
        """Test stability of saturation points across random seeds to verify H4."""
        assert_local_only()
        if seeds is None:
            seeds = [13, 42, 2026]
        sat_points: List[int] = []

        mat = (
            incidence_matrix.values
            if isinstance(incidence_matrix, pd.DataFrame)
            else np.asarray(incidence_matrix)
        )
        total_codes = int(np.sum(np.sum(mat, axis=0) > 0))

        for s in seeds:
            curve = self.compute_discovery_curve(mat, n_permutations=n_permutations, seed=s)
            sat = self.find_saturation_point(curve, total_codes=total_codes)
            sat_points.append(sat["saturation_point_95pct"])

        mean_pt = float(np.mean(sat_points))
        sd_pt = float(np.std(sat_points))
        cv = float(sd_pt / mean_pt) if mean_pt > 0 else 0.0

        return {
            "seeds_tested": seeds,
            "saturation_points": sat_points,
            "mean_saturation_point": round(mean_pt, 2),
            "sd_saturation_point": round(sd_pt, 2),
            "coefficient_of_variation": round(cv, 4),
            "stable_across_seeds": cv < 0.20,
        }
