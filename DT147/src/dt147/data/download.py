"""Data download and integrity verification for public guidelines and paper materials."""

from pathlib import Path
from typing import Any, Dict, List

from dt147.utils.guards import assert_local_only
from dt147.utils.io import compute_file_sha256, save_json

# Registry of public guideline reference documents and paper tables
DOCUMENT_REGISTRY: List[Dict[str, Any]] = [
    {
        "id": "table4_mapping",
        "path": "data/raw/paper_tables/table4_survey_mapping.csv",
        "source": "Sein et al. (2026), Table 4, DOI: 10.1093/cybsec/tyag006",
        "license": "CC BY 4.0",
        "data_origin": "paper_aggregate",
        "schema_name": "Table4Row",
    },
    {
        "id": "table5_demographics",
        "path": "data/raw/paper_tables/table5_demographics.csv",
        "source": "Sein et al. (2026), Table 5, DOI: 10.1093/cybsec/tyag006",
        "license": "CC BY 4.0",
        "data_origin": "paper_aggregate",
        "schema_name": "Table5Row",
    },
    {
        "id": "table6_needs",
        "path": "data/raw/paper_tables/table6_needs.csv",
        "source": "Sein et al. (2026), Table 6, DOI: 10.1093/cybsec/tyag006",
        "license": "CC BY 4.0",
        "data_origin": "paper_aggregate",
        "schema_name": "Table6Row",
    },
]


def verify_and_prepare_downloads() -> Dict[str, Any]:
    """Verify registry of documents, compute SHA-256 hashes, and confirm local availability."""
    assert_local_only()
    verified: List[Dict[str, Any]] = []

    for item in DOCUMENT_REGISTRY:
        file_path = Path(item["path"])
        if not file_path.exists():
            raise FileNotFoundError(f"Registered document missing: {file_path}")

        sha256 = compute_file_sha256(file_path)
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line for line in f if line.strip()]
            row_count = max(0, len(lines) - 1)  # Subtract header

        record = {
            **item,
            "sha256": sha256,
            "row_count": row_count,
            "verified": True,
        }
        verified.append(record)

    output_summary = {
        "status": "success",
        "total_files": len(verified),
        "files": verified,
    }

    save_json(output_summary, "data/interim/download_verification.json")
    return output_summary
