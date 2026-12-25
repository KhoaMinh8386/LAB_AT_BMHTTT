param(
    [Parameter(Position=0)]
    [string]$Target = "help"
)

$PYTHON = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } else { "python" }

switch ($Target.ToLower()) {
    "setup" {
        Write-Host "Setting up environment..." -ForegroundColor Cyan
        & $PYTHON -m pip install --upgrade pip
        & $PYTHON -m pip install -e ".[dev]"
        & $PYTHON -m pre_commit install
    }
    "test" {
        Write-Host "Running tests..." -ForegroundColor Cyan
        & $PYTHON -m pytest -v
    }
    "lint" {
        Write-Host "Running linter and format check..." -ForegroundColor Cyan
        & $PYTHON -m ruff check .
        & $PYTHON -m black --check .
    }
    "format" {
        Write-Host "Formatting code..." -ForegroundColor Cyan
        & $PYTHON -m ruff check --fix .
        & $PYTHON -m black .
    }
    "data" {
        Write-Host "Executing data pipeline..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli data
    }
    "eda" {
        Write-Host "Executing EDA pipeline..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli eda
    }
    "baseline" {
        Write-Host "Executing baseline run..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli run --guide baseline
    }
    "variant" {
        Write-Host "Executing variant run..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli run --guide variant
    }
    { $_ -in @("experiments", "run") } {
        Write-Host "Executing full matrix experiments..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli run --matrix configs/experiment_matrix.yaml
    }
    "eval" {
        Write-Host "Executing evaluation pipeline..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli eval
    }
    "demo" {
        Write-Host "Launching offline prototype demo web server..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli demo
    }
    "report" {
        Write-Host "Generating reports..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli report
    }
    "all" {
        Write-Host "Running all stages..." -ForegroundColor Cyan
        & $PYTHON -m dt147.cli data
        & $PYTHON -m dt147.cli eda
        & $PYTHON -m dt147.cli run --matrix configs/experiment_matrix.yaml
        & $PYTHON -m dt147.cli eval
        & $PYTHON -m dt147.cli report
    }
    "clean" {
        Write-Host "Cleaning temporary directories..." -ForegroundColor Cyan
        Get-ChildItem -Path . -Include __pycache__, .pytest_cache -Recurse -Directory -Force | Remove-Item -Recurse -Force
        Get-ChildItem -Path . -Include *.pyc -Recurse -File -Force | Remove-Item -Force
    }
    Default {
        Write-Host "DT147: Informal Cybersecurity Support Research Pipeline" -ForegroundColor Green
        Write-Host "Available targets:"
        Write-Host "  .\make.ps1 setup        - Install dependencies and setup pre-commit"
        Write-Host "  .\make.ps1 test         - Run unit, integration, and negative test suite"
        Write-Host "  .\make.ps1 lint         - Run ruff linter and black format check"
        Write-Host "  .\make.ps1 format       - Format code with black and ruff"
        Write-Host "  .\make.ps1 data         - Download, prepare, validate paper tables"
        Write-Host "  .\make.ps1 eda          - Run exploratory data analysis"
        Write-Host "  .\make.ps1 baseline     - Run baseline guide evaluation"
        Write-Host "  .\make.ps1 variant      - Run role-aware guide evaluation"
        Write-Host "  .\make.ps1 experiments  - Run full controlled experiment matrix"
        Write-Host "  .\make.ps1 eval         - Run statistics, ablation, and sensitivity evaluation"
        Write-Host "  .\make.ps1 report       - Generate final tables, figures, and report"
        Write-Host "  .\make.ps1 all          - Run entire pipeline end-to-end"
        Write-Host "  .\make.ps1 clean        - Remove caches and temporary files"
    }
}
