"""Loader and adult-only filter for CyberSafe dataset (sensitivity_only)."""

from pathlib import Path
import pandas as pd

from dt147.external.manifest_check import verify_external_checksum
from dt147.utils.guards import assert_local_only


def load_cybersafe(
    csv_path: str | Path = "data/raw/external/cybersafe/CyberSafe_Cleaned_Dataset.csv",
    manifest_path: str | Path = "data/MANIFEST.json",
    verify_checksum: bool = True,
    exclude_minors: bool = True,
) -> tuple[pd.DataFrame, dict]:
    """Load CyberSafe dataset and optionally exclude respondents Below 18.

    Returns:
        Tuple of (filtered DataFrame, metadata dict with ethics/exclusion counts).
    """
    assert_local_only()
    fpath = Path(csv_path)
    if verify_checksum:
        verify_external_checksum(fpath, manifest_path=manifest_path)

    df = pd.read_csv(fpath)
    age_col = "Q1. What is your age group?"
    if age_col not in df.columns:
        raise ValueError(f"CyberSafe dataset missing expected column: {age_col}")

    total_n = len(df)
    minors_mask = df[age_col].astype(str).str.strip() == "Below 18"
    n_minors = int(minors_mask.sum())

    if exclude_minors:
        df = df[~minors_mask].copy().reset_index(drop=True)

    meta = {
        "total_n": total_n,
        "excluded_below_18": n_minors if exclude_minors else 0,
        "retained_n": len(df),
        "quality": "suspect",
        "role": "sensitivity_only",
    }
    return df, meta
