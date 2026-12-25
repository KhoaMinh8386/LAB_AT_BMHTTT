"""Unit tests for WP3 (PersonaGeneratorV2, monotonicity, copula) and WP4 (priors.yaml)."""

from pathlib import Path
import numpy as np
import yaml
from scipy import stats

from dt147.personas.generator_v2 import PersonaGeneratorV2, copula_pin_sensitivity, map_score_to_1_5


class TestWP3WP4PersonasPriors:
    """Verify PersonaGeneratorV2 calibration and priors.yaml completeness."""

    def test_monotonic_skill_mapping(self):
        edges = np.array([2.0, 3.0, 4.0, 5.0])
        mapped = [map_score_to_1_5(x, edges) for x in [1.0, 2.5, 3.5, 4.5, 5.5]]
        assert mapped == [1, 2, 3, 4, 5]
        assert all(mapped[i] <= mapped[i + 1] for i in range(len(mapped) - 1))

    def test_generator_v2_n10000_wasserstein_and_ks(self):
        gen2 = PersonaGeneratorV2()
        personas = gen2.generate_personas_v2(n=10000, seed=42, stratified=False)
        assert len(personas) == 10000

        gen_skills = np.array([p.digital_skill for p in personas], dtype=float)
        w_dist = stats.wasserstein_distance(gen_skills, gen2.soton_skill_1_5, v_weights=gen2._soton_weights)
        ks_res = stats.ks_2samp(gen_skills, gen2.soton_skill_1_5)
        assert w_dist < 0.25
        assert ks_res.statistic < 0.15

    def test_copula_pin_sensitivity_runs(self):
        gen2 = PersonaGeneratorV2()
        personas = gen2.generate_personas_v2(n=200, seed=42, stratified=False)
        df_cop = copula_pin_sensitivity(personas)
        assert len(df_cop) == 5
        assert set(df_cop["rho"]) == {-0.4, -0.2, 0.0, 0.2, 0.4}
        assert all(df_cop["quality"] == "assumed")

    def test_priors_yaml_schema_and_sources(self):
        priors = yaml.safe_load(Path("configs/priors.yaml").read_text(encoding="utf-8"))
        required_keys = {"value", "ci95", "source", "n", "quality", "transform"}
        valid_qualities = {"high", "suspect", "assumed"}
        for section, entries in priors.items():
            for name, item in entries.items():
                assert required_keys.issubset(item.keys()), f"Missing keys in {section}.{name}"
                assert item["quality"] in valid_qualities
                assert len(item["ci95"]) == 2
