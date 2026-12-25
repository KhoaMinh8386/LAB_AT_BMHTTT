"""Unit tests for WP1: CyberSafe external data quality audit."""

from dt147.external.quality import run_external_quality_audit


class TestWP1ExternalQuality:
    """Verify regression findings on CyberSafe dataset quality."""

    def test_cybersafe_quality_audit_findings(self, tmp_path):
        out_json = tmp_path / "data_quality.json"
        report = run_external_quality_audit(output_path=out_json)
        assert out_json.exists()

        audit = report["cybersafe_audit"]
        assert audit["quality_label"] == "suspect"
        assert audit["role"] == "sensitivity_only"
        assert audit["raw_vs_clean_diff_cells"] == 0
        assert audit["total_cells_compared"] == 9550
        assert audit["missing_cells"] == 0
        assert audit["duplicate_rows"] == 0
        assert abs(audit["gender_other_or_prefer_not_to_say_pct"] - 60.21) <= 0.1
        assert audit["below_18_count"] == 51
        assert abs(audit["below_18_pct"] - 13.35) <= 0.1
        assert audit["behavioral_pairs_count"] == 136
        assert abs(audit["guessable_vs_different_pwd_rho"] - 0.27) <= 0.02
        assert abs(audit["pwd_manager_vs_2fa_chi2_p"] - 0.98) <= 0.02
        assert audit["awareness_q23_vs_2fa_rho"] < 0
