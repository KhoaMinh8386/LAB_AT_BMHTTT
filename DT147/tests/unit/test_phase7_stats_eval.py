"""Unit tests for Phase 7: Statistics, evaluation metrics, ablation, and sensitivity sweeps."""

import pandas as pd

from dt147.analysis.ablation import compute_ablation_contributions
from dt147.analysis.eval import run_full_evaluation
from dt147.analysis.metrics import evaluate_primary_hypotheses
from dt147.analysis.sensitivity import run_parameter_sensitivity_sweep
from dt147.analysis.stats import (
    bootstrap_ci,
    bootstrap_diff_ci,
    cliffs_delta,
    cohens_h,
    holm_bonferroni_correction,
    mcnemar_test_paired,
    wilcoxon_signed_rank_paired,
)


class TestStatsModule:
    """Verify mathematical and algorithmic correctness of statistical functions."""

    def test_bootstrap_ci(self):
        data = [10.0, 11.0, 12.0, 10.5, 11.5, 12.5]
        mean_val, ci_low, ci_high = bootstrap_ci(data, n_boot=500, ci=0.95, seed=42)
        assert ci_low <= mean_val <= ci_high
        assert 10.0 <= mean_val <= 12.5

    def test_bootstrap_diff_ci(self):
        data_a = [10.0, 11.0, 12.0]
        data_b = [15.0, 16.0, 17.0]
        diff_val, ci_low, ci_high = bootstrap_diff_ci(data_a, data_b, n_boot=500, ci=0.95, seed=42)
        assert diff_val == 5.0
        assert ci_low <= 5.0 <= ci_high
        assert ci_low > 0.0

    def test_cohens_h(self):
        # Identical proportions -> h = 0
        assert cohens_h(0.5, 0.5) == 0.0
        # p1 > p2 -> h > 0
        h_val = cohens_h(0.70, 0.30)
        assert h_val > 0.80  # Large effect size

    def test_cliffs_delta(self):
        x = [10, 20, 30]
        y = [1, 2, 3]
        # x is strictly greater than y -> delta = 1.0
        assert cliffs_delta(x, y) == 1.0
        assert cliffs_delta(y, x) == -1.0
        assert cliffs_delta(x, x) == 0.0

    def test_holm_bonferroni_correction(self):
        raw_p = [0.001, 0.010, 0.040, 0.060]
        adj_p, rejects = holm_bonferroni_correction(raw_p, alpha=0.05)
        assert len(adj_p) == 4
        assert len(rejects) == 4
        # Smallest p-value (0.001 * 4 = 0.004 < 0.05) must reject
        assert rejects[0] is True
        # Largest p-value (0.060 * 1 = 0.060 >= 0.05) must not reject
        assert rejects[3] is False

    def test_mcnemar_test_paired(self):
        baseline = [False, False, True, False, False]
        variant = [True, True, True, False, True]
        res = mcnemar_test_paired(baseline, variant)
        assert res["discordant_variant_won"] == 3
        assert res["discordant_baseline_won"] == 0
        assert res["p_value_one_sided"] < 0.20

    def test_wilcoxon_signed_rank_paired(self):
        b_scores = [50.0, 60.0, 55.0, 45.0, 70.0]
        v_scores = [75.0, 80.0, 75.0, 65.0, 85.0]
        res = wilcoxon_signed_rank_paired(b_scores, v_scores)
        assert res["p_value_one_sided"] < 0.05


class TestEvaluationPipeline:
    """Verify complete Phase 7 evaluation integration on parquet results."""

    def test_run_full_evaluation_end_to_end(self, tmp_path):
        tables_dir = tmp_path / "tables"
        figures_dir = tmp_path / "figures"

        summary = run_full_evaluation(
            results_parquet="experiments/runs/results.parquet",
            tables_dir=tables_dir,
            figures_dir=figures_dir,
        )

        assert summary["status"] == "success"
        assert summary["total_trials_evaluated"] == 14400
        assert summary["hypotheses_tested"] == 3
        assert summary["ablation_modules"] == 5
        assert summary["sensitivity_sweeps"] == 10
        assert len(summary["tables_generated"]) == 7
        assert len(summary["figures_generated"]) == 5

        # Check tables generated
        assert (tables_dir / "eval_primary_hypotheses.csv").exists()
        assert (tables_dir / "eval_scenario_metrics.csv").exists()
        assert (tables_dir / "eval_persona_subgroups.csv").exists()
        assert (tables_dir / "eval_ablation_study.csv").exists()
        assert (tables_dir / "eval_error_breakdown.csv").exists()
        assert (tables_dir / "eval_escalation_matrix.csv").exists()
        assert (tables_dir / "eval_sensitivity_analysis.csv").exists()

        # Check figures generated
        assert (figures_dir / "figure_hypotheses_h1_h2.png").exists()
        assert (figures_dir / "figure_ablation_contributions.png").exists()
        assert (figures_dir / "figure_persona_interaction_h3.png").exists()
        assert (figures_dir / "figure_thematic_saturation_curve.png").exists()
        assert (figures_dir / "figure_sensitivity_tornado.png").exists()

    def test_primary_hypotheses_evaluation(self):
        df = pd.read_parquet("experiments/runs/results.parquet")
        hypo_df = evaluate_primary_hypotheses(df)
        assert len(hypo_df) == 3

        h1 = hypo_df[hypo_df["hypothesis"].str.startswith("H1")].iloc[0]
        assert h1["decision"] == "REJECT H0 (Supported)"
        assert h1["difference"] > 0.0

        h2 = hypo_df[hypo_df["hypothesis"].str.startswith("H2")].iloc[0]
        assert h2["decision"] == "REJECT H0 (Supported)"
        assert h2["difference"] >= 5.0

    def test_ablation_and_sensitivity_outputs(self):
        df = pd.read_parquet("experiments/runs/results.parquet")
        abl_df = compute_ablation_contributions(df)
        assert len(abl_df) == 5
        # Top ranked module must have highest marginal SUS drop
        assert abl_df.iloc[0]["relative_importance_rank"] == 1

        sens_df = run_parameter_sensitivity_sweep(n_personas=6, n_scenarios=2)
        assert len(sens_df) >= 8
        assert "sus_advantage" in sens_df.columns
        assert "overall_conclusion_robust" in sens_df.columns
        # Mean SUS advantage across all swept variations must be positive and substantial
        assert sens_df["sus_advantage"].mean() >= 5.0
