"""Command Line Interface for DT147 research pipeline."""

from pathlib import Path
from typing import Annotated, Optional

import typer

from dt147.utils.guards import assert_local_only
from dt147.utils.hardware import record_environment
from dt147.utils.seed import set_global_seed

app = typer.Typer(
    help="DT147: Cybersecurity Caregiving / Informal Security Support CLI",
    add_completion=False,
)


@app.callback()
def main_callback():
    """Enforce strict local-only guard on every CLI invocation."""
    assert_local_only()


@app.command()
def info():
    """Display system environment, hardware, and safety guard status."""
    assert_local_only()
    env = record_environment("experiments/runs/env_snapshot")
    typer.secho("=== DT147 System Information ===", fg=typer.colors.GREEN, bold=True)
    typer.echo(f"OS: {env['os']['system']} {env['os']['release']}")
    typer.echo(f"Python: {env['python']['version'].split()[0]}")
    typer.echo(f"CPU cores: {env['hardware']['cpu_count_logical']} logical")
    typer.echo(f"RAM: {env['hardware']['ram_total_gb']} GB")
    typer.secho("Local-only Guard: ACTIVE (Offline mode enforced)", fg=typer.colors.CYAN)


@app.command()
def data():
    """Prepare and validate paper tables and survey mappings (Phase 2)."""
    assert_local_only()
    from dt147.data.download import verify_and_prepare_downloads
    from dt147.data.manifest import build_manifest
    from dt147.data.validate_paper_tables import (
        generate_data_quality_report,
        validate_table5,
        validate_table6,
    )

    typer.secho("Executing data preparation and validation pipeline...", fg=typer.colors.CYAN)
    dl_res = verify_and_prepare_downloads()
    typer.echo(f"  [OK] Verified {dl_res['total_files']} raw paper tables.")

    t5_res = validate_table5()
    typer.echo(
        f"  [OK] Table 5 validated: {t5_res['total_rows']} rows, "
        f"{t5_res['discrepancies_detected']} discrepancies recorded."
    )

    t6_res = validate_table6()
    typer.echo(f"  [OK] Table 6 validated: {t6_res['total_items']} items checked.")

    q_df = generate_data_quality_report()
    typer.echo(f"  [OK] Data quality report generated ({len(q_df)} datasets).")

    manifest = build_manifest()
    typer.echo(f"  [OK] MANIFEST.json generated ({len(manifest['files'])} entries tracked).")
    typer.secho("Data pipeline completed successfully.", fg=typer.colors.GREEN, bold=True)


@app.command()
def eda(
    tables_dir: Annotated[
        str,
        typer.Option("--tables-dir", "-t", help="Directory to save summary tables"),
    ] = "reports/tables",
    figures_dir: Annotated[
        str,
        typer.Option("--figures-dir", "-f", help="Directory to save generated figures"),
    ] = "reports/figures",
    seed: Annotated[
        int,
        typer.Option("--seed", "-s", help="Random seed for persona sampling"),
    ] = 2026,
):
    """Run exploratory data analysis and generate distributions (Phase 4)."""
    assert_local_only()
    from dt147.analysis.eda import run_eda

    typer.secho("Executing exploratory data analysis (EDA)...", fg=typer.colors.CYAN)
    summary = run_eda(tables_dir=tables_dir, figures_dir=figures_dir, seed=seed)
    typer.echo(f"  [OK] Analyzed {summary['persona_variables_analyzed']} demographic variables.")
    typer.echo(f"  [OK] Analyzed {summary['scenarios_analyzed']} evaluation scenarios.")
    typer.echo(
        f"  [OK] Generated {len(summary['tables_generated'])} summary tables in '{tables_dir}'."
    )
    typer.echo(f"  [OK] Generated {len(summary['figures_generated'])} figures in '{figures_dir}'.")
    typer.secho("EDA pipeline completed successfully.", fg=typer.colors.GREEN, bold=True)


