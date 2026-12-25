"""Role-Aware Support Guide with modular ablation capabilities."""

from pathlib import Path
from typing import List, Optional

from dt147.guides.baseline import BaseGuide, GuideInstruction
from dt147.scenarios.catalog import TaskScenario
from dt147.utils.guards import assert_local_only


class RoleAwareGuide(BaseGuide):
    """Interactive, role-differentiated cybersecurity support guide (Extension variant).

    Grounds its features in Sein et al. (2026) empirical findings:
    - Role-differentiated paths for Supporter (Caregiver) and Help-Seeker
    - Non-judgmental communication scripts to eliminate the ~33% avoidance barrier (Q20)
    - Strict Zero-Credential Sharing protocol addressing the 18.61% PIN leakage (Q22d)
    - Hands-off principle & self-reliance keyword prompts (Table 2)
    - Systematic escalation decision tree for critical emergencies
    - Post-support reverification & remote exit checklists
    """

    def __init__(
        self,
        name: str = "role_aware_support_guide",
        content_path: Optional[Path | str] = None,
        has_communication_scripts: bool = True,
        has_escalation_decision_tree: bool = True,
        has_privacy_verification_protocol: bool = True,
        has_self_reliance_keywords: bool = True,
        has_reverification_step: bool = True,
    ):
        assert_local_only()
        self.has_communication_scripts = has_communication_scripts
        self.has_escalation_decision_tree = has_escalation_decision_tree
        self.has_privacy_verification_protocol = has_privacy_verification_protocol
        self.has_self_reliance_keywords = has_self_reliance_keywords
        self.has_reverification_step = has_reverification_step

        # Calculate modular quality score for ablation studies
        # Baseline = 0.10. Each active module adds 0.05. Fully loaded = 0.35.
        modules_active = sum(
            [
                has_communication_scripts,
                has_escalation_decision_tree,
                has_privacy_verification_protocol,
                has_self_reliance_keywords,
                has_reverification_step,
            ]
        )
        quality_score = round(0.10 + modules_active * 0.05, 3)
        super().__init__(name=name, quality_score=quality_score)

        self.content_path = (
            Path(content_path)
            if content_path
            else Path(__file__).parent / "content" / "variant_role_aware.md"
        )
        self.content = (
            self.content_path.read_text(encoding="utf-8") if self.content_path.exists() else ""
        )

    def get_instruction(
        self, scenario: TaskScenario, role: str = "help_seeker"
    ) -> GuideInstruction:
        """Construct role-tailored instruction packet with ablation filtering."""
        assert_local_only()
        steps: List[str] = []

        # 1. Opening script for anxiety reduction
        if self.has_communication_scripts:
            if role == "help_seeker":
                steps.append(
                    "[SCRIPT] Inform supporter calmly: 'I noticed an issue and need your guidance.'"
                )
            else:
                steps.append(
                    "[SCRIPT] Reassure seeker: 'Security issues happen to everyone; we will handle this step by step.'"
                )

        # 2. Privacy and credential warning
        if self.has_privacy_verification_protocol:
            steps.append(
                "[PRIVACY PROTOCOL] Strict Zero-Credential Rule: Never disclose or request PINs/passwords."
            )

        # 3. Core scenario procedural steps
        for step in scenario.correct_steps:
            if role == "supporter":
                steps.append(f"[COACHING] Guide seeker to execute: {step}")
            else:
                steps.append(f"[ACTION] Execute directly on your device: {step}")

        # 4. Escalation check
        if self.has_escalation_decision_tree and scenario.risk_level in ["critical", "high"]:
            steps.append(
                f"[ESCALATION TREE] Risk Level is {scenario.risk_level.upper()}: If unauthorized financial transactions or ransomware extortion are detected, escalate immediately to bank/CERT-EE."
            )

        # 5. Self-reliance keywords
        if self.has_self_reliance_keywords and role == "supporter":
            steps.append(
                f"[SELF-RELIANCE] Provide search keywords for {scenario.name} so seeker can learn independently."
            )

        # 6. Reverification & Clean Exit
        if self.has_reverification_step:
            steps.append(
                "[VERIFICATION] Confirm session closure, disconnect remote desktop tools, and test account access."
            )

        return GuideInstruction(
            guide_name=self.name,
            scenario_id=scenario.id,
            role=role,
            steps=steps,
            has_communication_script=self.has_communication_scripts,
            has_escalation_guidance=self.has_escalation_decision_tree,
            has_privacy_warning=self.has_privacy_verification_protocol,
            has_self_reliance_keywords=self.has_self_reliance_keywords,
            quality_score=self.quality_score,
            metadata={
                "guide_type": "role_aware_interactive",
                "role_differentiated": True,
                "active_modules": {
                    "communication_scripts": self.has_communication_scripts,
                    "escalation_tree": self.has_escalation_decision_tree,
                    "privacy_protocol": self.has_privacy_verification_protocol,
                    "self_reliance": self.has_self_reliance_keywords,
                    "reverification": self.has_reverification_step,
                },
            },
        )
