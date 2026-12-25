"""Unit tests for Phase 3: persona calibration, validation, scenarios catalog, and coverage."""

from pathlib import Path

import pytest
from pydantic import ValidationError

from dt147.personas.generator import PersonaGenerator
from dt147.personas.schema import Persona
from dt147.personas.validators import (
    PIIFoundError,
    assert_no_pii,
    compute_marginal_deviations,
    validate_persona_batch,
)
from dt147.scenarios.catalog import SCENARIOS_CATALOG
from dt147.scenarios.mapping_from_paper import (
    generate_scenario_coverage_report,
    validate_rq1_scenario_coverage,
)


class TestPersonaSchemaAndBranching:
    """Test persona schema attributes and branching constraints."""

    def test_valid_caregiver_yes(self):
        p = Persona(
            id="PER-0001",
            age_band="25-34",
            gender="female",
            education="higher education",
            employment="employed",
            hours_work_school="21-40h",
            hours_other="11-20h",
            has_caregiver="yes",
            support_sufficient="yes",
            need_caregiver=None,
            role="help_seeker",
            digital_skill=3,
            security_anxiety=0.45,
            trust_in_supporter=0.8,
        )
        assert p.has_caregiver == "yes"
        assert p.support_sufficient == "yes"
        assert p.need_caregiver is None

    def test_valid_caregiver_no(self):
        p = Persona(
            id="PER-0002",
            age_band="65-74",
            gender="male",
            education="grammar school",
            employment="retired",
            hours_work_school="up to 10h",
            hours_other="11-20h",
            has_caregiver="no",
            support_sufficient=None,
            need_caregiver="yes",
            role="help_seeker",
            digital_skill=2,
            security_anxiety=0.7,
            trust_in_supporter=0.5,
        )
        assert p.has_caregiver == "no"
        assert p.need_caregiver == "yes"
        assert p.support_sufficient is None

    def test_invalid_branching_caregiver_yes_missing_sufficient(self):
        with pytest.raises(ValidationError):
            Persona(
                id="PER-0003",
                age_band="35-44",
                gender="male",
                education="higher education",
                employment="employed",
                hours_work_school="21-40h",
                hours_other="11-20h",
                has_caregiver="yes",
                support_sufficient=None,  # Invalid: must provide support_sufficient
                need_caregiver=None,
                role="supporter",
                digital_skill=4,
                security_anxiety=0.2,
                trust_in_supporter=0.9,
            )

    def test_invalid_branching_caregiver_yes_with_need_caregiver(self):
        with pytest.raises(ValidationError):
            Persona(
                id="PER-0004",
                age_band="35-44",
                gender="male",
                education="higher education",
                employment="employed",
                hours_work_school="21-40h",
                hours_other="11-20h",
                has_caregiver="yes",
                support_sufficient="yes",
                need_caregiver="yes",  # Invalid: cannot have need_caregiver
                role="supporter",
                digital_skill=4,
                security_anxiety=0.2,
                trust_in_supporter=0.9,
            )

    def test_invalid_branching_caregiver_no_with_support_sufficient(self):
        with pytest.raises(ValidationError):
            Persona(
                id="PER-0005",
                age_band="35-44",
                gender="male",
                education="higher education",
                employment="employed",
                hours_work_school="21-40h",
                hours_other="11-20h",
                has_caregiver="no",
                support_sufficient="yes",  # Invalid
                need_caregiver="no",
                role="supporter",
                digital_skill=4,
                security_anxiety=0.2,
                trust_in_supporter=0.9,
            )

    def test_invalid_skill_range(self):
        with pytest.raises(ValidationError):
            Persona(
                id="PER-0006",
                age_band="25-34",
                gender="female",
                education="higher education",
                employment="employed",
                hours_work_school="21-40h",
                hours_other="11-20h",
                has_caregiver="yes",
                support_sufficient="yes",
                role="supporter",
                digital_skill=6,  # Invalid: > 5
                security_anxiety=0.3,
                trust_in_supporter=0.8,
            )


