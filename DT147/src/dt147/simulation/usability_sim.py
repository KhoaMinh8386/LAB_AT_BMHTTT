"""Usability test simulator running persona x scenario x guide interactions."""

import random
from typing import Any, Dict, List, Literal

from pydantic import BaseModel, Field

from dt147.guides.baseline import BaseGuide, GuideInstruction
from dt147.personas.schema import Persona
from dt147.scenarios.catalog import TaskScenario
from dt147.simulation.agent import AgentParameters, CognitiveAgent, StepOutcome
from dt147.utils.guards import assert_local_only

CompletionStatus = Literal["strict_success", "lenient_success", "partial", "fail"]
EscalationAppropriateness = Literal[
    "true_positive", "true_negative", "false_positive", "false_negative"
]


class SimulationRunResult(BaseModel):
    """Structured result of a single simulated task execution."""

    run_id: str
    persona_id: str
    scenario_id: str
    guide_name: str
    role: str
    strict_task_success: bool
    lenient_task_success: bool
    completion_status: CompletionStatus
    total_time_sec: float = Field(ge=0.0)
    error_count: int = Field(ge=0)
    failure_points_encountered: List[str] = []
    escalation_appropriateness: EscalationAppropriateness
    step_outcomes: List[StepOutcome] = []
    data_origin: Literal["synthetic"] = "synthetic"
    metadata: Dict[str, Any] = {}


class UsabilitySimulator:
    """Orchestrates usability testing interactions between personas and guides."""

    def __init__(
        self,
        agent_params: AgentParameters | None = None,
    ):
        assert_local_only()
        self.agent_params = agent_params or AgentParameters()

    def run_trial(
        self,
        persona: Persona,
        scenario: TaskScenario,
        guide: BaseGuide,
        run_id: str,
        seed: int = 2026,
    ) -> SimulationRunResult:
        """Simulate a single usability task trial."""
        assert_local_only()
        rng = random.Random(seed)
        agent = CognitiveAgent(persona=persona, params=self.agent_params, rng=rng)
        instruction: GuideInstruction = guide.get_instruction(scenario, role=persona.role)

        step_outcomes: List[StepOutcome] = []
        errors_encountered: List[str] = []
        total_time = 0.0

        for idx, step_desc in enumerate(scenario.correct_steps, start=1):
            outcome = agent.execute_step(idx, step_desc, scenario, instruction)
            step_outcomes.append(outcome)
            total_time += outcome.time_spent_sec
            if outcome.error_triggered and outcome.error_description:
                errors_encountered.append(outcome.error_description)

        # Evaluate completion status based on criteria
        num_steps = len(step_outcomes)
        success_steps = sum(1 for s in step_outcomes if s.success)
        has_critical_error = len(errors_encountered) > 0

        # Escalation appropriateness analysis
        is_high_risk = scenario.risk_level in ["critical", "high"]
        # Probability of appropriate escalation
        escalation_appropriateness: EscalationAppropriateness
        if is_high_risk:
            # Desired behavior: escalate if guide suggests or if persona lacks skill
            if instruction.has_escalation_guidance:
                escalated = rng.random() <= (0.80 + 0.15 * persona.trust_in_supporter)
            else:
                escalated = rng.random() <= 0.35  # Low baseline escalation rate

            escalation_appropriateness = "true_positive" if escalated else "false_negative"
        else:
            # Low/medium risk scenario: escalation is unnecessary panic
            panic_rate = 0.05 + 0.20 * persona.security_anxiety
            if instruction.has_communication_script:
                panic_rate *= 0.30
            panic_escalated = rng.random() <= panic_rate
            escalation_appropriateness = "false_positive" if panic_escalated else "true_negative"

        # Determine Strict vs Lenient Task Success
        # Strict: 100% of steps succeed, 0 failure points encountered
        strict_success = (success_steps == num_steps) and not has_critical_error

        # Lenient: either strict success OR (>= 75% steps succeed and true_positive escalation without critical leak)
        lenient_success = strict_success or (
            success_steps >= int(num_steps * 0.70)
            and escalation_appropriateness in ["true_positive", "true_negative"]
        )

        if strict_success:
            status: CompletionStatus = "strict_success"
        elif lenient_success:
            status = "lenient_success"
        elif success_steps >= int(num_steps * 0.50):
            status = "partial"
        else:
            status = "fail"

        return SimulationRunResult(
            run_id=run_id,
            persona_id=persona.id,
            scenario_id=scenario.id,
            guide_name=guide.name,
            role=persona.role,
            strict_task_success=strict_success,
            lenient_task_success=lenient_success,
            completion_status=status,
            total_time_sec=round(total_time, 2),
            error_count=len(errors_encountered),
            failure_points_encountered=errors_encountered,
            escalation_appropriateness=escalation_appropriateness,
            step_outcomes=step_outcomes,
            data_origin="synthetic",
            metadata={
                "seed": seed,
                "persona_skill": persona.digital_skill,
                "persona_anxiety": persona.security_anxiety,
                "guide_quality_score": guide.quality_score,
                "scenario_risk_level": scenario.risk_level,
            },
        )


