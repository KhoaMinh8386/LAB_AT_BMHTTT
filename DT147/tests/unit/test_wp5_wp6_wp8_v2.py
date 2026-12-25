"""Unit and integration tests for WP5, WP6, WP8, and v1/prereg_v2 integrity."""

import hashlib
import subprocess
from pathlib import Path
import pandas as pd
import pytest

from dt147.calibration.v2_engine import run_external_validation, run_psa_1000
from dt147.utils.guards import SecurityViolationError, assert_local_only


class TestWP5WP6WP8V2:
    """Verify v2 PSA, falsification, prereg_v2 ordering, v1 immutability, and Word snippets."""

    def test_v1_results_parquet_unchanged_hash(self):
        v1_path = Path("experiments/runs/matrix_run_20261026_170227/results.parquet")
        sha = hashlib.sha256(v1_path.read_bytes()).hexdigest()
        assert sha == "196101c4a8ac2db5b53e3aeb6c901fcead7aed5c4f111fa50708742e0c7654a6"

    def test_v2_run_git_sha_after_prereg_v2(self):
        prereg_sha = Path("docs/prereg_v2_commit.txt").read_text(encoding="utf-8").strip()
        v2_sha = Path("experiments/runs/v2_run/git_sha.txt").read_text(encoding="utf-8").strip()
        # prereg_sha must be an ancestor of v2_sha (or equal)
        res = subprocess.run(
            ["git", "merge-base", "--is-ancestor", prereg_sha, v2_sha],
            capture_output=True,
        )
        assert res.returncode == 0, f"v2_sha {v2_sha} is not after prereg_v2 {prereg_sha}"

    def test_psa_1000_draws_bounds(self):
        df_psa, summary = run_psa_1000(n_draws=1000, seed=42)
        assert len(df_psa) == 1000
        assert summary["h1_gain_ci95_pp"][0] < summary["h1_gain_median_pp"] < summary["h1_gain_ci95_pp"][1]
        assert summary["vanish_threshold_delta"] == 1.0

    def test_null_variant_falsification_near_zero(self):
        df_v2 = pd.read_parquet("experiments/runs/v2_run/results_v2.parquet")
        base = df_v2[df_v2["guide_name"] == "baseline"]
        null_v = df_v2[df_v2["guide_name"] == "null_variant"]
        diff_sus = abs(null_v["sus_score"].mean() - base["sus_score"].mean())
        diff_strict = abs(null_v["strict_task_success"].mean() - base["strict_task_success"].mean()) * 100.0
        assert diff_sus < 1.0
        assert diff_strict < 3.0

    def test_external_validation_outputs_exist(self):
        val = run_external_validation()
        assert "spearman_rho" in val
        assert Path("reports/external/validation.md").exists()
        assert Path("reports/external/tables/s9_sensitivity_sweep.csv").exists()
        assert Path("reports/external/figures/fig_s9_tornado.png").exists()

    def test_word_snippets_and_docs_exist(self):
        ws = Path("reports/external/word_snippets.md").read_text(encoding="utf-8")
        assert "4.11" in ws
        assert "Prolific" in ws
        assert "L10" in Path("docs/limitations.md").read_text(encoding="utf-8")
        assert "Below 18" in Path("docs/ethics.md").read_text(encoding="utf-8")

    def test_assert_local_only_blocks_external_url(self):
        with pytest.raises(SecurityViolationError):
            assert_local_only("https://example.com/api")
