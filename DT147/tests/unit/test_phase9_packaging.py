"""Unit tests for Phase 9: Packaging, LaTeX report, Slides, and Submission Checklist."""

from pathlib import Path

from typer.testing import CliRunner

from dt147.cli import app
from dt147.utils.guards import assert_local_only

runner = CliRunner()


class TestPhase9Packaging:
    """Validate completeness of Phase 9 deliverables and audit compliance."""

    def test_submission_checklist_exists_and_complete(self):
        """Verify SUBMISSION_CHECKLIST.md exists and covers all 11 acceptance criteria."""
        assert_local_only()
        checklist_path = Path("SUBMISSION_CHECKLIST.md")
        assert checklist_path.exists(), "SUBMISSION_CHECKLIST.md missing"
        content = checklist_path.read_text(encoding="utf-8")

        for item_idx in range(1, 12):
            assert (
                f"**{item_idx}**" in content
            ), f"Checklist item {item_idx} missing in SUBMISSION_CHECKLIST.md"
        assert "100% HOÀN TẤT & ĐẠT CHUẨN" in content

    def test_latex_report_structure_and_sections(self):
        """Verify all LaTeX report files, bibtex, and sections exist and contain content."""
        assert_local_only()
        latex_dir = Path("reports/latex")
        assert (latex_dir / "main.tex").exists(), "main.tex missing"
        assert (latex_dir / "references.bib").exists(), "references.bib missing"

        sections = [
            "00_abstract.tex",
            "01_introduction.tex",
            "02_paper_review_and_audit.tex",
            "03_study_design.tex",
            "04_data_manifest.tex",
            "05_methodology.tex",
            "06_experiment_matrix.tex",
            "07_results.tex",
            "08_error_ablation_sensitivity.tex",
            "09_discussion_threats_limits.tex",
            "10_conclusion.tex",
            "11_independent_contributions.tex",
            "12_appendix.tex",
        ]

        for sec in sections:
            sec_path = latex_dir / "sections" / sec
            assert sec_path.exists(), f"LaTeX section {sec} missing"
            assert len(sec_path.read_text(encoding="utf-8")) > 100, f"LaTeX section {sec} is empty"

    def test_slides_presentation_and_viewer(self):
        """Verify 15-slide presentation markdown and offline viewer HTML."""
        assert_local_only()
        pres_md = Path("slides/presentation.md")
        viewer_html = Path("slides/index.html")

        assert pres_md.exists(), "slides/presentation.md missing"
        assert viewer_html.exists(), "slides/index.html missing"

        md_text = pres_md.read_text(encoding="utf-8")
        html_text = viewer_html.read_text(encoding="utf-8")

        # Slide count check
        assert "Trang 1 / 15" in html_text or "Slide 1 of 15" in html_text
        assert "Zero-Credential" in md_text
        assert "14,400" in md_text

    def test_cli_report_audit(self):
        """Verify dt147 report CLI command passes all checks."""
        assert_local_only()
        result = runner.invoke(app, ["report"])
        assert result.exit_code == 0
        assert "All publication artifacts verified successfully" in result.stdout
        assert "Verified 7 evaluation tables" in result.stdout
        assert "Verified 5 publication figures" in result.stdout

    def test_readme_reproduction_guide(self):
        """Verify README.md contains end-to-end instructions and runtime benchmarks."""
        assert_local_only()
        readme = Path("README.md").read_text(encoding="utf-8")
        assert "make all" in readme
        assert "make test" in readme
        assert "make demo" in readme
        assert "~6.5s" in readme
        assert "SUBMISSION_CHECKLIST.md" in readme
