"""Persona Generator v2 calibrated against raked Southampton PMT priors (WP3)."""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

from dt147.calibration import calibrate_southampton
from dt147.external import load_southampton
from dt147.personas.generator import PersonaGenerator
from dt147.personas.schema import Persona
from dt147.utils.guards import assert_local_only


def _weighted_quantile_edges(values: np.ndarray, weights: np.ndarray, probs: list[float]) -> np.ndarray:
    """Compute weighted quantile edges for monotonic binning into 1..5."""
    order = np.argsort(values)
    v = values[order]
    w = weights[order]
    cdf = np.cumsum(w) / np.sum(w)
    return np.interp(probs, cdf, v)


def map_score_to_1_5(val: float, edges: np.ndarray) -> int:
    """Monotonically map a continuous score into integer 1..5 given 4 quantile edges."""
    for idx, edge in enumerate(edges, start=1):
        if val <= edge:
            return idx
    return 5


class PersonaGeneratorV2(PersonaGenerator):
    """Persona generator v2 deriving Skill, Anxiety, Trust from raked Southampton PMT."""

    def __init__(
        self,
        table5_path: str | Path = "data/raw/paper_tables/table5_demographics.csv",
        southampton_path: str | Path = "data/raw/external/southampton_pmt/Private_Citizen_Perceptions_of_Cybersecurity.xlsx",
        weight_cap: float | None = 5.0,
        age_normalized: bool = True,
    ):
        super().__init__(table5_path=table5_path, age_normalized=age_normalized)
        assert_local_only()
        df_s = load_southampton(southampton_path)
        self.df_soton_cal, self.raking_diag = calibrate_southampton(
            df_s, table5_path=table5_path, weight_cap=weight_cap
        )
        w = self.df_soton_cal["rake_weight"].values

        # Skill proxy: combination of SE and self-reported expertise (Q14)
        is_exp = self.df_soton_cal["Q14"].astype(str).str.contains("expert", case=False).astype(float).values
        raw_skill = 0.7 * self.df_soton_cal["SE"].values + 0.3 * (1.0 + 4.0 * is_exp)
        self.skill_edges = _weighted_quantile_edges(raw_skill, w, [0.2, 0.4, 0.6, 0.8])
        self.soton_skill_1_5 = np.array([map_score_to_1_5(v, self.skill_edges) for v in raw_skill], dtype=float)

        # Anxiety proxy: mean(SUS, SEV)
        raw_anx = 0.5 * (self.df_soton_cal["SUS"].values + self.df_soton_cal["SEV"].values)
        self.anx_edges = _weighted_quantile_edges(raw_anx, w, [0.2, 0.4, 0.6, 0.8])

        # Trust proxy: Q10_4..Q10_8 (perceived response efficacy)
        q10_cols = [f"Q10_{i}" for i in range(4, 9)]
        raw_trust = self.df_soton_cal[q10_cols].mean(axis=1).values
        self.trust_edges = _weighted_quantile_edges(raw_trust, w, [0.2, 0.4, 0.6, 0.8])

        self._soton_weights = w / np.sum(w)
        self._raw_skill = raw_skill
        self._raw_anx = raw_anx
        self._raw_trust = raw_trust

    def generate_personas_v2(self, n: int = 60, seed: int = 42, stratified: bool = True) -> list[Persona]:
        """Generate n personas with Table 5 demographics and raked Southampton psychometric traits."""
        base_personas = (
            self.generate_stratified_sample(n=n, seed=seed)
            if stratified
            else self.generate_personas(n=n, seed=seed)
        )
        rng = np.random.default_rng(seed + 1000)
        idx = rng.choice(len(self.df_soton_cal), size=len(base_personas), replace=True, p=self._soton_weights)

        out: list[Persona] = []
        for p, i in zip(base_personas, idx):
            skill_val = float(map_score_to_1_5(self._raw_skill[i], self.skill_edges))
            anx_val = float(map_score_to_1_5(self._raw_anx[i], self.anx_edges))
            trust_val = float(map_score_to_1_5(self._raw_trust[i], self.trust_edges))
            p_dict = p.model_dump()
            p_dict["digital_skill"] = int(skill_val)
            p_dict["anxiety"] = float((anx_val - 1.0) / 4.0)
            p_dict["trust_in_supporter"] = float((trust_val - 1.0) / 4.0)
            p_dict["calibration_source"] = "Sein2026_Table5_plus_Southampton_Raked_v2"
            out.append(Persona(**p_dict))
        return out


def copula_pin_sensitivity(
    personas: list[Persona],
    base_pin_prob: float = 0.1861,
    rhos: tuple[float, ...] = (-0.4, -0.2, 0.0, 0.2, 0.4),
    seed: int = 42,
) -> pd.DataFrame:
    """Gaussian copula sensitivity analysis coupling Skill and PIN-sharing probability (assumed)."""
    rng = np.random.default_rng(seed)
    skills = np.array([p.digital_skill for p in personas], dtype=float)
    z_skill = (skills - np.mean(skills)) / max(float(np.std(skills)), 1e-6)
    n = len(personas)
    thresh = stats.norm.ppf(1.0 - base_pin_prob)

    rows = []
    for rho in rhos:
        eps = rng.normal(0.0, 1.0, size=n)
        z_pin = rho * z_skill + np.sqrt(max(1.0 - rho ** 2, 0.0)) * eps
        pin_shared = z_pin > thresh
        rows.append({
            "rho": rho,
            "pin_sharing_rate": float(np.mean(pin_shared)),
            "quality": "assumed",
        })
    return pd.DataFrame(rows)
