"""Group-based splitting by persona/participant ID to strictly prevent design-evaluation leakage."""

import random
from typing import Any, Dict, List, Set, Tuple


class DataLeakageError(ValueError):
    """Raised when group IDs overlap between design/train and evaluation/test splits."""

    pass


def group_split_by_id(
    data: List[Dict[str, Any]],
    group_key: str = "persona_id",
    test_ratio: float = 0.3,
    seed: int = 2026,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Perform group split on dataset by participant or persona ID.

    Ensures that all records belonging to a particular persona/participant ID remain
    strictly either in the design/training partition or in the evaluation partition.

    Args:
        data: List of record dictionaries.
        group_key: Key name representing group identity (e.g. 'persona_id').
        test_ratio: Proportion of groups assigned to test split.
        seed: Random seed for deterministic partition.

    Returns:
        Tuple of (train_records, test_records).
    """
    if not data:
        return [], []

    unique_ids: List[Any] = sorted(list({rec[group_key] for rec in data if group_key in rec}))
    if not unique_ids:
        raise KeyError(f"No records contain the specified group key: {group_key}")

    rng = random.Random(seed)
    shuffled_ids = unique_ids.copy()
    rng.shuffle(shuffled_ids)

    n_test = max(1, int(len(shuffled_ids) * test_ratio))
    test_id_set: Set[Any] = set(shuffled_ids[:n_test])
    train_id_set: Set[Any] = set(shuffled_ids[n_test:])

    train_data = [rec for rec in data if rec.get(group_key) in train_id_set]
    test_data = [rec for rec in data if rec.get(group_key) in test_id_set]

    # Verify no leakage immediately
    verify_no_leakage(train_data, test_data, group_key=group_key)

    return train_data, test_data


def verify_no_leakage(
    train_data: List[Dict[str, Any]],
    test_data: List[Dict[str, Any]],
    group_key: str = "persona_id",
) -> bool:
    """Verify that there is zero overlap in group IDs between train and test partitions.

    Args:
        train_data: List of training/design records.
        test_data: List of test/evaluation records.
        group_key: Group identifier key.

    Returns:
        True if zero overlap.

    Raises:
        DataLeakageError: If any overlapping IDs are detected.
    """
    train_ids = {rec[group_key] for rec in train_data if group_key in rec}
    test_ids = {rec[group_key] for rec in test_data if group_key in rec}

    overlap = train_ids.intersection(test_ids)
    if overlap:
        raise DataLeakageError(
            f"Train-Test Data Leakage Detected! Overlapping {group_key}s found: {sorted(list(overlap))}"
        )

    return True
