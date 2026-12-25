"""Loader and psychometric scoring for University of Southampton PMT dataset."""

from pathlib import Path
import numpy as np
import pandas as pd

from dt147.external.manifest_check import verify_external_checksum
from dt147.utils.guards import assert_local_only

LIKERT_LOOKUP = {
    "strongly agree": 6,
    "agree": 5,
    "somewhat agree": 4,
    "somewhat disagree": 3,
    "disagree": 2,
    "strongly disagree": 1,
}

REVERSE_ITEMS = ["Q9_4", "Q9_7", "Q10_1", "Q10_7", "Q11_3", "Q11_8"]

SUBSCALES = {
    "SUS": ["Q9_1", "Q9_2", "Q9_3", "Q9_4"],
    "SEV": ["Q9_5", "Q9_6", "Q9_7", "Q9_8"],
    "SE": ["Q11_1", "Q11_2", "Q11_3"],
    "INT": ["Q11_4", "Q11_5", "Q11_6", "Q11_7", "Q11_8"],
}

REQUIRED_COLS = (
    [f"Q9_{i}" for i in range(1, 9)]
    + [f"Q10_{i}" for i in range(1, 9)]
    + [f"Q11_{i}" for i in range(1, 9)]
    + ["Q12", "Q13", "Q14", "Finished"]
)


def compute_cronbach_alpha(df_items: pd.DataFrame) -> float:
    """Compute Cronbach's alpha for a DataFrame of numeric item columns."""
    clean = df_items.dropna()
    k = clean.shape[1]
    if k < 2 or len(clean) < 2:
        return float("nan")
    item_vars = clean.var(axis=0, ddof=1)
    total_var = clean.sum(axis=1).var(ddof=1)
    if total_var == 0:
        return float("nan")
    return float((k / (k - 1)) * (1.0 - item_vars.sum() / total_var))


def _map_likert(val: object) -> float:
    if pd.isna(val):
        return float("nan")
    if isinstance(val, (int, float)) and 1 <= val <= 6:
        return float(val)
    key = str(val).strip().lower()
    return float(LIKERT_LOOKUP.get(key, np.nan))


def load_southampton(
    xlsx_path: str | Path = "data/raw/external/southampton_pmt/Private_Citizen_Perceptions_of_Cybersecurity.xlsx",
    manifest_path: str | Path = "data/MANIFEST.json",
    verify_checksum: bool = True,
) -> pd.DataFrame:
    """Load, validate, reverse-score, and compute PMT subscales for Southampton dataset."""
    assert_local_only()
    fpath = Path(xlsx_path)
    if verify_checksum:
        verify_external_checksum(fpath, manifest_path=manifest_path)

    df = pd.read_excel(fpath, sheet_name="Raw Data", skiprows=[1])
    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Southampton dataset missing required columns: {missing}")

    # Drop trailing empty rows (keep Finished == True)
    df = df[df["Finished"].notna()].copy().reset_index(drop=True)
    if len(df) != 800:
        raise ValueError(f"Expected 800 finished respondents, got {len(df)}")

    # Map Likert items to 1..6
    pmt_cols = [f"Q9_{i}" for i in range(1, 9)] + [f"Q10_{i}" for i in range(1, 9)] + [f"Q11_{i}" for i in range(1, 9)]
    for col in pmt_cols:
        df[col] = df[col].map(_map_likert)

    # Reverse-score shaded items
    for col in REVERSE_ITEMS:
        df[col] = 7.0 - df[col]

    # Compute subscales
    for name, cols in SUBSCALES.items():
        df[name] = df[cols].mean(axis=1)

    return df