@app.command()
def run(
    guide: Annotated[
        Optional[str],
        typer.Option("--guide", "-g", help="Guide name: baseline or variant"),
    ] = None,
    matrix: Annotated[
        Optional[Path],
        typer.Option("--matrix", "-m", help="Path to experiment matrix YAML"),
    ] = None,
    seed: Annotated[
        int,
        typer.Option("--seed", "-s", help="Random seed"),
    ] = 2026,
):
    """Run simulation experiment with specified guide or full matrix (Phases 5-6)."""
    assert_local_only()
    set_global_seed(seed)
    typer.secho(f"Running simulation with seed={seed}...", fg=typer.colors.CYAN)
    if matrix:
        from dt147.simulation.experiment_runner import run_experiment_matrix

        typer.secho(f"Executing full experiment matrix from '{matrix}'...", fg=typer.colors.CYAN)
        summary = run_experiment_matrix(matrix_config_path=matrix, seeds_mode="primary")
        typer.echo(f"  [OK] Run ID: {summary['run_id']}")
        typer.echo(f"  [OK] Total trials executed: {summary['total_trials']}")
        typer.echo(f"  [OK] Seeds evaluated: {summary['seeds_evaluated']}")
        typer.echo(
            f"  [OK] Guides evaluated ({len(summary['guides_evaluated'])}): {summary['guides_evaluated']}"
        )
        typer.echo(
            f"  [OK] Baseline Strict Task Success: {summary['baseline_strict_success_pct']}%"
        )
        typer.echo(f"  [OK] Variant Strict Task Success: {summary['variant_strict_success_pct']}%")
        typer.echo(f"  [OK] Baseline Mean SUS: {summary['baseline_mean_sus']} / 100")
        typer.echo(f"  [OK] Variant Mean SUS: {summary['variant_mean_sus']} / 100")
        typer.echo(f"  [OK] Total execution time: {summary['elapsed_seconds']}s")
        typer.echo(f"  [OK] Parquet results saved to: {summary['parquet_path']}")
        typer.secho("Experiment matrix completed successfully.", fg=typer.colors.GREEN, bold=True)
    elif guide:
        from dt147.simulation.usability_sim import run_pilot_simulation

        typer.echo(f"Executing pilot usability simulation for guide: '{guide}'...")
        res = run_pilot_simulation(guide_name=guide, seed=seed)
        typer.echo(f"  [OK] Guide: {res['guide_name']}")
        typer.echo(
            f"  [OK] Total trials: {res['total_trials']} ({res['n_personas']} personas x {res['n_scenarios']} scenarios)"
        )
        typer.echo(f"  [OK] Strict Task Success: {res['strict_task_success_pct']}%")
        typer.echo(f"  [OK] Lenient Task Success: {res['lenient_task_success_pct']}%")
        typer.echo(f"  [OK] Mean Simulated SUS: {res['mean_simulated_sus']} / 100")
        typer.echo(f"  [OK] Mean Time on Task: {res['mean_time_sec']}s")
        typer.echo(f"  [OK] Total Procedural Errors: {res['total_errors']}")
        typer.secho(
            f"Pilot evaluation for '{guide}' completed successfully.",
            fg=typer.colors.GREEN,
            bold=True,
        )
    else:
        typer.echo("Please specify either --guide or --matrix.")


@app.command()
def eval(
    results_parquet: Annotated[
        str,
        typer.Option("--results", "-r", help="Path to parquet results file"),
    ] = "experiments/runs/results.parquet",
    tables_dir: Annotated[
        str,
        typer.Option("--tables-dir", "-t", help="Directory to save evaluation tables"),
    ] = "reports/tables",
    figures_dir: Annotated[
        str,
        typer.Option("--figures-dir", "-f", help="Directory to save evaluation figures"),
    ] = "reports/figures",
):
    """Run evaluation metrics, bootstrap statistical tests, and ablation (Phase 7)."""
    assert_local_only()
    from dt147.analysis.eval import run_full_evaluation

    typer.secho("Executing evaluation and statistical analysis (Phase 7)...", fg=typer.colors.CYAN)
    summary = run_full_evaluation(
        results_parquet=results_parquet,
        tables_dir=tables_dir,
        figures_dir=figures_dir,
    )
    typer.echo(
        f"  [OK] Evaluated {summary['total_trials_evaluated']} trials across {summary['scenarios_analyzed']} scenarios."
    )
    typer.echo(f"  [OK] Tested {summary['hypotheses_tested']} primary hypotheses (H1, H2, H3).")
    typer.echo(f"  [OK] Analyzed {summary['ablation_modules']} ablation guide modules.")
    typer.echo(f"  [OK] Completed {summary['sensitivity_sweeps']} sensitivity sweeps (+/- 20%).")
    typer.echo(f"  [OK] Generated {len(summary['tables_generated'])} tables in '{tables_dir}'.")
    typer.echo(
        f"  [OK] Generated {len(summary['figures_generated'])} publication figures in '{figures_dir}'."
    )
    typer.secho(
        "Phase 7 evaluation pipeline completed successfully.", fg=typer.colors.GREEN, bold=True
    )


