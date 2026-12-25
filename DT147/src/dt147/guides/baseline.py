"""Baseline and Null Variant Support Guides."""

from pathlib import Path
from typing import Any, Dict, List, Optional

from pydantic import BaseModel

from dt147.scenarios.catalog import TaskScenario
from dt147.utils.guards import assert_local_only


class GuideInstruction(BaseModel):
    """Instruction packet delivered to an agent during task execution."""

    guide_name: str
    scenario_id: str
    role: str
    steps: List[str]
    has_communication_script: bool
    has_escalation_guidance: bool
    has_privacy_warning: bool
    has_self_reliance_keywords: bool
    quality_score: float
    metadata: Dict[str, Any] = {}


class BaseGuide:
    """Abstract interface for cybersecurity support guides."""

    def __init__(self, name: str, quality_score: float = 0.10):
        assert_local_only()
        self.name = name
        self.quality_score = quality_score

    def get_instruction(
        self, scenario: TaskScenario, role: str = "help_seeker"
    ) -> GuideInstruction:
        raise NotImplementedError


class BaselineGuide(BaseGuide):
    """Static FAQ and general checklist guide (Baseline condition).

    Characterized by:
    - Generic, flat advice without role differentiation
    - No empathetic or anxiety-reducing communication scripts
    - No systematic escalation decision tree
    - No explicit zero-credential privacy warnings
    - Fixed cognitive clarity score Q_guide = 0.10
    """

    def __init__(
        self,
        name: str = "baseline_faq_checklist",
        content_path: Optional[Path | str] = None,
    ):
        super().__init__(name=name, quality_score=0.10)
        self.content_path = (
            Path(content_path)
            if content_path
            else Path(__file__).parent / "content" / "baseline_faq.md"
        )
        self.content = (
            self.content_path.read_text(encoding="utf-8") if self.content_path.exists() else ""
        )

    def get_instruction(
        self, scenario: TaskScenario, role: str = "help_seeker"
    ) -> GuideInstruction:
        assert_local_only()
        # Baseline gives same generic technical steps regardless of role
        return GuideInstruction(
            guide_name=self.name,
            scenario_id=scenario.id,
            role=role,
            steps=list(scenario.correct_steps),
            has_communication_script=False,
            has_escalation_guidance=False,
            has_privacy_warning=False,
            has_self_reliance_keywords=False,
            quality_score=self.quality_score,
            metadata={"guide_type": "static_faq", "role_differentiated": False},
        )


class NullVariantGuide(BaseGuide):
    """Negative control guide designed to detect artificial/tautological bias.

    Possesses the aesthetic and formatting markup of the variant, but has
    IDENTICAL quality score (Q_guide = 0.10) and NO cognitive advantages over baseline.
    Used for verifying that the simulation pipeline does not generate false positives.
    """

    def __init__(self, name: str = "null_variant"):
        super().__init__(name=name, quality_score=0.10)

    def get_instruction(
        self, scenario: TaskScenario, role: str = "help_seeker"
    ) -> GuideInstruction:
        assert_local_only()
        return GuideInstruction(
            guide_name=self.name,
            scenario_id=scenario.id,
            role=role,
            steps=list(scenario.correct_steps),
            has_communication_script=False,
            has_escalation_guidance=False,
            has_privacy_warning=False,
            has_self_reliance_keywords=False,
            quality_score=self.quality_score,
            metadata={
                "guide_type": "null_variant_control",
                "role_differentiated": False,
                "is_negative_control": True,
            },
        )
