"""YAML configuration loading and validation utilities."""

from pathlib import Path
from typing import Any, Dict, Optional

import yaml


def load_yaml(filepath: Path | str) -> Dict[str, Any]:
    """Load and parse YAML configuration file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data or {}


def merge_configs(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Deep merge two configuration dictionaries."""
    merged = base.copy()
    for key, val in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(val, dict):
            merged[key] = merge_configs(merged[key], val)
        else:
            merged[key] = val
    return merged


def load_merged_config(
    config_path: Path | str, base_config_path: Optional[Path | str] = "configs/base.yaml"
) -> Dict[str, Any]:
    """Load configuration merged on top of base.yaml."""
    base = (
        load_yaml(base_config_path) if base_config_path and Path(base_config_path).exists() else {}
    )
    override = load_yaml(config_path)
    return merge_configs(base, override)
