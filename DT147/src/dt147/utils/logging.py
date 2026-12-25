"""Structured JSONL logging with run tracking, git SHA, and config hashing."""

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional


def get_git_sha() -> str:
    """Retrieve current Git commit SHA."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except Exception:
        return "unknown_or_uncommitted"


def compute_config_hash(config_data: Any) -> str:
    """Compute SHA-256 hash of configuration object (dict or serialized string)."""
    if isinstance(config_data, dict):
        serialized = json.dumps(config_data, sort_keys=True)
    elif isinstance(config_data, str):
        serialized = config_data
    else:
        serialized = str(config_data)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:16]


class JsonlLogger:
    """Structured JSON Lines logger for reproducible experiment runs."""

    def __init__(
        self,
        run_id: str,
        log_path: Path | str,
        config: Optional[Dict[str, Any]] = None,
        git_sha: Optional[str] = None,
    ):
        self.run_id = run_id
        self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self.git_sha = git_sha or get_git_sha()
        self.config_hash = compute_config_hash(config or {})

    def log(
        self,
        event: str,
        level: str = "INFO",
        data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Record a structured log entry into the JSONL file."""
        entry: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "run_id": self.run_id,
            "git_sha": self.git_sha,
            "config_hash": self.config_hash,
            "level": level.upper(),
            "event": event,
            "data": data or {},
        }
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def info(self, event: str, **kwargs: Any) -> Dict[str, Any]:
        """Convenience method for INFO level."""
        return self.log(event=event, level="INFO", data=kwargs)

    def warning(self, event: str, **kwargs: Any) -> Dict[str, Any]:
        """Convenience method for WARNING level."""
        return self.log(event=event, level="WARNING", data=kwargs)

    def error(self, event: str, **kwargs: Any) -> Dict[str, Any]:
        """Convenience method for ERROR level."""
        return self.log(event=event, level="ERROR", data=kwargs)
