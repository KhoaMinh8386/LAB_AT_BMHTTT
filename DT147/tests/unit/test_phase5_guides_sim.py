"""Unit tests for Phase 5: Guides, Cognitive Agent, SUS Model, Thematic & Saturation."""

import numpy as np
from hypothesis import given
from hypothesis import strategies as st

from dt147.analysis.saturation import SaturationAnalyzer
from dt147.analysis.thematic import DualCoderThematicAnalyzer
from dt147.guides.baseline import BaselineGuide, NullVariantGuide
from dt147.guides.variant import RoleAwareGuide
from dt147.personas.schema import Persona
from dt147.scenarios.catalog import SCENARIOS_CATALOG
from dt147.simulation.agent import CognitiveAgent
from dt147.simulation.interview_sim import InterviewSimulator
from dt147.simulation.sus_model import (
    compute_standard_sus_score,
    get_sus_adjective_rating,
)
from dt147.simulation.usability_sim import UsabilitySimulator


def make_test_persona(role: str = "help_seeker", skill: int = 3) -> Persona:
    return Persona(
        id="PER-TEST",
        age_band="25-34",
        gender="female",
        education="higher education",
        employment="employed",
        hours_work_school="21-40h",
        hours_other="11-20h",
        has_caregiver="yes",
        support_sufficient="yes",
        need_caregiver=None,
        role=role,
        digital_skill=skill,
        security_anxiety=0.45,
        trust_in_supporter=0.80,
    )


class TestGuidesAndAblation:
    """Test Baseline, Null, and RoleAware guides including ablation toggles."""

    def test_baseline_guide_properties(self):
        guide = BaselineGuide()
        assert guide.name == "baseline_faq_checklist"
        assert guide.quality_score == 0.10
        scn = SCENARIOS_CATALOG[0]
        instr = guide.get_instruction(scn, role="help_seeker")
        assert instr.quality_score == 0.10
        assert instr.has_communication_script is False
        assert instr.has_privacy_warning is False
        assert len(instr.steps) == len(scn.correct_steps)

    def test_null_variant_guide_properties(self):
        guide = NullVariantGuide()
        assert guide.name == "null_variant"
        assert guide.quality_score == 0.10  # Must match baseline exactly
        scn = SCENARIOS_CATALOG[0]
        instr = guide.get_instruction(scn, role="supporter")
        assert instr.quality_score == 0.10
        assert instr.has_communication_script is False

    def test_role_aware_guide_ablation(self):
        # Fully loaded variant
        full_guide = RoleAwareGuide()
        assert full_guide.quality_score == 0.35  # 0.10 + 5 * 0.05
        scn = SCENARIOS_CATALOG[0]
        instr_seeker = full_guide.get_instruction(scn, role="help_seeker")
        assert instr_seeker.has_communication_script is True
        assert instr_seeker.has_privacy_warning is True
        assert any("[SCRIPT]" in s for s in instr_seeker.steps)
        assert any("[PRIVACY PROTOCOL]" in s for s in instr_seeker.steps)

        # Supporter gets coaching steps
        instr_supporter = full_guide.get_instruction(scn, role="supporter")
        assert any("[COACHING]" in s for s in instr_supporter.steps)

        # Ablated guide (turn off scripts and privacy)
        ablated_guide = RoleAwareGuide(
            has_communication_scripts=False,
            has_privacy_verification_protocol=False,
        )
        assert ablated_guide.quality_score == 0.25  # 0.10 + 3 * 0.05
        abl_instr = ablated_guide.get_instruction(scn, role="help_seeker")
        assert abl_instr.has_communication_script is False
        assert abl_instr.has_privacy_warning is False


class TestCognitiveAgentAndSimulation:
    """Test CognitiveAgent mathematical formulas and UsabilitySimulator trial execution."""

    def test_sigmoid_and_probability_bounds(self):
        persona = make_test_persona()
        agent = CognitiveAgent(persona=persona)

        # Extreme sigmoid inputs
        assert agent.sigmoid(100.0) == 1.0
        assert agent.sigmoid(-100.0) == 0.0
        assert agent.sigmoid(0.0) == 0.5

        scn = SCENARIOS_CATALOG[0]
        guide = BaselineGuide()
        instr = guide.get_instruction(scn, role="help_seeker")

        p = agent.compute_step_probability(scn, instr)
        assert 0.05 <= p <= 0.98

    def test_usability_sim_trial_execution(self):
        persona = make_test_persona(role="help_seeker", skill=4)
        scn = SCENARIOS_CATALOG[0]
        guide = RoleAwareGuide()

        sim = UsabilitySimulator()
        result = sim.run_trial(
            persona=persona, scenario=scn, guide=guide, run_id="RUN-TEST-01", seed=42
        )

        assert result.run_id == "RUN-TEST-01"
        assert result.persona_id == persona.id
        assert result.scenario_id == scn.id
        assert result.total_time_sec > 0.0
        assert result.data_origin == "synthetic"
        assert result.completion_status in [
            "strict_success",
            "lenient_success",
            "partial",
            "fail",
        ]
        assert len(result.step_outcomes) == len(scn.correct_steps)


