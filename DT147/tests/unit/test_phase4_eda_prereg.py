"""Unit tests for Phase 4: EDA pipeline, threat model, and preregistration."""

from pathlib import Path

from dt147.analysis.eda import (
    compute_persona_eda,
    compute_scenario_eda,
    generate_eda_figures,
    run_eda,
)


class TestEDAPipeline:
    """Verify statistical correctness and integrity of EDA outputs."""

    def test_compute_persona_eda(self):
        demo_df, imbalance_df = compute_persona_eda(sample_size=60, seed=2026)
        assert not demo_df.empty
        assert not imbalance_df.empty

        # Check required variables are present
        expected_vars = {
            "age",
            "gender",
            "education",
            "socioeconomic",
            "hours_work_school",
            "hours_other",
            "has_caregiver",
            "support_sufficient",
            "need_caregiver",
        }
        actual_vars = set(demo_df["variable"].unique())
        assert expected_vars.issubset(actual_vars)

        # Check column schema
        required_cols = {
            "variable",
            "category",
            "category_as_printed",
            "paper_n",
            "paper_pct",
            "synth_n",
            "synth_pct",
            "diff_pct",
            "sample_size",
        }
        assert required_cols.issubset(set(demo_df.columns))

    def test_imbalance_report_oversampling(self):
        _, imbalance_df = compute_persona_eda(sample_size=60, seed=2026)
        assert len(imbalance_df) >= 6

        # All rare categories must have at least 1 persona in stratified N=60
        for _, row in imbalance_df.iterrows():
            assert row["is_rare_category"] is True
            assert row["synthetic_count_n60"] >= 1
            assert row["stratified_oversampling_status"] == "guaranteed_min_1"

    def test_compute_scenario_eda(self):
        scenario_df = compute_scenario_eda()
        assert len(scenario_df) == 10

        # Verify scenario metrics
        required_cols = {
            "scenario_id",
            "name",
            "question_code",
            "rank_in_paper",
            "category",
            "risk_level",
            "assistance_needed_pct",
            "ask_immediately_pct",
            "ask_after_search_pct",
            "num_correct_steps",
            "num_failure_points",
            "difficulty_score",
        }
        assert required_cols.issubset(set(scenario_df.columns))

        # Check difficulty scores are positive
        assert (scenario_df["difficulty_score"] > 0).all()
        # Rank 1 (device compromised) should have assistance needed 88.44%
        r1 = scenario_df[scenario_df["rank_in_paper"] == 1].iloc[0]
        assert r1["assistance_needed_pct"] == 88.44
        assert r1["question_code"] == "Q8j"

    def test_generate_eda_figures(self, tmp_path):
        demo_df, _ = compute_persona_eda(sample_size=60, seed=2026)
        scenario_df = compute_scenario_eda()

        figures = generate_eda_figures(
            demo_df=demo_df,
            scenario_df=scenario_df,
            output_dir=tmp_path,
        )

        assert len(figures) == 3
        for fig_path in figures:
            p = Path(fig_path)
            assert p.exists()
            assert p.stat().st_size > 10000  # Non-trivial image file

    def test_run_eda_end_to_end(self, tmp_path):
        tables_dir = tmp_path / "tables"
        figures_dir = tmp_path / "figures"

        summary = run_eda(
            tables_dir=tables_dir,
            figures_dir=figures_dir,
            seed=2026,
        )

        assert summary["status"] == "success"
        assert summary["persona_variables_analyzed"] == 9
        assert summary["scenarios_analyzed"] == 10
        assert len(summary["tables_generated"]) == 3
        assert len(summary["figures_generated"]) == 3

        # Verify files on disk
        assert (tables_dir / "eda_persona_demographics.csv").exists()
        assert (tables_dir / "eda_imbalance_report.csv").exists()
        assert (tables_dir / "eda_scenario_distribution.csv").exists()
        assert (figures_dir / "figure_persona_demographics.png").exists()
        assert (figures_dir / "figure_scenario_difficulty_risk.png").exists()
        assert (figures_dir / "figure_needs_ranking_paper.png").exists()


class TestThreatModelAndPrereg:
    """Verify presence and structural integrity of threat model and preregistration."""

    def test_threat_model_content_and_stride(self):
        tm_path = Path("docs/threat_model.md")
        assert tm_path.exists()

        content = tm_path.read_text(encoding="utf-8")
        # Check STRIDE categories
        for s_cat in [
            "Spoofing",
            "Tampering",
            "Repudiation",
            "Information Disclosure",
            "Denial of Service",
            "Elevation of Privilege",
        ]:
            assert s_cat in content

        # Check empirical paper findings cited
        for empirical_token in ["18.61%", "14.73%", "49.62%", "37.98%", "Q22d", "Q23c", "Q23a"]:
            assert empirical_token in content

        # Check mitigations
        for mit in [
            "Zero-Credential Sharing",
            "Hands-Off",
            "Non-Judgmental",
            "Escalation Tree",
        ]:
            assert mit in content

    def test_preregistration_commitments(self):
        prereg_path = Path("docs/prereg.md")
        assert prereg_path.exists()

        content = prereg_path.read_text(encoding="utf-8")
        # Check hypotheses H1, H2, H3, H4
        for h in ["H1", "H2", "H3", "H4"]:
            assert h in content

        # Check statistical and anti-circularity controls
        for term in [
            "Holm-Bonferroni",
            "Wilcoxon",
            "McNemar",
            "Bootstrap",
            "Null Variant",
            "data_origin",
            "synthetic",
            "2026",
        ]:
            assert term in content
