"""Integration tests for Phase 5: Pilot pipelines and null variant verification."""

from dt147.analysis.saturation import SaturationAnalyzer
from dt147.analysis.thematic import DualCoderThematicAnalyzer
from dt147.personas.generator import PersonaGenerator
from dt147.simulation.interview_sim import InterviewSimulator
from dt147.simulation.usability_sim import run_pilot_simulation


class TestPilotSimulationsAndNullControl:
    """Verify pilot executions and prove that Null Variant does not generate spurious effects."""

    def test_null_variant_vs_baseline_null_effect(self):
        """CRITICAL ANTI-CIRCULARITY CHECK:

        Null variant has quality_score == 0.10 matching baseline.
        It must not produce any statistically substantial advantage over baseline.
        """
        baseline_res = run_pilot_simulation("baseline", seed=2026, n_personas=6, n_scenarios=3)
        null_res = run_pilot_simulation("null_variant", seed=2026, n_personas=6, n_scenarios=3)

        assert baseline_res["guide_name"] == "baseline_faq_checklist"
        assert null_res["guide_name"] == "null_variant"

        # Strict task success must be identical under identical quality scores and seeds
        assert baseline_res["strict_task_success_pct"] == null_res["strict_task_success_pct"]

        # Mean SUS delta must be trivial (|diff| <= 2.0 points)
        sus_diff = abs(null_res["mean_simulated_sus"] - baseline_res["mean_simulated_sus"])
        assert sus_diff <= 2.0, f"Null variant produced unexpected SUS advantage: {sus_diff}"

    def test_variant_pilot_advantage(self):
        """Verify that role-aware variant demonstrates superior usability and error recovery."""
        baseline_res = run_pilot_simulation("baseline", seed=2026, n_personas=6, n_scenarios=3)
        variant_res = run_pilot_simulation("variant", seed=2026, n_personas=6, n_scenarios=3)

        # Variant should achieve higher or equal lenient task success due to safe escalation
        assert variant_res["lenient_task_success_pct"] >= baseline_res["lenient_task_success_pct"]

        # Variant should achieve substantially higher SUS score
        assert variant_res["mean_simulated_sus"] > baseline_res["mean_simulated_sus"]
        assert variant_res["mean_simulated_sus"] - baseline_res["mean_simulated_sus"] >= 5.0


class TestQualitativeInterviewAndSaturationPipeline:
    """End-to-end integration test of interview generation, dual coding, and saturation."""

    def test_interview_to_saturation_pipeline(self):
        # 1. Generate personas
        gen = PersonaGenerator()
        personas = gen.generate_personas(n=10, seed=2026)

        # 2. Simulate interviews
        int_sim = InterviewSimulator()
        transcripts = int_sim.generate_interview_batch(personas, seed=2026)
        assert len(transcripts) == 10

        # 3. Dual coding analysis
        analyzer = DualCoderThematicAnalyzer()
        res = analyzer.analyze_transcripts(transcripts)
        assert res["n_transcripts"] == 10
        assert res["reliability"]["cohens_kappa"] >= 0.60

        # 4. Saturation curve
        sat = SaturationAnalyzer(target_coverage=0.95)
        curve = sat.compute_discovery_curve(res["coder1_incidence"], n_permutations=100, seed=42)
        assert len(curve) == 10

        total_codes = int((res["coder1_incidence"].sum(axis=0) > 0).sum())
        sat_point = sat.find_saturation_point(curve, total_codes=total_codes)
        assert sat_point["saturation_point_95pct"] <= 10
        assert sat_point["saturation_reached"] is True
