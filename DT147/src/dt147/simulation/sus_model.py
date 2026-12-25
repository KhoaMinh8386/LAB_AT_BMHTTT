"""System Usability Scale (SUS) simulation model according to Brooke (1996)."""

import random
from typing import Dict, List, Literal

from pydantic import BaseModel, Field

from dt147.simulation.usability_sim import SimulationRunResult
from dt147.utils.guards import assert_local_only


def compute_standard_sus_score(items: List[int]) -> float:
    """Calculate the canonical System Usability Scale score (Brooke 1996).

    Args:
        items: List of 10 integer Likert responses (1 to 5).

    Returns:
        float: SUS score scaled to [0.0, 100.0].

    Raises:
        ValueError: If items list does not contain exactly 10 integers in [1, 5].
    """
    if len(items) != 10:
        raise ValueError(f"SUS requires exactly 10 items, got {len(items)}")

    total_contributions = 0
    for idx, val in enumerate(items, start=1):
        if not (1 <= val <= 5):
            raise ValueError(f"SUS item {idx} value {val} is outside valid range [1, 5]")

        if idx % 2 == 1:  # Odd items: 1, 3, 5, 7, 9 (positive)
            total_contributions += val - 1
        else:  # Even items: 2, 4, 6, 8, 10 (negative)
            total_contributions += 5 - val

    return round(total_contributions * 2.5, 2)


def get_sus_adjective_rating(score: float) -> str:
    """Determine Bangor et al. (2008) adjective acceptability rating."""
    if score >= 85.0:
        return "Excellent / Best Imaginable"
    elif score >= 70.0:
        return "Good (Acceptable)"
    elif score >= 50.0:
        return "OK (Marginal)"
    else:
        return "Poor (Not Acceptable)"


class SUSResult(BaseModel):
    """Container for simulated 10-item SUS response and composite score."""

    run_id: str
    persona_id: str
    guide_name: str
    items: List[int] = Field(min_length=10, max_length=10)
    sus_score: float = Field(ge=0.0, le=100.0)
    adjective_rating: str
    data_origin: Literal["synthetic"] = "synthetic"
    metadata: Dict[str, float | str | int] = {}


class SimulatedSUSModel:
    """Generates synthetic SUS responses based on task performance and guide quality."""

    def __init__(self):
        assert_local_only()

    def generate_sus(
        self,
        trial_result: SimulationRunResult,
        seed: int = 2026,
    ) -> SUSResult:
        """Synthesize 10 SUS Likert responses calibrated to simulated trial experience."""
        assert_local_only()
        rng = random.Random(seed)

        # Baseline latent satisfaction: 0.0 (terrible) to 1.0 (outstanding)
        latent = 0.50

        # Success bonus
        if trial_result.strict_task_success:
            latent += 0.25
        elif trial_result.lenient_task_success:
            latent += 0.12
        elif trial_result.completion_status == "fail":
            latent -= 0.20

        # Error penalty
        latent -= min(0.20, trial_result.error_count * 0.08)

        # Guide clarity bonus
        guide_q = float(trial_result.metadata.get("guide_quality_score", 0.10))
        latent += (guide_q - 0.10) * 0.40

        # Persona baseline influence
        skill = int(trial_result.metadata.get("persona_skill", 3))
        anxiety = float(trial_result.metadata.get("persona_anxiety", 0.5))
        latent += (skill - 3) * 0.04 - (anxiety - 0.5) * 0.10

        latent = max(0.05, min(0.95, latent))

        # Generate 10 Likert items
        # Positive items (1, 3, 5, 7, 9) scale positively with latent
        # Negative items (2, 4, 6, 8, 10) scale inversely with latent
        items: List[int] = []
        for i in range(1, 11):
            noise = rng.normalvariate(0.0, 0.45)
            if i % 2 == 1:
                # Target: 1 + 4 * latent
                raw = 1.0 + 4.0 * latent + noise
            else:
                # Target: 5 - 4 * latent
                raw = 5.0 - 4.0 * latent + noise

            val = int(round(max(1.0, min(5.0, raw))))
            items.append(val)

        score = compute_standard_sus_score(items)
        adjective = get_sus_adjective_rating(score)

        return SUSResult(
            run_id=trial_result.run_id,
            persona_id=trial_result.persona_id,
            guide_name=trial_result.guide_name,
            items=items,
            sus_score=score,
            adjective_rating=adjective,
            data_origin="synthetic",
            metadata={
                "seed": seed,
                "latent_satisfaction": round(latent, 4),
                "error_count": trial_result.error_count,
            },
        )
