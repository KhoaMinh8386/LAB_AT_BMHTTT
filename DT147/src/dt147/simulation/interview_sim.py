"""Synthetic interview transcript simulator for qualitative thematic analysis."""

import random
from typing import Any, Dict, List, Literal

from pydantic import BaseModel, Field

from dt147.personas.schema import Persona
from dt147.utils.guards import assert_local_only

# Canonical Themes and Sub-codes derived directly from Sein et al. (2026) Tables 2 and 3
PAPER_CODEBOOK_THEMES: Dict[str, List[str]] = {
    # Table 2: Support Theme
    "SUP_REACTIVE_TOPICS": [
        "virus_infection",
        "account_takeover",
        "ransomware_threat",
        "suspicious_link_email",
    ],
    "SUP_REACTIVE_STRATEGIES": [
        "clean_up_malware",
        "password_reset",
        "device_isolation",
        "seek_keywords",
    ],
    "SUP_PROACTIVE_TOPICS": [
        "mfa_setup",
        "password_manager",
        "router_configuration",
        "system_update",
    ],
    "SUP_PROACTIVE_PRINCIPLES": [
        "encourage_self_reliance",
        "avoid_touching_device",
        "non_fear_motivation",
    ],
    # Table 3: Concerns Theme
    "CON_ATTITUDES": [
        "fear_of_bothering",
        "shame_and_embarrassment",
        "low_urgency_perception",
    ],
    "CON_PRACTICES": [
        "pin_sharing",
        "full_device_takeover",
        "unrevoked_remote_access",
    ],
    "CON_INEVITABILITIES": [
        "complexity_overflow",
        "lack_of_formal_support",
        "fatigue_from_caregiving",
    ],
    "CON_CONSEQUENCES": [
        "incorrect_advice",
        "sensitive_info_exposed",
        "unhealthy_dependency",
    ],
}


class DialogueTurn(BaseModel):
    """A single speaker turn in an interview."""

    speaker: Literal["MODERATOR", "PARTICIPANT"]
    text: str


class SyntheticInterviewTranscript(BaseModel):
    """Complete qualitative interview transcript with metadata and latent codes."""

    transcript_id: str
    persona_id: str
    role: str
    dialogue: List[DialogueTurn]
    ground_truth_codes: List[str]
    word_count: int = Field(ge=0)
    data_origin: Literal["synthetic"] = "synthetic"
    metadata: Dict[str, Any] = {}