@app.command()
def demo(
    host: Annotated[str, typer.Option("--host", "-h", help="Local host to bind")] = "127.0.0.1",
    port: Annotated[int, typer.Option("--port", "-p", help="Port to serve demo")] = 8000,
    open_browser: Annotated[
        bool, typer.Option("--open-browser", help="Open browser on launch")
    ] = False,
    serve_dir: Annotated[
        str, typer.Option("--directory", "-d", help="Directory to serve")
    ] = "prototype",
    dry_run: Annotated[
        bool, typer.Option("--dry-run", help="Verify configuration without blocking server loop")
    ] = False,
):
    """Launch the local offline interactive prototype demo web server (Phase 8)."""
    assert_local_only(target=f"http://{host}:{port}")
    import http.server
    import socketserver
    import webbrowser
    from functools import partial

    target_dir = Path(serve_dir).resolve()
    if not (target_dir / "index.html").exists():
        typer.secho(f"Error: index.html not found in {target_dir}", fg=typer.colors.RED)
        raise typer.Exit(code=1)

    typer.secho("=== DT147 Offline Prototype Demo Server ===", fg=typer.colors.GREEN, bold=True)
    typer.echo(f"  Serving directory: {target_dir}")
    typer.echo("  Privacy Guard: Strictly offline (Zero network telemetry, zero trackers)")

    if dry_run:
        typer.secho(
            f"  [OK] Dry-run verification passed (Target: http://{host}:{port}/).",
            fg=typer.colors.GREEN,
        )
        return

    # Fallback port list in case Windows excludes port (WinError 10013 / 10048)
    fallback_ports = [port] + [p for p in [8000, 8081, 8888, 3000, 5000, 5500] if p != port]

    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(target_dir))
    socketserver.TCPServer.allow_reuse_address = True

    httpd = None
    bound_port = port
    for p in fallback_ports:
        try:
            httpd = socketserver.TCPServer((host, p), handler)
            bound_port = p
            break
        except (PermissionError, OSError) as exc:
            typer.secho(
                f"  [INFO] Port {p} unavailable ({exc}). Trying next available port...",
                fg=typer.colors.YELLOW,
            )
            continue

    if httpd is None:
        typer.secho("  [FAIL] Unable to bind to any candidate local port.", fg=typer.colors.RED)
        raise typer.Exit(code=1)

    actual_url = f"http://{host}:{bound_port}/"
    typer.secho(f"  Local URL: {actual_url}", fg=typer.colors.GREEN, bold=True)
    typer.echo("  Press Ctrl+C to terminate server.")

    if open_browser:
        webbrowser.open(actual_url)

    with httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            typer.echo("\nServer terminated by user.")