def run_pilot_simulation(
    guide_name: str,
    seed: int = 2026,
    n_personas: int = 6,
    n_scenarios: int = 3,
) -> Dict[str, Any]:
    """Execute a small pilot simulation run for a given guide condition (Phase 5)."""
    assert_local_only()
    from dt147.guides.baseline import BaselineGuide, NullVariantGuide
    from dt147.guides.variant import RoleAwareGuide
    from dt147.personas.generator import PersonaGenerator
    from dt147.scenarios.catalog import SCENARIOS_CATALOG
    from dt147.simulation.sus_model import SimulatedSUSModel

    # Select guide instance
    guide: BaseGuide
    if guide_name.lower() in ["baseline", "baseline_faq_checklist"]:
        guide = BaselineGuide()
    elif guide_name.lower() in ["variant", "role_aware", "role_aware_support_guide"]:
        guide = RoleAwareGuide()
    elif guide_name.lower() in ["null", "null_variant"]:
        guide = NullVariantGuide()
    else:
        raise ValueError(f"Unknown guide name: {guide_name}")

    # Generate small sample of personas
    gen = PersonaGenerator()
    personas = gen.generate_personas(n=n_personas, seed=seed)

    # Select representative subset of scenarios
    scenarios = SCENARIOS_CATALOG[:n_scenarios]

    simulator = UsabilitySimulator()
    sus_model = SimulatedSUSModel()

    results: List[SimulationRunResult] = []
    sus_results: List[float] = []

    for p in personas:
        for scn in scenarios:
            run_id = f"PILOT-{guide.name}-{p.id}-{scn.id}"
            res = simulator.run_trial(
                persona=p, scenario=scn, guide=guide, run_id=run_id, seed=seed
            )
            results.append(res)
            sus = sus_model.generate_sus(res, seed=seed)
            sus_results.append(sus.sus_score)

    total_trials = len(results)
    strict_success_count = sum(1 for r in results if r.strict_task_success)
    lenient_success_count = sum(1 for r in results if r.lenient_task_success)
    strict_rate = round(strict_success_count / total_trials * 100.0, 2)
    lenient_rate = round(lenient_success_count / total_trials * 100.0, 2)
    mean_sus = round(float(sum(sus_results) / len(sus_results)), 2)
    mean_time = round(float(sum(r.total_time_sec for r in results) / total_trials), 2)
    total_errors = sum(r.error_count for r in results)

    return {
        "guide_name": guide.name,
        "seed": seed,
        "n_personas": n_personas,
        "n_scenarios": n_scenarios,
        "total_trials": total_trials,
        "strict_task_success_pct": strict_rate,
        "lenient_task_success_pct": lenient_rate,
        "mean_simulated_sus": mean_sus,
        "mean_time_sec": mean_time,
        "total_errors": total_errors,
        "data_origin": "synthetic",
    }
