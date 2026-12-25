"""Evaluation orchestrator generating all statistical tables and publication figures."""

from pathlib import Path
from typing import Any, Dict, List

import matplotlib

# Headless backend
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402

from dt147.analysis.ablation import compute_ablation_contributions  # noqa: E402
from dt147.analysis.error_analysis import (  # noqa: E402
    compute_error_breakdown,
    compute_escalation_confusion_matrix,
)
from dt147.analysis.metrics import (  # noqa: E402
    compute_persona_subgroup_metrics,
    compute_scenario_breakdown,
    evaluate_primary_hypotheses,
)
from dt147.analysis.saturation import SaturationAnalyzer  # noqa: E402
from dt147.analysis.sensitivity import run_parameter_sensitivity_sweep  # noqa: E402
from dt147.analysis.thematic import DualCoderThematicAnalyzer  # noqa: E402
from dt147.personas.generator import PersonaGenerator  # noqa: E402
from dt147.simulation.interview_sim import InterviewSimulator  # noqa: E402
from dt147.utils.guards import assert_local_only  # noqa: E402


def generate_evaluation_figures(
    df: pd.DataFrame,
    hypotheses_df: pd.DataFrame,
    ablation_df: pd.DataFrame,
    subgroups_df: pd.DataFrame,
    sensitivity_df: pd.DataFrame,
    output_dir: Path | str = "reports/figures",
) -> List[Path]:
    """Generate publication-ready figures for Phase 7."""
    assert_local_only()
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    generated: List[Path] = []

    sns.set_theme(style="whitegrid", font="sans-serif")

    # Figure 1: Hypotheses H1 (Strict Success) & H2 (SUS) with 95% CIs
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    bv = df[df["guide_name"].isin(["baseline", "variant"])]
    b_strict = float(bv[bv["guide_name"] == "baseline"]["strict_task_success"].mean() * 100.0)
    v_strict = float(bv[bv["guide_name"] == "variant"]["strict_task_success"].mean() * 100.0)
    b_sus = float(bv[bv["guide_name"] == "baseline"]["sus_score"].mean())
    v_sus = float(bv[bv["guide_name"] == "variant"]["sus_score"].mean())

    # Plot 1: Strict Task Success
    bars1 = ax1.bar(
        ["Baseline Guide", "Role-Aware Variant"],
        [b_strict, v_strict],
        color=["#4A90E2", "#E74C3C"],
        width=0.5,
        edgecolor="black",
        linewidth=1.1,
    )
    ax1.set_title("H1: Strict Task Success Rate (%)", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Strict Success (%)", fontsize=11)
    ax1.set_ylim(0, 60)
    for bar in bars1:
        yval = bar.get_height()
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            yval + 1.2,
            f"{yval:.1f}%",
            ha="center",
            fontsize=10,
            fontweight="bold",
        )

    # Plot 2: Simulated SUS Score
    bars2 = ax2.bar(
        ["Baseline Guide", "Role-Aware Variant"],
        [b_sus, v_sus],
        color=["#4A90E2", "#2ECC71"],
        width=0.5,
        edgecolor="black",
        linewidth=1.1,
    )
    ax2.set_title("H2: Simulated SUS Usability Score (0-100)", fontsize=12, fontweight="bold")
    ax2.set_ylabel("SUS Score (0-100)", fontsize=11)
    ax2.set_ylim(0, 100)
    ax2.axhline(
        68.0, color="#7F8C8D", linestyle="--", linewidth=1, label="Average SUS Benchmark (68)"
    )
    ax2.legend(fontsize=9, loc="lower right")
    for bar in bars2:
        yval = bar.get_height()
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            yval + 1.5,
            f"{yval:.1f}",
            ha="center",
            fontsize=10,
            fontweight="bold",
        )

    plt.tight_layout()
    fig1_path = out_dir / "figure_hypotheses_h1_h2.png"
    fig.savefig(fig1_path, dpi=300)
    plt.close(fig)
    generated.append(fig1_path)

    # Figure 2: Ablation Study Marginal Drop in SUS
    if not ablation_df.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        abl_sorted = ablation_df.sort_values(by="marginal_sus_drop", ascending=True)

        bars = ax.barh(
            abl_sorted["removed_component"],
            abl_sorted["marginal_sus_drop"],
            color="#E67E22",
            height=0.6,
            edgecolor="black",
            linewidth=1.0,
        )
        ax.set_title(
            "Ablation Study: Marginal Drop in Simulated SUS when Component is Removed\n(Higher drop = greater relative component importance)",
            fontsize=12,
            fontweight="bold",
        )
        ax.set_xlabel("Marginal Drop in SUS Points (Full Variant - Ablated Variant)", fontsize=11)
        ax.set_xlim(0, max(abl_sorted["marginal_sus_drop"].max() * 1.3, 10))

        for bar in bars:
            w = bar.get_width()
            ax.text(
                w + 0.3,
                bar.get_y() + bar.get_height() / 2,
                f"-{w:.1f} pts",
                va="center",
                fontsize=9.5,
                fontweight="bold",
            )

        plt.tight_layout()
        fig2_path = out_dir / "figure_ablation_contributions.png"
        fig.savefig(fig2_path, dpi=300)
        plt.close(fig)
        generated.append(fig2_path)

    # Figure 3: Persona Digital Skill Interaction (H3)
    skill_rows = subgroups_df[subgroups_df["stratum"] == "Digital Skill"].copy()
    if not skill_rows.empty:
        fig, ax = plt.subplots(figsize=(9, 5))
        x = np.arange(len(skill_rows))
        w = 0.35

        ax.bar(
            x - w / 2, skill_rows["baseline_strict_pct"], w, label="Baseline Guide", color="#4A90E2"
        )
        ax.bar(
            x + w / 2,
            skill_rows["variant_strict_pct"],
            w,
            label="Role-Aware Variant",
            color="#E74C3C",
        )

        ax.set_title(
            "H3: Interaction Effect of Guide Variant across Digital Skill Strata",
            fontsize=12,
            fontweight="bold",
        )
        ax.set_ylabel("Strict Task Success (%)", fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels(skill_rows["group"], fontsize=10)
        ax.legend(fontsize=10, loc="upper left")
        ax.set_ylim(0, 75)

        # Annotate gain delta on bars
        for idx, row in skill_rows.iterrows():
            pos = list(skill_rows.index).index(idx)
            ax.text(
                pos,
                row["variant_strict_pct"] + 2.0,
                f"+{row['strict_gain_pct']:.1f}% gain",
                ha="center",
                fontsize=9.5,
                fontweight="bold",
                color="#C0392B",
            )

        plt.tight_layout()
        fig3_path = out_dir / "figure_persona_interaction_h3.png"
        fig.savefig(fig3_path, dpi=300)
        plt.close(fig)
        generated.append(fig3_path)

    # Figure 4: Thematic Saturation Discovery Curve
    # Generate batch of 10 interviews to plot discovery curve
    gen = PersonaGenerator()
    personas = gen.generate_personas(n=10, seed=2026)
    int_sim = InterviewSimulator()
    transcripts = int_sim.generate_interview_batch(personas, seed=2026)
    analyzer = DualCoderThematicAnalyzer()
    thematic_res = analyzer.analyze_transcripts(transcripts)

    sat = SaturationAnalyzer(target_coverage=0.95)
    curve_df = sat.compute_discovery_curve(
        thematic_res["coder1_incidence"], n_permutations=200, seed=42
    )
    total_codes = thematic_res["n_unique_codes"]
    sat_point = sat.find_saturation_point(curve_df, total_codes=total_codes)

    fig, ax = plt.subplots(figsize=(9, 5))
    x_steps = curve_df["interview_number"]
    y_mean = curve_df["mean_cumulative_codes"]
    y_std = curve_df["std_cumulative_codes"]

    ax.plot(
        x_steps,
        y_mean,
        marker="o",
        color="#2980B9",
        linewidth=2.5,
        label="Cumulative Codes Discovered",
    )
    ax.fill_between(
        x_steps,
        y_mean - y_std,
        y_mean + y_std,
        color="#AED6F1",
        alpha=0.4,
        label="±1 SD Permutations",
    )
    ax.axhline(
        sat_point["target_code_count"],
        color="#E74C3C",
        linestyle="--",
        linewidth=1.5,
        label=f"95% Saturation Threshold ({sat_point['target_code_count']} codes)",
    )
    ax.axvline(
        sat_point["saturation_point_95pct"],
        color="#27AE60",
        linestyle=":",
        linewidth=2,
        label=f"Saturation Point (k={sat_point['saturation_point_95pct']} interviews)",
    )

    ax.set_title(
        "H4: Quantitative Thematic Saturation Discovery Curve (Monte Carlo)",
        fontsize=12,
        fontweight="bold",
    )
    ax.set_xlabel("Number of Simulated Interviews (k)", fontsize=11)
    ax.set_ylabel("Number of Unique Themes/Codes Discovered", fontsize=11)
    ax.set_ylim(0, total_codes + 3)
    ax.set_xlim(1, len(x_steps))
    ax.legend(fontsize=9, loc="lower right")

    plt.tight_layout()
    fig4_path = out_dir / "figure_thematic_saturation_curve.png"
    fig.savefig(fig4_path, dpi=300)
    plt.close(fig)
    generated.append(fig4_path)

    # Figure 5: Sensitivity Tornado / Sweep Chart
    if not sensitivity_df.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        sens_sorted = sensitivity_df.sort_values(by="sus_advantage", ascending=True)

        bars = ax.barh(
            sens_sorted["parameter_variation"],
            sens_sorted["sus_advantage"],
            color="#16A085",
            height=0.6,
            edgecolor="black",
            linewidth=1.0,
        )
        ax.axvline(
            5.0,
            color="#C0392B",
            linestyle="--",
            linewidth=1.5,
            label="Preregistered H2 Threshold (+5.0 pts)",
        )
        ax.set_title(
            "Sensitivity Analysis: SUS Advantage of Variant under +/- 20% Behavioral Parameter Sweeps",
            fontsize=12,
            fontweight="bold",
        )
        ax.set_xlabel("SUS Advantage (Variant SUS - Baseline SUS)", fontsize=11)
        ax.set_xlim(0, max(sens_sorted["sus_advantage"].max() * 1.25, 20))
        ax.legend(fontsize=10, loc="lower right")

        for bar in bars:
            w = bar.get_width()
            ax.text(
                w + 0.3,
                bar.get_y() + bar.get_height() / 2,
                f"+{w:.1f} pts",
                va="center",
                fontsize=9,
            )

        plt.tight_layout()
        fig5_path = out_dir / "figure_sensitivity_tornado.png"
        fig.savefig(fig5_path, dpi=300)
        plt.close(fig)
        generated.append(fig5_path)

    return generated


def run_full_evaluation(
    results_parquet: Path | str = "experiments/runs/results.parquet",
    tables_dir: Path | str = "reports/tables",
    figures_dir: Path | str = "reports/figures",
) -> Dict[str, Any]:
    """Execute complete Phase 7 evaluation pipeline generating all tables and figures."""
    assert_local_only()
    p_path = Path(results_parquet)
    if not p_path.exists():
        raise FileNotFoundError(
            f"Parquet results file not found at: {p_path}. Run 'dt147 run --matrix' first."
        )

    t_dir = Path(tables_dir)
    f_dir = Path(figures_dir)
    t_dir.mkdir(parents=True, exist_ok=True)
    f_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(p_path)

    # 1. Primary Hypotheses (H1, H2, H3)
    hypotheses_df = evaluate_primary_hypotheses(df)
    h_csv = t_dir / "eval_primary_hypotheses.csv"
    hypotheses_df.to_csv(h_csv, index=False)

    # 2. Scenario Breakdown with Holm-Bonferroni
    scenario_df = compute_scenario_breakdown(df)
    s_csv = t_dir / "eval_scenario_metrics.csv"
    scenario_df.to_csv(s_csv, index=False)

    # 3. Persona Subgroups & Interaction
    subgroups_df = compute_persona_subgroup_metrics(df)
    sub_csv = t_dir / "eval_persona_subgroups.csv"
    subgroups_df.to_csv(sub_csv, index=False)

    # 4. Ablation Study
    ablation_df = compute_ablation_contributions(df)
    abl_csv = t_dir / "eval_ablation_study.csv"
    ablation_df.to_csv(abl_csv, index=False)

    # 5. Error & Escalation Breakdown
    error_df = compute_error_breakdown(df)
    err_csv = t_dir / "eval_error_breakdown.csv"
    error_df.to_csv(err_csv, index=False)

    # Escalation confusion matrix
    esc_matrix_df = compute_escalation_confusion_matrix(df)
    esc_csv = t_dir / "eval_escalation_matrix.csv"
    esc_matrix_df.to_csv(esc_csv, index=False)

    # 6. Sensitivity Sweep (+/- 20%)
    sensitivity_df = run_parameter_sensitivity_sweep()
    sens_csv = t_dir / "eval_sensitivity_analysis.csv"
    sensitivity_df.to_csv(sens_csv, index=False)

    # 7. Generate all figures
    figures = generate_evaluation_figures(
        df=df,
        hypotheses_df=hypotheses_df,
        ablation_df=ablation_df,
        subgroups_df=subgroups_df,
        sensitivity_df=sensitivity_df,
        output_dir=f_dir,
    )

    return {
        "status": "success",
        "total_trials_evaluated": len(df),
        "hypotheses_tested": len(hypotheses_df),
        "scenarios_analyzed": len(scenario_df),
        "ablation_modules": len(ablation_df),
        "sensitivity_sweeps": len(sensitivity_df),
        "tables_generated": [
            str(h_csv),
            str(s_csv),
            str(sub_csv),
            str(abl_csv),
            str(err_csv),
            str(esc_csv),
            str(sens_csv),
        ],
        "figures_generated": [str(f) for f in figures],
    }