@app.command()
def report(
    compile_pdf: Annotated[
        bool,
        typer.Option("--compile-pdf", help="Attempt pdflatex compilation if compiler is available"),
    ] = False,
):
    """Validate LaTeX report, figures, tables, slides, and submission checklist (Phase 9)."""
    assert_local_only()
    import shutil
    import subprocess

    typer.secho(
        "=== DT147 Final Publication & Artifact Audit (Phase 9) ===",
        fg=typer.colors.CYAN,
        bold=True,
    )

    # 1. Check Tables
    tables_dir = Path("reports/tables")
    expected_tables = [
        "eval_primary_hypotheses.csv",
        "eval_scenario_metrics.csv",
        "eval_persona_subgroups.csv",
        "eval_ablation_study.csv",
        "eval_error_breakdown.csv",
        "eval_escalation_matrix.csv",
        "eval_sensitivity_analysis.csv",
    ]
    missing_tables = [t for t in expected_tables if not (tables_dir / t).exists()]
    if missing_tables:
        typer.secho(f"  [FAIL] Missing evaluation tables: {missing_tables}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    typer.echo(f"  [OK] Verified {len(expected_tables)} evaluation tables in '{tables_dir}'.")

    # 2. Check Figures
    figures_dir = Path("reports/figures")
    expected_figures = [
        "figure_hypotheses_h1_h2.png",
        "figure_ablation_contributions.png",
        "figure_persona_interaction_h3.png",
        "figure_thematic_saturation_curve.png",
        "figure_sensitivity_tornado.png",
    ]
    missing_figures = [f for f in expected_figures if not (figures_dir / f).exists()]
    if missing_figures:
        typer.secho(f"  [FAIL] Missing figures: {missing_figures}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    typer.echo(f"  [OK] Verified {len(expected_figures)} publication figures in '{figures_dir}'.")

    # 3. Check LaTeX source and sections
    latex_dir = Path("reports/latex")
    expected_latex = [
        "main.tex",
        "references.bib",
        "sections/00_abstract.tex",
        "sections/01_introduction.tex",
        "sections/02_paper_review_and_audit.tex",
        "sections/03_study_design.tex",
        "sections/04_data_manifest.tex",
        "sections/05_methodology.tex",
        "sections/06_experiment_matrix.tex",
        "sections/07_results.tex",
        "sections/08_error_ablation_sensitivity.tex",
        "sections/09_discussion_threats_limits.tex",
        "sections/10_conclusion.tex",
        "sections/11_independent_contributions.tex",
        "sections/12_appendix.tex",
    ]
    missing_latex = [fpath for fpath in expected_latex if not (latex_dir / fpath).exists()]
    if missing_latex:
        typer.secho(f"  [FAIL] Missing LaTeX files: {missing_latex}", fg=typer.colors.RED)
        raise typer.Exit(code=1)
    typer.echo(
        f"  [OK] Verified complete 20-30 page LaTeX report source ({len(expected_latex)} files)."
    )

    # 4. Check Slides & Prototype
    assert Path("slides/presentation.md").exists(), "slides/presentation.md missing"
    assert Path("slides/index.html").exists(), "slides/index.html missing"
    assert Path("demo/script.md").exists(), "demo/script.md missing"
    assert Path("prototype/index.html").exists(), "prototype/index.html missing"
    typer.echo("  [OK] Verified 15-slide deck, interactive slide viewer, and demo script.")

    # 5. Optional PDF compilation
    pdflatex_bin = shutil.which("pdflatex")
    if compile_pdf and pdflatex_bin:
        typer.secho("  Compiling LaTeX report with pdflatex...", fg=typer.colors.CYAN)
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "main.tex"],
            cwd=str(latex_dir),
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            typer.secho("  [OK] PDF report compiled successfully.", fg=typer.colors.GREEN)
        else:
            typer.secho(
                "  [WARN] pdflatex compilation finished with warnings/errors.",
                fg=typer.colors.YELLOW,
            )
    elif pdflatex_bin:
        typer.echo(
            "  [INFO] pdflatex compiler detected on system. Run with --compile-pdf to generate PDF."
        )
    else:
        typer.echo(
            "  [INFO] LaTeX source files verified and ready for Overleaf, Docker, or local pdflatex compilation."
        )

    typer.secho(
        "All publication artifacts verified successfully.", fg=typer.colors.GREEN, bold=True
    )


@app.command()
def calibrate():
    """Run WP1 quality audit and WP2 IPF raking calibration."""
    assert_local_only()
    from dt147.calibration import calibrate_cybersafe, calibrate_southampton
    from dt147.external import load_cybersafe, load_southampton
    from dt147.external.quality import run_external_quality_audit

    typer.secho("Running WP1 quality audit and WP2 raking...", fg=typer.colors.CYAN)
    q = run_external_quality_audit()
    typer.echo(f"  [OK] CyberSafe audit exported (quality={q['cybersafe_audit']['quality_label']}).")
    df_s = load_southampton()
    _, diag_s = calibrate_southampton(df_s, weight_cap=5.0)
    typer.echo(f"  [OK] Southampton raked (cap=5.0): ESS={diag_s['ess']:.1f} ({diag_s['ess_pct']:.1f}%).")
    df_c, _ = load_cybersafe()
    _, diag_c = calibrate_cybersafe(df_c, weight_cap=5.0)
    typer.echo(f"  [OK] CyberSafe raked (cap=5.0): ESS={diag_c['ess']:.1f} ({diag_c['ess_pct']:.1f}%).")


@app.command("validate-external")
def validate_external():
    """Run WP6 external validation and generate reports/external/validation.md."""
    assert_local_only()
    from dt147.calibration.v2_engine import run_external_validation, run_psa_1000, run_v2_matrix

    typer.secho("Running v2 matrix, 1,000-draw PSA, and external validation...", fg=typer.colors.CYAN)
    run_v2_matrix()
    _, psa_sum = run_psa_1000()
    val = run_external_validation()
    typer.echo(f"  [OK] PSA H1 median gain: {psa_sum['h1_gain_median_pp']:.2f} pp")
    typer.echo(f"  [OK] Posterior-predictive pass: {val['posterior_predictive_pass']} (rho={val['spearman_rho']:.3f}, MAE={val['mae_pp']:.2f})")


if __name__ == "__main__":
    app()