class TestPersonaValidatorsAndPII:
    """Test batch uniqueness and PII prevention."""

    def test_pii_detection(self):
        with pytest.raises(PIIFoundError):
            assert_no_pii("Contact user at john.doe@example.com for credentials")

    def test_duplicate_id_in_batch(self):
        p1 = Persona(
            id="PER-DUP",
            age_band="25-34",
            gender="female",
            education="higher education",
            employment="employed",
            hours_work_school="21-40h",
            hours_other="11-20h",
            has_caregiver="yes",
            support_sufficient="yes",
            role="help_seeker",
            digital_skill=3,
            security_anxiety=0.4,
            trust_in_supporter=0.7,
        )
        p2 = Persona(
            id="PER-DUP",  # Duplicate ID
            age_band="35-44",
            gender="male",
            education="higher education",
            employment="employed",
            hours_work_school="21-40h",
            hours_other="11-20h",
            has_caregiver="no",
            need_caregiver="no",
            role="supporter",
            digital_skill=4,
            security_anxiety=0.2,
            trust_in_supporter=0.9,
        )
        with pytest.raises(ValueError) as exc:
            validate_persona_batch([p1, p2])
        assert "Duplicate persona ID" in str(exc.value)


class TestPersonaCalibrationN10000:
    """Test calibration: N=10,000 marginals deviate from Table 5 <= 1 percentage point."""

    def test_n10000_calibration_accuracy(self):
        gen = PersonaGenerator()
        personas = gen.generate_personas(n=10000, seed=42)

        assert len(personas) == 10000
        deviations = compute_marginal_deviations(personas)

        # In N=10,000 with fixed seed, max deviation per variable must be <= 1.0 percentage point
        for var, max_dev in deviations.items():
            assert (
                max_dev <= 1.0
            ), f"Variable '{var}' exceeded 1 percentage point deviation: {max_dev}%"


class TestStratifiedSampleN60:
    """Test stratified sampling N=60 and rare group preservation."""

    def test_n60_sample_generation_and_rare_groups(self):
        gen = PersonaGenerator()
        sample60 = gen.generate_stratified_sample_n60(seed=2026)

        assert len(sample60) == 60

        oversampled = [p for p in sample60 if p.is_oversampled]
        assert len(oversampled) >= 5

        # Check that rare groups exist
        genders = {p.gender for p in sample60}
        educations = {p.education for p in sample60}
        employments = {p.employment for p in sample60}

        assert "other" in genders
        assert "prefer not to disclose" in genders
        assert "primary school 9 yrs" in educations
        assert "recruit" in employments


class TestScenariosCatalogAndCoverage:
    """Test scenarios catalog completeness and Table 4 RQ1 coverage."""

    def test_catalog_minimum_size(self):
        assert len(SCENARIOS_CATALOG) >= 8

    def test_scenarios_attributes(self):
        for s in SCENARIOS_CATALOG:
            assert s.id.startswith("SCN-")
            assert len(s.correct_steps) >= 3
            assert len(s.common_failure_points) >= 1
            assert "strict" in s.success_criteria
            assert "fail" in s.success_criteria
            assert s.assistance_needed_pct > 0.0

    def test_rq1_coverage_rule(self):
        # Must pass and have at least 1 scenario for Q7, Q8, Q9
        assert validate_rq1_scenario_coverage() is True

    def test_coverage_report_generation(self, tmp_path: Path):
        rep_path = tmp_path / "scenario_coverage.csv"
        df = generate_scenario_coverage_report(output_path=rep_path)
        assert rep_path.exists()
        assert len(df) > 10

        # Check RQ1 question groups are covered
        df_covered = df[df["has_scenario"]]
        covered_qs = set(df_covered["question_id"])
        assert {"Q7", "Q8", "Q9"}.issubset(covered_qs)
