"""Synthetic persona generator calibrated to Table 5 demographics."""

import random
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

from dt147.personas.schema import Persona
from dt147.personas.validators import validate_persona_batch
from dt147.utils.guards import assert_local_only
from dt147.utils.seed import set_global_seed

RARE_CATEGORIES = {
    "gender": ["other", "prefer not to disclose"],
    "education": ["primary school 9 yrs", "prefer not to disclose"],
    "employment": ["recruit", "housewife/husband"],
}


class PersonaGenerator:
    """Calibrated generator synthesizing personas matching empirical marginals of Table 5."""

    def __init__(
        self,
        table5_path: Path | str = "data/raw/paper_tables/table5_demographics.csv",
        age_normalized: bool = True,
    ):
        assert_local_only()
        self.table5_path = Path(table5_path)
        self.age_normalized = age_normalized
        self.distributions = self._load_distributions()

    def _load_distributions(self) -> Dict[str, Dict[str, float]]:
        """Load empirical probability distributions from raw Table 5 CSV."""
        if not self.table5_path.exists():
            raise FileNotFoundError(f"Table 5 CSV not found at {self.table5_path}")

        df = pd.read_csv(self.table5_path)
        distributions: Dict[str, Dict[str, float]] = {}

        for var, group in df.groupby("variable", sort=False):
            probs: Dict[str, float] = {}
            total_n = group["n"].sum()
            for _, row in group.iterrows():
                cat = str(row["category_as_printed"])
                if self.age_normalized and var == "age" and cat == "18-34":
                    cat = "18-24"
                probs[cat] = float(row["n"]) / total_n
            distributions[var] = probs

        return distributions

    def sample_category(
        self,
        var_name: str,
        rng: random.Random,
        distribution_override: Optional[Dict[str, float]] = None,
    ) -> str:
        """Sample a category based on the variable's probability distribution."""
        probs = distribution_override or self.distributions[var_name]
        cats = list(probs.keys())
        weights = list(probs.values())
        return rng.choices(cats, weights=weights, k=1)[0]

    def generate_single_persona(
        self,
        persona_id: str,
        rng: random.Random,
        role: Optional[str] = None,
        use_soft_dependencies: bool = False,
        is_oversampled: bool = False,
    ) -> Persona:
        """Synthesize a single Persona according to marginal probabilities and branching logic."""
        age_band = self.sample_category("age", rng)
        gender = self.sample_category("gender", rng)
        education = self.sample_category("education", rng)
        employment = self.sample_category("socioeconomic", rng)
        hours_work = self.sample_category("hours_work_school", rng)
        hours_other = self.sample_category("hours_other", rng)

        # Soft dependencies (TODO-VERIFY: directional trends described in Sein 2026 text p.7, 13)
        caregiver_prob = self.distributions["has_caregiver"].copy()
        if use_soft_dependencies:
            # Young pupils/students slightly less likely to have caregiver
            if employment == "pupil or student" or age_band in ["18-24", "18-34"]:
                caregiver_prob["yes"] = max(0.60, caregiver_prob["yes"] - 0.10)
                caregiver_prob["no"] = 1.0 - caregiver_prob["yes"]

        has_caregiver = rng.choices(
            ["yes", "no"],
            weights=[caregiver_prob["yes"], caregiver_prob["no"]],
            k=1,
        )[0]

        support_sufficient = None
        need_caregiver = None

        if has_caregiver == "yes":
            support_sufficient = self.sample_category("support_sufficient", rng)
        else:
            need_caregiver = self.sample_category("need_caregiver", rng)

        # Derive psychological and technical parameters
        assigned_role = role or rng.choice(["supporter", "help_seeker"])

        # Base skill rating: influenced by education and internet hours
        skill_base = 3
        if education in ["higher education"]:
            skill_base += 1
        elif education in ["primary school 9 yrs", "vocational education"]:
            skill_base -= 1
        if hours_work == "41+h":
            skill_base += 1
        elif hours_work == "up to 10h":
            skill_base -= 1
        digital_skill = max(1, min(5, skill_base + rng.choice([-1, 0, 1])))

        # Anxiety: higher in low skill and help_seeker
        anxiety_base = (
            0.5 + (0.1 if assigned_role == "help_seeker" else -0.1) - (digital_skill * 0.08)
        )
        security_anxiety = float(np.clip(rng.normalvariate(anxiety_base, 0.15), 0.05, 0.95))

        # Trust in supporter
        trust_base = 0.75 if support_sufficient == "yes" else 0.45
        trust_in_supporter = float(np.clip(rng.normalvariate(trust_base, 0.15), 0.1, 0.99))

        rel_options = ["family_child", "family_parent", "family_spouse", "friend", "colleague"]
        supporter_rel = rng.choice(rel_options) if has_caregiver == "yes" else "none"

        return Persona(
            id=persona_id,
            age_band=age_band,  # type: ignore
            gender=gender,  # type: ignore
            education=education,  # type: ignore
            employment=employment,  # type: ignore
            hours_work_school=hours_work,  # type: ignore
            hours_other=hours_other,  # type: ignore
            has_caregiver=has_caregiver,  # type: ignore
            support_sufficient=support_sufficient,  # type: ignore
            need_caregiver=need_caregiver,  # type: ignore
            role=assigned_role,  # type: ignore
            digital_skill=digital_skill,
            security_anxiety=round(security_anxiety, 4),
            trust_in_supporter=round(trust_in_supporter, 4),
            supporter_relationship=supporter_rel,
            is_oversampled=is_oversampled,
        )

    def generate_personas(
        self,
        n: int = 60,
        seed: int = 2026,
        use_soft_dependencies: bool = False,
    ) -> List[Persona]:
        """Generate N synthetic personas with fixed seed."""
        set_global_seed(seed)
        rng = random.Random(seed)
        personas: List[Persona] = []

        for i in range(1, n + 1):
            pid = f"PER-{i:04d}"
            role = "supporter" if (i % 2 == 1) else "help_seeker"
            persona = self.generate_single_persona(
                persona_id=pid,
                rng=rng,
                role=role,
                use_soft_dependencies=use_soft_dependencies,
            )
            personas.append(persona)

        validate_persona_batch(personas)
        return personas

    def generate_stratified_sample(
        self, n: int = 60, seed: int = 2026, ensure_rare_groups: bool = True
    ) -> List[Persona]:
        """Generate stratified persona sample with optional guaranteed rare groups."""
        if n == 60 and ensure_rare_groups:
            return self.generate_stratified_sample_n60(seed=seed)
        return self.generate_personas(n=n, seed=seed)

    def generate_stratified_sample_n60(self, seed: int = 2026) -> List[Persona]:
        """Generate N=60 stratified sample ensuring representation of rare categories."""
        set_global_seed(seed)
        rng = random.Random(seed)
        personas: List[Persona] = []

        # 1. Guarantee at least 1 persona for each rare category
        rare_configs: List[Dict[str, Any]] = [
            {"gender": "other", "is_oversampled": True},
            {"gender": "prefer not to disclose", "is_oversampled": True},
            {"education": "primary school 9 yrs", "is_oversampled": True},
            {"education": "prefer not to disclose", "is_oversampled": True},
            {"employment": "recruit", "is_oversampled": True},
            {"employment": "housewife/husband", "is_oversampled": True},
        ]

        current_id = 1
        for cfg in rare_configs:
            p = self.generate_single_persona(
                persona_id=f"PER-{current_id:04d}",
                rng=rng,
                role="help_seeker" if (current_id % 2 == 0) else "supporter",
                is_oversampled=True,
            )
            # Apply specific rare attribute
            p_dict = p.model_dump()
            p_dict.update(cfg)
            p_over = Persona(**p_dict)
            personas.append(p_over)
            current_id += 1

        # 2. Fill the remaining 54 personas according to empirical marginals
        remaining = 60 - len(personas)
        for _ in range(remaining):
            role = "supporter" if (current_id % 2 == 1) else "help_seeker"
            p = self.generate_single_persona(
                persona_id=f"PER-{current_id:04d}",
                rng=rng,
                role=role,
                is_oversampled=False,
            )
            personas.append(p)
            current_id += 1

        validate_persona_batch(personas)
        return personas
