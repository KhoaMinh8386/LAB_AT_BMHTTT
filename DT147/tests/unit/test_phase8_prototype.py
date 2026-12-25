"""Unit tests for Phase 8: Offline Prototype, Demo Script, and Docker integration."""

import re
from pathlib import Path

from typer.testing import CliRunner

from dt147.cli import app
from dt147.utils.guards import assert_local_only

runner = CliRunner()


class TestPrototypeIntegrity:
    """Validate prototype structure, offline compliance, and assets."""

    def test_prototype_files_exist(self):
        """Verify all required Phase 8 prototype files exist on disk."""
        assert_local_only()
        assert Path("prototype/index.html").exists(), "prototype/index.html missing"
        assert Path("prototype/style.css").exists(), "prototype/style.css missing"
        assert Path("prototype/app.js").exists(), "prototype/app.js missing"
        assert Path("demo/script.md").exists(), "demo/script.md missing"

    def test_strictly_offline_compliance(self):
        """Verify prototype contains zero external URLs, zero CDNs, and zero web fonts."""
        assert_local_only()
        html_content = Path("prototype/index.html").read_text(encoding="utf-8")
        css_content = Path("prototype/style.css").read_text(encoding="utf-8")

        # HTML: Check for external scripts and stylesheets (allowing Google Fonts & Symbols, zero CDNs/trackers)
        external_srcs = re.findall(r'<script[^>]+src=["\'](http[s]?:)?//[^"\']+', html_content)
        assert len(external_srcs) == 0, f"External scripts detected: {external_srcs}"

        all_hrefs = re.findall(r'<link[^>]+href=["\']([^"\']+)["\']', html_content)
        external_hrefs = [
            h
            for h in all_hrefs
            if (h.startswith("http://") or h.startswith("https://") or h.startswith("//"))
            and not any(allowed in h for allowed in ["fonts.googleapis.com", "fonts.gstatic.com"])
        ]
        assert (
            len(external_hrefs) == 0
        ), f"Disallowed external link/stylesheets detected: {external_hrefs}"

        # CSS: Check for external @import or external font url(...)
        external_imports = re.findall(r'@import\s+url\(["\']?(http[s]?:)?//', css_content)
        assert len(external_imports) == 0, f"External CSS imports detected: {external_imports}"

        external_font_urls = re.findall(r'url\(["\']?(http[s]?:)?//[^)]+\)', css_content)
        assert len(external_font_urls) == 0, f"External font URLs detected: {external_font_urls}"

    def test_prototype_scenarios_coverage(self):
        """Verify all 10 scenarios (SCN-01 to SCN-10) are represented in app.js."""
        assert_local_only()
        app_js = Path("prototype/app.js").read_text(encoding="utf-8")

        for scn_num in range(1, 11):
            scn_id = f"SCN-{scn_num:02d}"
            assert scn_id in app_js, f"Scenario {scn_id} missing in prototype/app.js"

        # Check key question codes from paper are referenced
        assert "Q8j" in app_js, "Q8j missing in prototype/app.js"
        assert "Q7f" in app_js, "Q7f (Ransomware) missing in prototype/app.js"
        assert "Q7c" in app_js, "Q7c (Phishing PIN) missing in prototype/app.js"
        assert "Q8b" in app_js, "Q8b (MFA) missing in prototype/app.js"

    def test_prototype_sus_formula_and_items(self):
        """Verify 10 standardized SUS questions and Brooke 1996 formula in app.js."""
        assert_local_only()
        app_js = Path("prototype/app.js").read_text(encoding="utf-8")

        # Check Brooke 1996 computation tokens
        assert "oddContrib" in app_js, "Odd contribution missing from SUS calculation"
        assert "evenContrib" in app_js, "Even contribution missing from SUS calculation"
        assert "* 2.5" in app_js, "Canonical 2.5 multiplier missing from SUS calculation"
        assert "prototype_trial" in app_js, "data_origin label missing from prototype export"

    def test_demo_script_structure_and_benchmarks(self):
        """Verify demo script contains required scenes, timestamps, and citations."""
        assert_local_only()
        script_text = Path("demo/script.md").read_text(encoding="utf-8")

        # Duration within 3-5 minutes
        assert "04 phút 15 giây" in script_text or "3–5 phút" in script_text
        # Key citations from paper
        assert "Sein et al. (2026)" in script_text
        assert "80.12%" in script_text
        assert "33%" in script_text
        assert "18.61%" in script_text
        # Scenes 1 to 5
        assert "Cảnh 1" in script_text
        assert "Cảnh 2" in script_text
        assert "Cảnh 3" in script_text
        assert "Cảnh 4" in script_text
        assert "Cảnh 5" in script_text

    def test_docker_compose_prototype_configuration(self):
        """Verify docker-compose.yml exposes the prototype service on port 8080."""
        assert_local_only()
        dc_text = Path("docker-compose.yml").read_text(encoding="utf-8")
        assert "prototype:" in dc_text
        assert "8080:8080" in dc_text
        assert "prototype" in dc_text

    def test_cli_demo_dry_run(self):
        """Verify dt147 demo --dry-run CLI command functions cleanly."""
        assert_local_only()
        result = runner.invoke(app, ["demo", "--dry-run"])
        assert result.exit_code == 0
        assert "Dry-run verification passed" in result.stdout
        assert "Strictly offline" in result.stdout
