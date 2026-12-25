"""Cognitive Agent simulation module implementing formal behavioral decision models."""

import math
import random
from typing import Optional

from pydantic import BaseModel, Field

from dt147.guides.baseline import GuideInstruction
from dt147.personas.schema import Persona
from dt147.scenarios.catalog import TaskScenario
from dt147.utils.guards import assert_local_only


class AgentParameters(BaseModel):
    """A priori behavioral coefficients calibrated to human-computer interaction literature."""

    beta_0: float = -0.50
    beta_skill: float = 0.45
    beta_anxiety: float = 0.40
    beta_trust: float = 0.30
    gamma_guide: float = 1.00
    base_step_time_sec: float = 30.0


class StepOutcome(BaseModel):
    """Result of attempting a single procedural task step."""

    step_index: int
    step_description: str
    success: bool
    time_spent_sec: float = Field(ge=0.0)
    error_triggered: bool
    error_description: Optional[str] = None
    step_probability: float = Field(ge=0.0, le=1.0)


class CognitiveAgent:
    """Simulated user agent whose step success and timing follow cognitive equations."""

    def __init__(
        self,
        persona: Persona,
        params: Optional[AgentParameters] = None,
        rng: Optional[random.Random] = None,
    ):
        assert_local_only()
        self.persona = persona
        self.params = params or AgentParameters()
        self.rng = rng or random.Random()

    def sigmoid(self, z: float) -> float:
        """Compute standard sigmoid logistic function with numerical overflow protection."""
        if z >= 20.0:
            return 1.0
        if z <= -20.0:
            return 0.0
        return 1.0 / (1.0 + math.exp(-z))

    def compute_step_probability(
        self,
        scenario: TaskScenario,
        instruction: GuideInstruction,
    ) -> float:
        """Calculate step success probability P_step according to simulation assumptions.

        P_step = sigma(beta_0 + beta_skill * Skill - beta_anxiety * Anxiety
                       + beta_trust * Trust + gamma_guide * Q_guide - delta_task)
        """
        # Task intrinsic difficulty: normalized from 0.1 to 0.6 based on scenario rank & failures
        delta_task = 0.15 + (scenario.rank_in_paper / 22.0) * 0.35

        # Mitigated anxiety: effective anxiety is reduced if guide has communication scripts
        eff_anxiety = self.persona.security_anxiety
        if instruction.has_communication_script:
            eff_anxiety = max(0.05, eff_anxiety * 0.75)

        z = (
            self.params.beta_0
            + self.params.beta_skill * self.persona.digital_skill
            - self.params.beta_anxiety * eff_anxiety
            + self.params.beta_trust * self.persona.trust_in_supporter
            + self.params.gamma_guide * instruction.quality_score
            - delta_task
        )

        p = self.sigmoid(z)
        # Constrain to realistic human probability bounds [0.05, 0.98]
        return max(0.05, min(0.98, p))

    def execute_step(
        self,
        step_idx: int,
        step_desc: str,
        scenario: TaskScenario,
        instruction: GuideInstruction,
    ) -> StepOutcome:
        """Simulate execution of a single task step."""
        p_step = self.compute_step_probability(scenario, instruction)
        roll = self.rng.random()
        success = roll <= p_step

        # Step time calculation: base modulated by skill, anxiety, and guide clarity
        skill_factor = 1.4 - 0.08 * self.persona.digital_skill
        anxiety_factor = 1.0 + 0.4 * self.persona.security_anxiety
        guide_speedup = 1.0 - 0.2 * instruction.quality_score
        noise = self.rng.uniform(0.85, 1.15)

        time_spent = (
            self.params.base_step_time_sec * skill_factor * anxiety_factor * guide_speedup * noise
        )

        error_triggered = False
        error_desc = None

        if not success:
            # Chance of triggering common failure point increases with anxiety
            # Decreases if guide has explicit privacy warnings
            p_error = 0.40 + 0.30 * self.persona.security_anxiety
            if instruction.has_privacy_warning:
                p_error *= 0.50

            if self.rng.random() <= p_error and scenario.common_failure_points:
                error_triggered = True
                error_desc = self.rng.choice(scenario.common_failure_points)

        return StepOutcome(
            step_index=step_idx,
            step_description=step_desc,
            success=success,
            time_spent_sec=round(time_spent, 2),
            error_triggered=error_triggered,
            error_description=error_desc,
            step_probability=round(p_step, 4),
        )