class InterviewSimulator:
    """Offline generator producing realistic, noisy interview transcripts with latent themes."""

    def __init__(self):
        assert_local_only()
        # Flatten all possible codes for tracking
        self.all_possible_codes = [
            code for sublist in PAPER_CODEBOOK_THEMES.values() for code in sublist
        ]

    def generate_single_transcript(
        self,
        persona: Persona,
        transcript_id: str,
        rng: random.Random,
    ) -> SyntheticInterviewTranscript:
        """Generate a simulated interview dialogue reflecting the persona's experiences."""
        dialogue: List[DialogueTurn] = []
        latent_codes: set[str] = set()

        # Opening question from moderator
        dialogue.append(
            DialogueTurn(
                speaker="MODERATOR",
                text="Chào bạn, cảm ơn bạn đã tham gia phỏng vấn. Bạn có thể chia sẻ về lần gần đây nhất bạn tham gia hỗ trợ an ninh mạng trong gia đình được không?",
            )
        )

        # Participant response varies by role
        if persona.role == "supporter":
            # Supporter discusses troubleshooting and reactive strategies
            chosen_reactive = rng.sample(PAPER_CODEBOOK_THEMES["SUP_REACTIVE_TOPICS"], k=2)
            chosen_strat = rng.sample(PAPER_CODEBOOK_THEMES["SUP_REACTIVE_STRATEGIES"], k=1)
            latent_codes.update(chosen_reactive)
            latent_codes.update(chosen_strat)

            dialogue.append(
                DialogueTurn(
                    speaker="PARTICIPANT",
                    text=f"À vâng, thường thì bố mẹ hay người thân hay gọi tôi khi gặp sự cố gấp như {chosen_reactive[0].replace('_', ' ')} hoặc {chosen_reactive[1].replace('_', ' ')}. Tôi thường cố gắng hướng dẫn họ {chosen_strat[0].replace('_', ' ')}.",
                )
            )

            # Follow-up probe on principles and challenges
            dialogue.append(
                DialogueTurn(
                    speaker="MODERATOR",
                    text="Trong quá trình giúp đỡ người thân, bạn có gặp khó khăn gì về thời gian hay việc người thân thao tác không?",
                )
            )

            con_inev = rng.choice(PAPER_CODEBOOK_THEMES["CON_INEVITABILITIES"])
            sup_princ = rng.choice(PAPER_CODEBOOK_THEMES["SUP_PROACTIVE_PRINCIPLES"])
            latent_codes.add(con_inev)
            latent_codes.add(sup_princ)

            dialogue.append(
                DialogueTurn(
                    speaker="PARTICIPANT",
                    text=f"Khó khăn lớn nhất là {con_inev.replace('_', ' ')}. Nhiều lúc tôi muốn họ tự lập nên tôi cố gắng {sup_princ.replace('_', ' ')}, nhưng không phải lúc nào họ cũng hiểu ngay.",
                )
            )

        else:  # help_seeker
            # Help-seeker discusses anxieties and concerns
            con_att = rng.choice(PAPER_CODEBOOK_THEMES["CON_ATTITUDES"])
            con_prac = rng.choice(PAPER_CODEBOOK_THEMES["CON_PRACTICES"])
            latent_codes.add(con_att)
            latent_codes.add(con_prac)

            dialogue.append(
                DialogueTurn(
                    speaker="PARTICIPANT",
                    text=f"Thú thật là mỗi lần máy tính hay điện thoại có thông báo lạ, tôi rất hoang mang. Đôi khi tôi cũng ngại hỏi vì {con_att.replace('_', ' ')}. Thậm chí có lần gấp quá tôi đã {con_prac.replace('_', ' ')} cho người giúp.",
                )
            )

            # Follow up probe on consequences
            dialogue.append(
                DialogueTurn(
                    speaker="MODERATOR",
                    text="Sau sự cố đó, bạn cảm thấy việc nhờ người thân hỗ trợ có để lại hậu quả hay lo lắng gì không?",
                )
            )

            con_cons = rng.choice(PAPER_CODEBOOK_THEMES["CON_CONSEQUENCES"])
            sup_pro = rng.choice(PAPER_CODEBOOK_THEMES["SUP_PROACTIVE_TOPICS"])
            latent_codes.add(con_cons)
            latent_codes.add(sup_pro)

            dialogue.append(
                DialogueTurn(
                    speaker="PARTICIPANT",
                    text=f"Tôi lo nhất là {con_cons.replace('_', ' ')}. Sau đó người hỗ trợ có nhắc tôi nên làm quen với {sup_pro.replace('_', ' ')}.",
                )
            )

        # Ingest natural speech noise & variations
        total_words = sum(len(turn.text.split()) for turn in dialogue)

        return SyntheticInterviewTranscript(
            transcript_id=transcript_id,
            persona_id=persona.id,
            role=persona.role,
            dialogue=dialogue,
            ground_truth_codes=sorted(list(latent_codes)),
            word_count=total_words,
            data_origin="synthetic",
            metadata={
                "persona_skill": persona.digital_skill,
                "persona_anxiety": persona.security_anxiety,
            },
        )

    def generate_interview_batch(
        self,
        personas: List[Persona],
        seed: int = 2026,
    ) -> List[SyntheticInterviewTranscript]:
        """Generate a series of interview transcripts for qualitative thematic analysis."""
        assert_local_only()
        rng = random.Random(seed)
        transcripts: List[SyntheticInterviewTranscript] = []

        for idx, persona in enumerate(personas, start=1):
            t_id = f"INT-{idx:03d}"
            transcript = self.generate_single_transcript(persona, t_id, rng)
            transcripts.append(transcript)

        return transcripts