class TestSUSModelAndHypothesis:
    """Test System Usability Scale model, adjective ratings, and property-based bounds."""

    def test_canonical_sus_calculation(self):
        # Perfect SUS score (all 5s for odd, all 1s for even)
        # odd items contribute 5 - 1 = 4 each (5 * 4 = 20)
        # even items contribute 5 - 1 = 4 each (5 * 4 = 20)
        # total = 40 * 2.5 = 100.0
        perfect = [5, 1, 5, 1, 5, 1, 5, 1, 5, 1]
        assert compute_standard_sus_score(perfect) == 100.0
        assert get_sus_adjective_rating(100.0) == "Excellent / Best Imaginable"

        # Worst SUS score (all 1s for odd, all 5s for even)
        # odd items contribute 1 - 1 = 0
        # even items contribute 5 - 5 = 0
        worst = [1, 5, 1, 5, 1, 5, 1, 5, 1, 5]
        assert compute_standard_sus_score(worst) == 0.0
        assert get_sus_adjective_rating(0.0) == "Poor (Not Acceptable)"

        # Neutral 3s
        # (3-1)*5 + (5-3)*5 = 10 + 10 = 20 * 2.5 = 50.0
        neutral = [3] * 10
        assert compute_standard_sus_score(neutral) == 50.0
        assert get_sus_adjective_rating(50.0) == "OK (Marginal)"

    @given(
        st.lists(
            st.integers(min_value=1, max_value=5),
            min_size=10,
            max_size=10,
        )
    )
    def test_property_sus_score_in_bounds(self, items):
        """Property-based test: Any valid 10-item Likert vector yields SUS in [0, 100]."""
        score = compute_standard_sus_score(items)
        assert 0.0 <= score <= 100.0

    @given(
        skill=st.integers(min_value=1, max_value=5),
        anxiety=st.floats(min_value=0.05, max_value=0.95),
        trust=st.floats(min_value=0.10, max_value=0.99),
        q_guide=st.floats(min_value=0.10, max_value=0.50),
    )
    def test_property_step_probability_bounds(self, skill, anxiety, trust, q_guide):
        """Property-based test: Step probability is always bounded in [0.05, 0.98]."""
        p = Persona(
            id="PER-PROP",
            age_band="25-34",
            gender="male",
            education="grammar school",
            employment="employed",
            hours_work_school="21-40h",
            hours_other="11-20h",
            has_caregiver="yes",
            support_sufficient="yes",
            need_caregiver=None,
            role="help_seeker",
            digital_skill=skill,
            security_anxiety=round(anxiety, 4),
            trust_in_supporter=round(trust, 4),
        )
        agent = CognitiveAgent(persona=p)
        scn = SCENARIOS_CATALOG[0]
        guide = BaselineGuide()
        instr = guide.get_instruction(scn)
        instr.quality_score = q_guide

        prob = agent.compute_step_probability(scn, instr)
        assert 0.05 <= prob <= 0.98


class TestThematicAndSaturation:
    """Test InterviewSimulator, DualCoderThematicAnalyzer, and SaturationAnalyzer."""

    def test_interview_transcript_generation(self):
        persona = make_test_persona()
        sim = InterviewSimulator()
        transcripts = sim.generate_interview_batch([persona] * 3, seed=2026)

        assert len(transcripts) == 3
        for t in transcripts:
            assert t.word_count > 20
            assert len(t.dialogue) >= 4
            assert len(t.ground_truth_codes) >= 3
            assert t.data_origin == "synthetic"

    def test_dual_coder_and_cohens_kappa(self):
        sim = InterviewSimulator()
        personas = [make_test_persona(role="supporter"), make_test_persona(role="help_seeker")] * 3
        transcripts = sim.generate_interview_batch(personas, seed=2026)

        analyzer = DualCoderThematicAnalyzer()
        res = analyzer.analyze_transcripts(transcripts)

        assert res["n_transcripts"] == 6
        assert res["n_unique_codes"] == 27
        assert "reliability" in res

        rel = res["reliability"]
        assert 0.0 <= rel["observed_agreement_po"] <= 1.0
        # Simulated dual coders should have substantial agreement (kappa > 0.60)
        assert rel["cohens_kappa"] > 0.60

    def test_saturation_curve_and_stability(self):
        sim = InterviewSimulator()
        personas = [make_test_persona(role="supporter"), make_test_persona(role="help_seeker")] * 5
        transcripts = sim.generate_interview_batch(personas, seed=2026)

        analyzer = DualCoderThematicAnalyzer()
        thematic_res = analyzer.analyze_transcripts(transcripts)
        c1_mat = thematic_res["coder1_incidence"]

        sat = SaturationAnalyzer(target_coverage=0.90)
        curve = sat.compute_discovery_curve(c1_mat, n_permutations=100, seed=42)

        assert len(curve) == 10
        # Cumulative codes must be monotonically non-decreasing
        assert (curve["mean_cumulative_codes"].diff().dropna() >= 0).all()

        total_codes = int(np.sum(np.sum(c1_mat.values, axis=0) > 0))
        sat_point = sat.find_saturation_point(curve, total_codes=total_codes)
        assert sat_point["saturation_point_95pct"] <= 10

        # Stability across seeds
        stability = sat.evaluate_seed_stability(c1_mat, seeds=[13, 42, 2026], n_permutations=50)
        assert len(stability["saturation_points"]) == 3
        assert stability["coefficient_of_variation"] < 0.25
