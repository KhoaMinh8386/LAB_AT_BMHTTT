"""Data preparation, string cleaning, and question range expansion."""

import re
from typing import List


def expand_question_ranges(question_str: str) -> List[str]:
    """Expand question ranges like 'Q15-Q20' or 'Q1-Q6, Q13, Q17' into individual question IDs.

    Args:
        question_str: Comma-separated questions and question ranges.

    Returns:
        List of expanded question strings (e.g. ['Q1', 'Q2', ..., 'Q6', 'Q13', 'Q17']).

    Examples:
        >>> expand_question_ranges("Q15-Q20")
        ['Q15', 'Q16', 'Q17', 'Q18', 'Q19', 'Q20']
        >>> expand_question_ranges("Q7, Q10")
        ['Q7', 'Q10']
    """
    if not question_str or not isinstance(question_str, str):
        return []

    tokens = [t.strip().strip('"').strip("'") for t in question_str.split(",") if t.strip()]
    expanded: List[str] = []

    for token in tokens:
        # Match range pattern like Q1-Q6 or Q15–Q20 or 1-6
        range_match = re.match(r"^([A-Za-z]*)(\d+)\s*[-–]\s*([A-Za-z]*)(\d+)$", token)
        if range_match:
            prefix1, start_str, prefix2, end_str = range_match.groups()
            prefix = prefix1 or prefix2 or "Q"
            start_num = int(start_str)
            end_num = int(end_str)
            if start_num <= end_num:
                for num in range(start_num, end_num + 1):
                    expanded.append(f"{prefix}{num}")
            else:
                expanded.append(token)
        else:
            expanded.append(token)

    return expanded


def normalize_text(text: str) -> str:
    """Normalize whitespace and strip non-printable characters."""
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text)
    return text.strip()
