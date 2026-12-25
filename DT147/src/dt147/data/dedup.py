"""Deduplication utilities: exact hash matching and near-duplicate Jaccard/MinHash detection."""

import hashlib
import re
from typing import Any, Dict, List, Set, Tuple


def tokenize(text: str) -> Set[str]:
    """Extract lowercased alphanumeric word tokens from string."""
    tokens = re.findall(r"\b\w+\b", text.lower())
    return set(tokens)


def jaccard_similarity(set_a: Set[str], set_b: Set[str]) -> float:
    """Calculate Jaccard similarity between two token sets."""
    if not set_a and not set_b:
        return 1.0
    if not set_a or not set_b:
        return 0.0
    intersection = len(set_a.intersection(set_b))
    union = len(set_a.union(set_b))
    return intersection / union if union > 0 else 0.0


def deduplicate_records(
    records: List[Dict[str, Any]],
    text_key: str = "text",
    similarity_threshold: float = 0.85,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Deduplicate list of dictionary records using exact hashing and near-duplicate Jaccard similarity.

    Args:
        records: List of dictionary records to deduplicate.
        text_key: Key inside each record containing text to compare.
        similarity_threshold: Jaccard similarity threshold above which records are deemed duplicates.

    Returns:
        Tuple of (cleaned_records, dedup_statistics_dict).
    """
    total_before = len(records)
    seen_hashes: Set[str] = set()
    exact_duplicates_removed = 0
    near_duplicates_removed = 0

    intermediate_records: List[Tuple[Dict[str, Any], Set[str]]] = []

    # 1. Exact hash deduplication
    for rec in records:
        content = str(rec.get(text_key, "")).strip().lower()
        content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
        if content_hash in seen_hashes:
            exact_duplicates_removed += 1
            continue
        seen_hashes.add(content_hash)
        tokens = tokenize(content)
        intermediate_records.append((rec, tokens))

    # 2. Near-duplicate deduplication via Jaccard
    unique_final: List[Dict[str, Any]] = []
    accepted_token_sets: List[Set[str]] = []

    for rec, tokens in intermediate_records:
        is_near_dup = False
        for accepted_tokens in accepted_token_sets:
            sim = jaccard_similarity(tokens, accepted_tokens)
            if sim >= similarity_threshold:
                is_near_dup = True
                near_duplicates_removed += 1
                break

        if not is_near_dup:
            unique_final.append(rec)
            accepted_token_sets.append(tokens)

    total_after = len(unique_final)
    stats = {
        "total_before": total_before,
        "exact_duplicates_removed": exact_duplicates_removed,
        "near_duplicates_removed": near_duplicates_removed,
        "total_removed": exact_duplicates_removed + near_duplicates_removed,
        "total_after": total_after,
        "retention_rate": round(total_after / total_before, 4) if total_before > 0 else 1.0,
    }

    return unique_final, stats
