"""Negative tests for Phase 5: Error handling, guard violations, and invariant enforcement."""

import pytest
from pydantic import ValidationError

from dt147.data.split import DataLeakageError, verify_no_leakage
from dt147.personas.schema import Persona
from dt147.personas.validators import PIIFoundError, assert_no_pii
from dt147.simulation.sus_model import compute_standard_sus_score
from dt147.simulation.usability_sim import run_pilot_simulation
from dt147.utils.guards import SecurityViolationError, assert_local_only


class TestNegativeSUSScoring:
    """Verify that invalid SUS responses are strictly rejected."""

    def test_sus_item_below_range_raises_value_error(self):
        invalid_items = [0, 2, 3, 4, 5, 1, 2, 3, 4, 5]
        with pytest.raises(ValueError, match="outside valid range"):
            compute_standard_sus_score(invalid_items)

    def test_sus_item_above_range_raises_value_error(self):
        invalid_items = [1, 2, 6, 4, 5, 1, 2, 3, 4, 5]
        with pytest.raises(ValueError, match="outside valid range"):
            compute_standard_sus_score(invalid_items)

    def test_sus_item_length_mismatch_raises_value_error(self):
        too_few = [1, 2, 3, 4, 5]
        with pytest.raises(ValueError, match="requires exactly 10 items"):
            compute_standard_sus_score(too_few)

        too_many = [1] * 11
        with pytest.raises(ValueError, match="requires exactly 10 items"):
            compute_standard_sus_score(too_many)


class TestNegativePersonaSchemaAndGuards:
    """Verify that persona schema violations and security violations raise appropriate exceptions."""

    def test_persona_missing_mandatory_field_raises_validation_error(self):
        with pytest.raises(ValidationError):
            Persona(
                id="PER-FAIL",
                age_band="25-34",
                # missing gender, education, employment, etc.
            )

    def test_persona_support_sufficient_with_no_caregiver_raises_validation_error(self):
        with pytest.raises(ValidationError, match="support_sufficient"):
            Persona(
                id="PER-FAIL-BRANCH",
                age_band="25-34",
                gender="female",
                education="higher education",
                employment="employed",
                hours_work_school="21-40h",
                hours_other="11-20h",
                has_caregiver="no",
                support_sufficient="yes",  # Invalid! Cannot have support_sufficient if has_caregiver == 'no'
                need_caregiver="yes",
                role="help_seeker",
                digital_skill=3,
                security_anxiety=0.5,
                trust_in_supporter=0.7,
            )

    def test_pii_in_input_raises_pii_found_error(self):
        text_with_ssn = "Contact participant at test@example.com or phone 0912345678"
        with pytest.raises(PIIFoundError):
            assert_no_pii(text_with_ssn)

    def test_external_network_call_raises_security_violation(self):
        with pytest.raises(SecurityViolationError, match="External network target"):
            assert_local_only(target="https://api.external-cloud.com/v1")

    def test_data_leakage_detector_raises_data_leakage_error(self):
        train_data = [
            {"persona_id": "PER-001"},
            {"persona_id": "PER-002"},
            {"persona_id": "PER-003"},
        ]
        test_data = [
            {"persona_id": "PER-003"},  # PER-003 is leaked!
            {"persona_id": "PER-004"},
            {"persona_id": "PER-005"},
        ]
        with pytest.raises(DataLeakageError, match="Train-Test Data Leakage Detected"):
            verify_no_leakage(train_data, test_data)

    def test_unknown_guide_name_in_pilot_raises_value_error(self):
        with pytest.raises(ValueError, match="Unknown guide name"):
            run_pilot_simulation(guide_name="non_existent_guide_xyz")
