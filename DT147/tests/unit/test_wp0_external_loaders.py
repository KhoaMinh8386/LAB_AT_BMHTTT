"""Unit tests for WP0: external dataset loaders, checksum verification, and Cronbach's alpha."""

import pytest
from dt147.external import compute_cronbach_alpha, load_cybersafe, load_southampton, verify_external_checksum
from dt147.external.southampton import SUBSCALES


class TestWP0ExternalLoaders:
    """Verify external dataset ingestion, schema, checksums, and psychometric properties."""

    def test_southampton_loader_and_cronbach_alpha(self):
        df = load_southampton()
        assert len(df) == 800
        expected_alphas = {"SUS": 0.72, "SEV": 0.62, "SE": 0.68, "INT": 0.89}
        for name, target in expected_alphas.items():
            alpha = compute_cronbach_alpha(df[SUBSCALES[name]])
            assert abs(alpha - target) <= 0.01, f"{name} alpha={alpha:.4f} != {target}"

    def test_cybersafe_loader_excludes_minors(self):
        df, meta = load_cybersafe(exclude_minors=True)
        assert meta["total_n"] == 382
        assert meta["excluded_below_18"] == 51
        assert meta["retained_n"] == 331
        assert len(df) == 331
        assert "Below 18" not in df["Q1. What is your age group?"].values

    def test_checksum_mismatch_raises(self, tmp_path):
        bad_file = tmp_path / "fake.csv"
        bad_file.write_text("a,b\n1,2\n", encoding="utf-8")
        with pytest.raises(ValueError, match="not registered|Checksum mismatch"):
            verify_external_checksum(bad_file)

    def test_checksum_tampered_file_raises(self, tmp_path):
        import json
        from pathlib import Path

        fake = tmp_path / "tampered.csv"
        fake.write_text("tampered", encoding="utf-8")
        manifest = tmp_path / "MANIFEST.json"
        manifest.write_text(
            json.dumps({"files": [{"path": fake.as_posix(), "sha256": "0" * 64}]}),
            encoding="utf-8",
        )
        with pytest.raises(ValueError, match="Checksum mismatch"):
            verify_external_checksum(fake, manifest_path=manifest)
