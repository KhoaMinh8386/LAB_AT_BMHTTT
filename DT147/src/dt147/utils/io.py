"""IO and hashing utilities."""

import hashlib
import json
from pathlib import Path
from typing import Any


def compute_file_sha256(filepath: Path | str) -> str:
    """Compute SHA-256 hash of a file."""
    path = Path(filepath)
    hasher = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


def save_json(data: Any, filepath: Path | str, indent: int = 2) -> None:
    """Save data to JSON file with UTF-8 encoding."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def load_json(filepath: Path | str) -> Any:
    """Load JSON file with UTF-8 encoding."""
    path = Path(filepath)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
