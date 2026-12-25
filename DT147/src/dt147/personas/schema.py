"""Pydantic schema definitions for synthetic personas calibrated to paper demographics."""

from typing import List, Literal, Optional

from pydantic import BaseModel, Field, model_validator

AgeBand = Literal["18-24", "18-34", "25-34", "35-44", "45-54", "55-64", "65-74", "75+"]
Gender = Literal["male", "female", "other", "prefer not to disclose"]
Education = Literal[
    "primary school 9 yrs",
    "grammar school",
    "vocational education",
    "higher education",
    "prefer not to disclose",
]
Employment = Literal[
    "employed",
    "unemployed",
    "retired",
    "pupil or student",
    "housewife/husband",
    "recruit",
]
InternetHours = Literal["up to 10h", "11-20h", "21-40h", "41+h"]
YesNo = Literal["yes", "no"]
SupportSufficient = Literal["yes", "maybe", "no"]
PersonaRole = Literal["supporter", "help_seeker"]


class Persona(BaseModel):
    """Calibrated synthetic persona representation of an informal security support participant."""

    id: str
    age_band: AgeBand
    gender: Gender
    education: Education
    employment: Employment
    hours_work_school: InternetHours
    hours_other: InternetHours

    has_caregiver: YesNo
    support_sufficient: Optional[SupportSufficient] = None
    need_caregiver: Optional[YesNo] = None

    role: PersonaRole
    digital_skill: int = Field(ge=1, le=5, description="Digital proficiency rating on 1-5 scale")
    security_anxiety: float = Field(ge=0.0, le=1.0, description="Self-reported security anxiety")
    trust_in_supporter: float = Field(ge=0.0, le=1.0, description="Trust in helper or guide")
    supporter_relationship: str = Field(default="family", description="Relationship with caregiver")

    language: str = Field(default="et", description="Language code (et, vi, en)")
    accessibility_needs: List[str] = Field(default_factory=list)
    is_oversampled: bool = Field(default=False, description="Flag for rare demographic groups")

    data_origin: Literal["synthetic"] = "synthetic"
    calibration_source: str = "Sein2026_Table5_marginals"

    @model_validator(mode="after")
    def validate_branching_logic(self) -> "Persona":
        """Enforce strict branching logic for caregiver sufficiency and need."""
        if self.has_caregiver == "yes":
            if self.support_sufficient is None:
                raise ValueError(
                    "Persona with has_caregiver='yes' must specify 'support_sufficient'"
                )
            if self.need_caregiver is not None:
                raise ValueError("Persona with has_caregiver='yes' cannot have 'need_caregiver'")
        elif self.has_caregiver == "no":
            if self.need_caregiver is None:
                raise ValueError("Persona with has_caregiver='no' must specify 'need_caregiver'")
            if self.support_sufficient is not None:
                raise ValueError("Persona with has_caregiver='no' cannot have 'support_sufficient'")

        return self
