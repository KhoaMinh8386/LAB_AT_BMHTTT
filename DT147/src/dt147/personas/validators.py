"""Validation utilities for synthetic persona consistency, uniqueness, and PII prevention."""

import re
from typing import Any, Dict, List, Set

import pandas as pd

from dt147.personas.schema import Persona
from dt147.utils.guards import assert_local_only

PII_PATTERNS = [
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),  # Email
    re.compile(r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),  # Phone
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),  # SSN
    re.compile(r"\b(?:\d{4}[-\s]?){3}\d{4}\b"),  # Credit card
]


class PIIFoundError(ValueError):
    """Raised when personally identifiable information (PII) is detected in synthetic personas."""

    pass


def assert_no_pii(text: str) -> None:
    """Verify that a string contains no email, phone, SSN, or financial numbers."""
    if not text:
        return
    for pattern in PII_PATTERNS:
        if pattern.search(text):
            raise PIIFoundError(f"PII pattern matched in synthetic text: {text}")


def validate_persona_batch(personas: List[Persona]) -> Dict[str, Any]:
    """Validate a batch of synthetic personas for ID uniqueness, schema compliance, and PII safety.

    Args:
        personas: List of Persona objects.

    Returns:
        Summary dict of batch validation.
    """
    assert_local_only()
    if not personas:
        return {"status": "empty", "count": 0}

    seen_ids: Set[str] = set()
    roles_count: Dict[str, int] = {}

    for p in personas:
        # 1. Uniqueness check
        if p.id in seen_ids:
            raise ValueError(f"Duplicate persona ID detected: {p.id}")
        seen_ids.add(p.id)

        # 2. PII scan across text fields
        assert_no_pii(p.id)
        assert_no_pii(p.supporter_relationship)
        for acc in p.accessibility_needs:
            assert_no_pii(acc)

        # 3. Role tracking
        roles_count[p.role] = roles_count.get(p.role, 0) + 1

    return {
        "status": "valid",
        "total_personas": len(personas),
        "unique_ids": len(seen_ids),
        "roles": roles_count,
        "pii_scanned": True,
    }


def compute_marginal_deviations(
    personas: List[Persona],
    table5_path: str = "data/raw/paper_tables/table5_demographics.csv",
    age_normalized: bool = True,
) -> Dict[str, float]:
    """Calculate maximum absolute percentage point deviation between personas and Table 5 marginals.

    Args:
        personas: List of Persona objects.
        table5_path: Path to Table 5 CSV.
        age_normalized: Whether to compare age against '18-24'.

    Returns:
        Dictionary mapping variable names to their maximum absolute divergence in percentage points.
    """
    assert_local_only()
    if not personas:
        return {}

    t5_df = pd.read_csv(table5_path)
    total_personas = len(personas)

    # Convert personas to DataFrame
    p_data: List[Dict[str, Any]] = []
    for p in personas:
        p_data.append(
            {
                "age": p.age_band,
                "gender": p.gender,
                "education": p.education,
                "socioeconomic": p.employment,
                "hours_work_school": p.hours_work_school,
                "hours_other": p.hours_other,
                "has_caregiver": p.has_caregiver,
                "support_sufficient": p.support_sufficient,
                "need_caregiver": p.need_caregiver,
            }
        )
    pdf = pd.DataFrame(p_data)

    max_deviations: Dict[str, float] = {}

    for var, group in t5_df.groupby("variable"):
        var_col = "socioeconomic" if var == "socioeconomic" else var
        if var_col not in pdf.columns:
            continue

        var_pdf = pdf[pdf[var_col].notna()]
        sub_total = (
            len(var_pdf) if var in ["support_sufficient", "need_caregiver"] else total_personas
        )
        if sub_total == 0:
            continue

        max_dev = 0.0
        for _, row in group.iterrows():
            cat = str(row["category_as_printed"])
            if age_normalized and var == "age" and cat == "18-34":
                cat = "18-24"

            expected_pct = float(row["percent_as_printed"])
            actual_count = (var_pdf[var_col] == cat).sum()
            actual_pct = (actual_count / sub_total) * 100.0

            diff = abs(actual_pct - expected_pct)
            if diff > max_dev:
                max_dev = diff

        max_deviations[var] = round(max_dev, 2)

    return max_deviations
