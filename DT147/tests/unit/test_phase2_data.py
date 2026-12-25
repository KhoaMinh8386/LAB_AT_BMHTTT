"""Unit tests for Phase 2: data validation, deduplication, group-splitting, and manifest tracking."""

from pathlib import Path

import pytest

from dt147.data.dedup import deduplicate_records
from dt147.data.manifest import build_manifest
from dt147.data.prepare import expand_question_ranges, normalize_text
from dt147.data.schema import ManifestFile
from dt147.data.split import DataLeakageError, group_split_by_id, verify_no_leakage
from dt147.data.validate_paper_tables import (
    generate_data_quality_report,
    validate_table5,
    validate_table6,
)


class TestQuestionRangeExpansion:
    """Test expanding question range notations from Table 4."""

    def test_expand_single_range(self):
        res = expand_question_ranges("Q15-Q20")
        assert res == ["Q15", "Q16", "Q17", "Q18", "Q19", "Q20"]

    def test_expand_mixed_ranges_and_singles(self):
        res = expand_question_ranges("Q1-Q6, Q13, Q17")
        assert res == ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q13", "Q17"]

    def test_expand_two_items(self):
        res = expand_question_ranges("Q7, Q10")
        assert res == ["Q7", "Q10"]

    def test_expand_empty_or_none(self):
        assert expand_question_ranges("") == []
        assert expand_question_ranges(None) == []  # type: ignore

    def test_normalize_text(self):
        raw = "  Multiple    spaces \n and \t tabs  "
        assert normalize_text(raw) == "Multiple spaces and tabs"


class TestPaperTableValidation:
    """Test sum constraints, percentage calculations, and discrepancy detection."""

    def test_table5_sum_constraints_and_discrepancies(self, tmp_path: Path):
        val_csv = tmp_path / "table5_val.csv"
        res = validate_table5(output_path=val_csv)

        assert res["status"] == "validated"
        assert res["total_rows"] == 37
        assert res["discrepancies_detected"] == 1
        assert res["inferred_fixes"] == 1

        # Check sums per variable
        sum_checks = res["sum_checks"]
        assert sum_checks["age"]["sum_n"] == 161
        assert sum_checks["gender"]["sum_n"] == 161
        assert sum_checks["education"]["sum_n"] == 161
        assert sum_checks["socioeconomic"]["sum_n"] == 161
        assert sum_checks["hours_work_school"]["sum_n"] == 161
        assert sum_checks["hours_other"]["sum_n"] == 161
        assert sum_checks["has_caregiver"]["sum_n"] == 161
        assert sum_checks["support_sufficient"]["sum_n"] == 129
        assert sum_checks["need_caregiver"]["sum_n"] == 32

        # Check generated validation CSV
        assert val_csv.exists()
        import pandas as pd

        df = pd.read_csv(val_csv)
        assert len(df) == 37

        # Check the 3.01% vs 3.10% discrepancy row
        row_disc = df[
            (df["variable"] == "support_sufficient") & (df["category_as_printed"] == "no")
        ].iloc[0]
        assert row_disc["flag"] == "DISCREPANCY"
        assert row_disc["percent_as_printed"] == 3.01
        assert row_disc["computed_percent"] == 3.10
        assert row_disc["abs_diff"] == 0.09

        # Check the age 18-34 -> 18-24 inferred row
        row_age = df[(df["variable"] == "age") & (df["category_as_printed"] == "18-34")].iloc[0]
        assert row_age["flag"] == "inferred"
        assert row_age["category_normalized"] == "18-24"

    def test_table6_rankings_and_percentages(self):
        res = validate_table6()
        assert res["status"] == "validated"
        assert res["total_items"] == 22
        assert res["top_rank_1"] == "Q8j"
        assert res["bottom_rank_22"] == "Q8b"

    def test_data_quality_report(self, tmp_path: Path):
        rep_csv = tmp_path / "data_quality.csv"
        df = generate_data_quality_report(output_path=rep_csv)
        assert len(df) >= 3
        assert rep_csv.exists()
        assert set(df["data_integrity_status"]) == {"VALID"}


class TestDeduplication:
    """Test exact and near-duplicate deduplication with statistics."""

    def test_dedup_exact_and_near(self):
        records = [
            {"id": 1, "text": "Change router admin password immediately"},
            {"id": 2, "text": "Change router admin password immediately"},  # Exact duplicate
            {"id": 3, "text": "Change router admin password right now"},  # Near duplicate
            {"id": 4, "text": "Set up multi-factor authentication for email"},  # Distinct
        ]

        cleaned, stats = deduplicate_records(records, text_key="text", similarity_threshold=0.5)

        assert stats["total_before"] == 4
        assert stats["exact_duplicates_removed"] == 1
        assert stats["near_duplicates_removed"] == 1
        assert stats["total_after"] == 2
        assert len(cleaned) == 2
        assert stats["retention_rate"] == 0.5


class TestGroupSplitAndLeakage:
    """Test group-based train/test splitting and leakage prevention."""

    def test_split_by_persona_id(self):
        data = [
            {"persona_id": "P01", "task": "T1", "val": 10},
            {"persona_id": "P01", "task": "T2", "val": 20},
            {"persona_id": "P02", "task": "T1", "val": 30},
            {"persona_id": "P03", "task": "T1", "val": 40},
            {"persona_id": "P04", "task": "T2", "val": 50},
            {"persona_id": "P05", "task": "T1", "val": 60},
        ]

        train, test = group_split_by_id(data, group_key="persona_id", test_ratio=0.4, seed=42)

        train_ids = {r["persona_id"] for r in train}
        test_ids = {r["persona_id"] for r in test}

        # Must not overlap
        assert len(train_ids.intersection(test_ids)) == 0
        assert len(train) + len(test) == len(data)

    def test_leakage_detector_raises_error(self):
        train = [{"persona_id": "P01"}, {"persona_id": "P02"}]
        test = [{"persona_id": "P02"}, {"persona_id": "P03"}]  # P02 overlaps!

        with pytest.raises(DataLeakageError) as exc_info:
            verify_no_leakage(train, test, group_key="persona_id")
        assert "P02" in str(exc_info.value)


class TestManifestIntegrity:
    """Test manifest generation and schema conformance."""

    def test_manifest_schema_and_checksums(self, tmp_path: Path):
        m_path = tmp_path / "MANIFEST.json"
        manifest_dict = build_manifest(manifest_path=m_path)

        manifest = ManifestFile(**manifest_dict)
        assert len(manifest.files) >= 3

        for f_item in manifest.files:
            assert len(f_item.sha256) == 64
            assert f_item.row_count > 0
            assert f_item.data_origin in ["paper_aggregate", "public_doc", "synthetic"]
