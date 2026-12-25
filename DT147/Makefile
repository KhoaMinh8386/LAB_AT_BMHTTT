.PHONY: setup test lint format data eda baseline variant experiments eval demo report all clean help

PYTHON ?= python

help:
	@echo "DT147: Informal Cybersecurity Support Research Pipeline"
	@echo "Available targets:"
	@echo "  make setup        - Install dependencies and setup pre-commit"
	@echo "  make test         - Run unit, integration, and negative test suite"
	@echo "  make lint         - Run ruff linter and black format check"
	@echo "  make format       - Format code with black and ruff"
	@echo "  make data         - Download, prepare, validate paper tables"
	@echo "  make eda          - Run exploratory data analysis"
	@echo "  make baseline     - Run baseline guide evaluation"
	@echo "  make variant      - Run role-aware guide evaluation"
	@echo "  make experiments  - Run full controlled experiment matrix"
	@echo "  make eval         - Run statistics, ablation, and sensitivity evaluation"
	@echo "  make report       - Generate final tables, figures, and report"
	@echo "  make all          - Run entire pipeline end-to-end"
	@echo "  make clean        - Remove caches and temporary files"

setup:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -e ".[dev]"
	$(PYTHON) -m pre_commit install

test:
	$(PYTHON) -m pytest -v

lint:
	$(PYTHON) -m ruff check .
	$(PYTHON) -m black --check .

format:
	$(PYTHON) -m ruff check --fix .
	$(PYTHON) -m black .

data:
	$(PYTHON) -m dt147.cli data

eda:
	$(PYTHON) -m dt147.cli eda

baseline:
	$(PYTHON) -m dt147.cli run --guide baseline

variant:
	$(PYTHON) -m dt147.cli run --guide variant

experiments:
	$(PYTHON) -m dt147.cli run --matrix configs/experiment_matrix.yaml

eval:
	$(PYTHON) -m dt147.cli eval

demo:
	$(PYTHON) -m dt147.cli demo

report:
	$(PYTHON) -m dt147.cli report

all: data eda experiments eval report

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
