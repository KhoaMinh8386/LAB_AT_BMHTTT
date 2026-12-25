"""Integration test verifying replication notebook integrity and execution."""

import json
import subprocess
import sys
from pathlib import Path

from dt147.utils.guards import assert_local_only


def test_replication_notebook_structure_and_outputs():
    """Verify that replication_paper_algorithm.ipynb is valid, complete, and error-free."""
    assert_local_only()
    nb_path = Path("notebooks/replication_paper_algorithm.ipynb")
    assert nb_path.exists(), "Replication notebook does not exist"

    with open(nb_path, "r", encoding="utf-8") as f:
        nb_data = json.load(f)

    assert nb_data.get("nbformat") == 4, "Notebook must be nbformat v4"
    assert len(nb_data.get("cells", [])) >= 20, "Expected at least 20 notebook cells"

    code_cells = [c for c in nb_data["cells"] if c.get("cell_type") == "code"]
    assert len(code_cells) >= 10, "Expected at least 10 code cells"

    # Verify no execution error outputs are embedded
    error_outputs = [
        out
        for cell in code_cells
        for out in cell.get("outputs", [])
        if out.get("output_type") == "error"
    ]
    assert len(error_outputs) == 0, f"Found execution errors in notebook: {error_outputs}"

    # Verify embedded display figures
    png_outputs = [
        out
        for cell in code_cells
        for out in cell.get("outputs", [])
        if "image/png" in out.get("data", {})
    ]
    assert (
        len(png_outputs) >= 4
    ), f"Expected at least 4 embedded PNG figures, found {len(png_outputs)}"


def test_replication_script_execution():
    """Verify that run_replication.py executes end-to-end without errors."""
    assert_local_only()
    script_path = Path("notebooks/run_replication.py")
    assert script_path.exists(), "run_replication.py does not exist"

    res = subprocess.run(
        [sys.executable, str(script_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert (
        res.returncode == 0
    ), f"run_replication.py failed with code {res.returncode}:\n{res.stderr}"
    assert "HOÀN THÀNH TÁI LẬP TOÀN DIỆN THUẬT TOÁN BÀI BÁO SEIN ET AL. (2026)" in res.stdout
