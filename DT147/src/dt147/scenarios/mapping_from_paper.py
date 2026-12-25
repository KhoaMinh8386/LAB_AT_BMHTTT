"""Mapping between paper survey questions, research questions, and scenario catalog."""

from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

from dt147.data.prepare import expand_question_ranges
from dt147.scenarios.catalog import SCENARIOS_CATALOG
from dt147.utils.guards import assert_local_only


def get_scenario_coverage_mapping(
    table4_path: Path | str = "data/raw/paper_tables/table4_survey_mapping.csv",
) -> List[Dict[str, Any]]:
    """Build item-level mapping between survey questions, research questions, and scenarios."""
    assert_local_only()
    t4_df = pd.read_csv(table4_path)

    mapping_records: List[Dict[str, Any]] = []

    for _, row in t4_df.iterrows():
        section = row["section"]
        raw_questions = row["questions"]
        rq_printed = row["rq_as_printed"]
        rq_results = row["rq_as_used_in_results"]

        expanded_qs = expand_question_ranges(raw_questions)
        for q in expanded_qs:
            # Check if this question is directly matched to a scenario
            matched_scenarios = [
                s.id
                for s in SCENARIOS_CATALOG
                if s.question_code == q or s.question_code.startswith(q)
            ]

            mapping_records.append(
                {
                    "question_id": q,
                    "section": section,
                    "rq_as_printed": rq_printed,
                    "rq_as_used_in_results": rq_results,
                    "has_scenario": len(matched_scenarios) > 0,
                    "scenario_ids": ";".join(matched_scenarios) if matched_scenarios else "NONE",
                }
            )

    return mapping_records


def generate_scenario_coverage_report(
    output_path: Path | str = "reports/tables/scenario_coverage_vs_table4.csv",
    table4_path: Path | str = "data/raw/paper_tables/table4_survey_mapping.csv",
) -> pd.DataFrame:
    """Generate and export scenario coverage report vs Table 4 structure."""
    assert_local_only()
    records = get_scenario_coverage_mapping(table4_path)
    df = pd.DataFrame(records)

    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_file, index=False, encoding="utf-8")
    return df


def validate_rq1_scenario_coverage() -> bool:
    """Validate that every subgroup of RQ1 (Q7 events, Q8 hygiene, Q9 data) has at least 1 scenario.

    Raises:
        ValueError: If any RQ1 subcategory has zero coverage in SCENARIOS_CATALOG.
    """
    assert_local_only()
    q_codes = {s.question_code[:2] for s in SCENARIOS_CATALOG}

    required_groups = {"Q7", "Q8", "Q9"}
    missing = required_groups - q_codes
    if missing:
        raise ValueError(
            f"Scenario coverage validation failed! Missing RQ1 question groups in catalog: {sorted(list(missing))}"
        )

    return True
