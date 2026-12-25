"""Checksum verification against data/MANIFEST.json."""

import hashlib
import json
from pathlib import Path

from dt147.utils.guards import assert_local_only


def verify_external_checksum(
    file_path: str | Path,
    manifest_path: str | Path = "data/MANIFEST.json",
) -> str:
    """Verify SHA-256 checksum of an external dataset against MANIFEST.json.

    Raises:
        FileNotFoundError: If file or manifest is missing.
        ValueError: If file is not in manifest or checksum mismatches.
    """
    assert_local_only()
    fpath = Path(file_path)
    mpath = Path(manifest_path)

    if not fpath.exists():
        raise FileNotFoundError(f"External dataset not found: {fpath}")
    if not mpath.exists():
        raise FileNotFoundError(f"Manifest not found: {mpath}")

    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    norm_target = fpath.as_posix()

    expected_sha = None
    for entry in manifest.get("files", []):
        if Path(entry["path"]).as_posix() == norm_target:
            expected_sha = entry.get("sha256")
            break

    if expected_sha is None:
        raise ValueError(f"File {norm_target} not registered in {mpath}")

    actual_sha = hashlib.sha256(fpath.read_bytes()).hexdigest()
    if actual_sha != expected_sha:
        raise ValueError(
            f"Checksum mismatch for {norm_target}: expected {expected_sha}, got {actual_sha}"
        )
    return actual_sha
