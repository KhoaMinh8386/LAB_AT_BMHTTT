"""Timing utilities for profiling task and experiment durations."""

import json
import time
from pathlib import Path
from typing import Any, Dict


class Timer:
    """Context manager and tracker for elapsed execution time."""

    def __init__(self, name: str = "operation"):
        self.name = name
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        self.elapsed_sec: float = 0.0

    def __enter__(self) -> "Timer":
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        self.end_time = time.perf_counter()
        self.elapsed_sec = self.end_time - self.start_time

    @property
    def elapsed_seconds(self) -> float:
        """Alias for elapsed_sec."""
        return self.elapsed_sec

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "elapsed_sec": round(self.elapsed_sec, 4),
            "start_time": self.start_time,
            "end_time": self.end_time,
        }


def save_timing(timing_data: Dict[str, Any], output_path: Path | str) -> None:
    """Save execution timing records into timing.json."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(timing_data, f, indent=2, ensure_ascii=False)
