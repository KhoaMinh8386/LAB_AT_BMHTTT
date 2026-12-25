"""Hardware and environment capture for reproducible execution."""

import json
import platform
import sys
from importlib import metadata
from pathlib import Path
from typing import Any, Dict

import psutil


def get_environment_info() -> Dict[str, Any]:
    """Collect system specifications, OS, Python runtime, and package versions."""
    mem = psutil.virtual_memory()

    # Gather package versions for core libraries
    packages_to_check = [
        "dt147",
        "pandas",
        "numpy",
        "scipy",
        "statsmodels",
        "scikit-learn",
        "pydantic",
        "typer",
        "pyyaml",
        "matplotlib",
        "seaborn",
        "psutil",
        "pyarrow",
        "pytest",
        "hypothesis",
        "ruff",
        "black",
        "detect-secrets",
    ]

    installed_packages: Dict[str, str] = {}
    for pkg in packages_to_check:
        try:
            installed_packages[pkg] = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            installed_packages[pkg] = "not_installed"

    return {
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
        },
        "python": {
            "version": sys.version,
            "version_info": list(sys.version_info[:3]),
            "executable": sys.executable,
        },
        "hardware": {
            "cpu_count_physical": psutil.cpu_count(logical=False),
            "cpu_count_logical": psutil.cpu_count(logical=True),
            "ram_total_bytes": mem.total,
            "ram_total_gb": round(mem.total / (1024**3), 2),
            "ram_available_gb": round(mem.available / (1024**3), 2),
        },
        "packages": installed_packages,
    }


def record_environment(target_dir: Path | str) -> Dict[str, Any]:
    """Record environment and hardware specifications into env.txt and resources.json."""
    dest = Path(target_dir)
    dest.mkdir(parents=True, exist_ok=True)

    info = get_environment_info()

    # Write resources.json
    with open(dest / "resources.json", "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)

    # Write env.txt
    with open(dest / "env.txt", "w", encoding="utf-8") as f:
        f.write("=== System & Runtime Environment ===\n")
        f.write(f"OS: {info['os']['system']} {info['os']['release']} ({info['os']['version']})\n")
        f.write(f"Machine: {info['os']['machine']} / {info['os']['processor']}\n")
        f.write(f"Python: {info['python']['version']}\n")
        f.write(
            f"CPUs: {info['hardware']['cpu_count_physical']} physical, {info['hardware']['cpu_count_logical']} logical\n"
        )
        f.write(
            f"RAM: {info['hardware']['ram_total_gb']} GB total, {info['hardware']['ram_available_gb']} GB available\n\n"
        )
        f.write("=== Installed Packages ===\n")
        for pkg, ver in sorted(info["packages"].items()):
            f.write(f"{pkg}: {ver}\n")

    return info
