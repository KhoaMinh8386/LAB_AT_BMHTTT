"""Unit tests for Phase 0 utilities: seed, logging, hardware, guards, and io."""

import json
import os
import random
from pathlib import Path

import numpy as np
import pytest
from typer.testing import CliRunner

from dt147.cli import app
from dt147.utils.guards import SecurityViolationError, assert_local_only, is_local_target
from dt147.utils.hardware import get_environment_info, record_environment
from dt147.utils.io import compute_file_sha256
from dt147.utils.logging import JsonlLogger, compute_config_hash
from dt147.utils.seed import set_global_seed
from dt147.utils.timing import Timer, save_timing


class TestGlobalSeed:
    """Test seed determinism and parameter validation."""

    def test_seed_reproducibility(self):
        set_global_seed(42)
        r1 = random.random()
        n1 = np.random.rand()

        set_global_seed(42)
        r2 = random.random()
        n2 = np.random.rand()

        assert r1 == r2
        assert n1 == n2
        assert os.environ.get("PYTHONHASHSEED") == "42"

    def test_seed_invalid_type(self):
        with pytest.raises(TypeError):
            set_global_seed("not_an_int")  # type: ignore


class TestGuards:
    """Test local-only safety enforcement."""

    @pytest.mark.parametrize(
        "target",
        [
            "localhost",
            "127.0.0.1",
            "127.0.0.1:8080",
            "::1",
            "http://localhost:8000/api",
            "http://127.0.0.1:3000",
            "192.168.1.100",
            "10.0.0.1",
            "service.local",
            None,
        ],
    )
    def test_local_targets_allowed(self, target):
        assert is_local_target(target) if target else True
        # Should not raise exception
        assert_local_only(target)

    @pytest.mark.parametrize(
        "target",
        [
            "https://google.com",
            "http://example.com/api",
            "api.openai.com",
            "8.8.8.8",
            "1.1.1.1",
            "142.250.190.46",
        ],
    )
    def test_external_targets_blocked(self, target):
        assert not is_local_target(target)
        with pytest.raises(SecurityViolationError):
            assert_local_only(target)


class TestLogging:
    """Test JSONL structured logger and config hashing."""

    def test_jsonl_logger(self, tmp_path: Path):
        log_file = tmp_path / "test_log.jsonl"
        cfg = {"model": "baseline", "seed": 42}
        logger = JsonlLogger(run_id="run_test_01", log_path=log_file, config=cfg)

        entry1 = logger.info("START_EXPERIMENT", step=1)
        entry2 = logger.error("SIMULATED_FAILURE", error_code="E100")

        assert entry1["event"] == "START_EXPERIMENT"
        assert entry2["event"] == "SIMULATED_FAILURE"
        assert log_file.exists()
        lines = log_file.read_text(encoding="utf-8").strip().split("\n")
        assert len(lines) == 2

        parsed1 = json.loads(lines[0])
        assert parsed1["run_id"] == "run_test_01"
        assert parsed1["level"] == "INFO"
        assert parsed1["event"] == "START_EXPERIMENT"
        assert parsed1["data"]["step"] == 1
        assert "git_sha" in parsed1
        assert "config_hash" in parsed1

        parsed2 = json.loads(lines[1])
        assert parsed2["level"] == "ERROR"
        assert parsed2["event"] == "SIMULATED_FAILURE"

    def test_config_hash_consistency(self):
        c1 = {"b": 2, "a": 1}
        c2 = {"a": 1, "b": 2}
        assert compute_config_hash(c1) == compute_config_hash(c2)


class TestHardwareAndEnv:
    """Test hardware info retrieval and recording."""

    def test_get_environment_info(self):
        info = get_environment_info()
        assert "os" in info
        assert "python" in info
        assert "hardware" in info
        assert "packages" in info
        assert info["hardware"]["ram_total_gb"] > 0
        assert info["hardware"]["cpu_count_logical"] > 0

    def test_record_environment(self, tmp_path: Path):
        dest = tmp_path / "env_test"
        record_environment(dest)

        env_txt = dest / "env.txt"
        resources_json = dest / "resources.json"

        assert env_txt.exists()
        assert resources_json.exists()

        content = env_txt.read_text(encoding="utf-8")
        assert "System & Runtime Environment" in content
        assert "Installed Packages" in content

        res = json.loads(resources_json.read_text(encoding="utf-8"))
        assert "hardware" in res


class TestIOAndTiming:
    """Test file IO, SHA-256 calculation, and Timer utility."""

    def test_compute_file_sha256(self, tmp_path: Path):
        test_file = tmp_path / "hello.txt"
        test_file.write_text("dt147-reproducibility", encoding="utf-8")
        h1 = compute_file_sha256(test_file)
        assert len(h1) == 64

    def test_timer_context(self, tmp_path: Path):
        with Timer("benchmark") as t:
            sum(i * i for i in range(10000))
        assert t.elapsed_sec >= 0.0

        timing_file = tmp_path / "timing.json"
        save_timing(t.to_dict(), timing_file)
        assert timing_file.exists()


class TestCLI:
    """Test CLI commands."""

    def test_cli_info(self):
        runner = CliRunner()
        result = runner.invoke(app, ["info"])
        assert result.exit_code == 0
        assert "DT147 System Information" in result.output
        assert "Local-only Guard: ACTIVE" in result.output
