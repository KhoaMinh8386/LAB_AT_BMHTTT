"""Data manifest generation, checksum tracking, and provenance metadata."""

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd

from dt147.data.schema import ManifestFile, ManifestItem
from dt147.utils.guards import assert_local_only
from dt147.utils.io import compute_file_sha256, save_json

DEFAULT_DATA_ORIGINS: Dict[str, str] = {
    "data/raw/paper_tables/table4_survey_mapping.csv": "paper_aggregate",
    "data/raw/paper_tables/table5_demographics.csv": "paper_aggregate",
    "data/raw/paper_tables/table6_needs.csv": "paper_aggregate",
    "data/processed/table5_validation.csv": "paper_aggregate",
}

DEFAULT_SOURCES: Dict[str, str] = {
    "data/raw/paper_tables/table4_survey_mapping.csv": "Sein et al. (2026), Table 4, DOI: 10.1093/cybsec/tyag006",
    "data/raw/paper_tables/table5_demographics.csv": "Sein et al. (2026), Table 5, DOI: 10.1093/cybsec/tyag006",
    "data/raw/paper_tables/table6_needs.csv": "Sein et al. (2026), Table 6, DOI: 10.1093/cybsec/tyag006",
    "data/processed/table5_validation.csv": "Derived from Table 5 verification script",
}

DEFAULT_SCHEMAS: Dict[str, str] = {
    "data/raw/paper_tables/table4_survey_mapping.csv": "Table4Row",
    "data/raw/paper_tables/table5_demographics.csv": "Table5Row",
    "data/raw/paper_tables/table6_needs.csv": "Table6Row",
    "data/processed/table5_validation.csv": "Table5ValidationRow",
}


def build_manifest(manifest_path: Path | str = "data/MANIFEST.json") -> Dict[str, Any]:
    """Scan data directories and build complete MANIFEST.json metadata with checksums.

    Returns:
        Dictionary representation of ManifestFile.
    """
    assert_local_only()
    base_dirs = [
        Path("data/raw/paper_tables"),
        Path("data/processed"),
        Path("data/synthetic"),
    ]

    items: List[ManifestItem] = []

    for b_dir in base_dirs:
        if not b_dir.exists():
            continue
        for fpath in b_dir.rglob("*.csv"):
            rel_path = fpath.as_posix()
            sha256 = compute_file_sha256(fpath)

            try:
                df = pd.read_csv(fpath)
                row_count = len(df)
            except Exception:
                with open(fpath, "r", encoding="utf-8") as f:
                    row_count = max(0, len(f.readlines()) - 1)

            origin = DEFAULT_DATA_ORIGINS.get(
                rel_path,
                "synthetic" if "synthetic" in rel_path else "paper_aggregate",
            )
            source = DEFAULT_SOURCES.get(
                rel_path,
                "DT147 Synthetic Generator" if origin == "synthetic" else "Sein et al. (2026)",
            )
            schema = DEFAULT_SCHEMAS.get(rel_path, "DynamicCSV")

            items.append(
                ManifestItem(
                    path=rel_path,
                    source=source,
                    license="CC BY 4.0",
                    retrieved_at="2026-10-25T23:30:00Z",
                    method="manual_extraction_and_script_generation",
                    sha256=sha256,
                    schema_name=schema,
                    row_count=row_count,
                    data_origin=origin,  # type: ignore
                )
            )

    manifest = ManifestFile(
        version="1.0.0",
        project="dt147-informal-support",
        generated_at=datetime.now(timezone.utc).isoformat(),
        files=items,
    )

    manifest_dict = manifest.model_dump()
    save_json(manifest_dict, manifest_path)
    return manifest_dict
