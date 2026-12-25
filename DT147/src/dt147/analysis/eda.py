"""Exploratory Data Analysis (EDA) module for DT147.

Analyzes persona demographic distributions against empirical paper marginals (Table 5),
scenario catalog difficulty and risk distributions (Table 6), and generates publication-grade
figures and summary tables.
"""

from pathlib import Path
from typing import Any, Dict, List

import matplotlib

# Set non-interactive backend for headless execution and CI
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402

from dt147.personas.generator import RARE_CATEGORIES, PersonaGenerator  # noqa: E402
from dt147.scenarios.catalog import SCENARIOS_CATALOG  # noqa: E402
from dt147.utils.guards import assert_local_only  # noqa: E402
from dt147.utils.seed import set_global_seed  # noqa: E402


def compute_persona_eda(
    table5_path: Path | str = "data/raw/paper_tables/table5_demographics.csv",
    sample_size: int = 60,
    seed: int = 2026,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute persona demographic distributions vs Table 5 empirical marginals.

    Returns:
        tuple[pd.DataFrame, pd.DataFrame]:
            - Demographic comparison DataFrame
            - Imbalance & rare category analysis DataFrame
    """
    assert_local_only()
    set_global_seed(seed)
    gen = PersonaGenerator(table5_path=table5_path, age_normalized=True)
    personas = gen.generate_stratified_sample(n=sample_size, seed=seed, ensure_rare_groups=True)

    # Load Table 5 reference
    t5_df = pd.read_csv(table5_path)

    # Convert personas to DataFrame
    p_data: List[Dict[str, Any]] = [p.model_dump() for p in personas]
    synth_df = pd.DataFrame(p_data)

    records: List[Dict[str, Any]] = []

    # Mapping of variable names in Table 5 to Persona fields
    var_map = {
        "age": "age_band",
        "gender": "gender",
        "education": "education",
        "socioeconomic": "employment",
        "hours_work_school": "hours_work_school",
        "hours_other": "hours_other",
        "has_caregiver": "has_caregiver",
        "support_sufficient": "support_sufficient",
        "need_caregiver": "need_caregiver",
    }

    for var_paper, field_name in var_map.items():
        var_subset = t5_df[t5_df["variable"] == var_paper]
        for _, row in var_subset.iterrows():
            cat_paper = str(row["category_as_printed"])
            cat_eval = "18-24" if (var_paper == "age" and cat_paper == "18-34") else cat_paper

            paper_n = int(row["n"])
            paper_pct = float(row["percent_as_printed"])

            # Compute synthetic count and percentage
            series = synth_df[field_name].dropna()
            total_valid = len(series)
            synth_n = int((series == cat_eval).sum())
            synth_pct = round((synth_n / total_valid * 100.0), 2) if total_valid > 0 else 0.0
            diff_pct = round(synth_pct - paper_pct, 2)

            records.append(
                {
                    "variable": var_paper,
                    "category": cat_eval,
                    "category_as_printed": cat_paper,
                    "paper_n": paper_n,
                    "paper_pct": paper_pct,
                    "synth_n": synth_n,
                    "synth_pct": synth_pct,
                    "diff_pct": diff_pct,
                    "sample_size": total_valid,
                }
            )

    demo_df = pd.DataFrame(records)

    # Imbalance analysis
    rev_var_map = {v: k for k, v in var_map.items()}
    imbalance_records: List[Dict[str, Any]] = []
    for var, rare_cats in RARE_CATEGORIES.items():
        field = var_map.get(var, var)
        paper_var_key = rev_var_map.get(var, var)
        for cat in rare_cats:
            paper_row = demo_df[
                (demo_df["variable"] == paper_var_key) & (demo_df["category"] == cat)
            ]
            paper_pct = paper_row["paper_pct"].values[0] if not paper_row.empty else 0.0
            paper_n = paper_row["paper_n"].values[0] if not paper_row.empty else 0
            synth_count = (synth_df[field] == cat).sum()

            imbalance_records.append(
                {
                    "variable": paper_var_key,
                    "category": cat,
                    "paper_n": paper_n,
                    "paper_pct": paper_pct,
                    "is_rare_category": True,
                    "synthetic_count_n60": int(synth_count),
                    "stratified_oversampling_status": (
                        "guaranteed_min_1" if synth_count >= 1 else "absent"
                    ),
                }
            )

    imbalance_df = pd.DataFrame(imbalance_records)
    return demo_df, imbalance_df


def compute_scenario_eda(
    table6_path: Path | str = "data/raw/paper_tables/table6_needs.csv",
) -> pd.DataFrame:
    """Analyze scenario catalog complexity, difficulty, and risk distributions."""
    assert_local_only()
    t6_df = pd.read_csv(table6_path) if Path(table6_path).exists() else None

    records: List[Dict[str, Any]] = []
    risk_weight = {"critical": 4, "high": 3, "medium": 2, "low": 1}

    for scn in SCENARIOS_CATALOG:
        ask_imm = 0.0
        ask_search = 0.0
        if t6_df is not None:
            match = t6_df[t6_df["item"] == scn.question_code]
            if not match.empty:
                ask_imm = float(match["ask_immediately_pct"].iloc[0])
                ask_search = float(match["ask_after_search_pct"].iloc[0])

        num_steps = len(scn.correct_steps)
        num_failures = len(scn.common_failure_points)
        rw = risk_weight.get(scn.risk_level, 2)

        # Composite difficulty score: (steps * 0.4) + (failures * 0.4) + (risk * 0.2)
        difficulty_score = round(num_steps * 0.4 + num_failures * 0.4 + rw * 0.2, 2)

        records.append(
            {
                "scenario_id": scn.id,
                "name": scn.name,
                "question_code": scn.question_code,
                "rank_in_paper": scn.rank_in_paper,
                "category": scn.category,
                "risk_level": scn.risk_level,
                "assistance_needed_pct": scn.assistance_needed_pct,
                "ask_immediately_pct": ask_imm,
                "ask_after_search_pct": ask_search,
                "num_correct_steps": num_steps,
                "num_failure_points": num_failures,
                "difficulty_score": difficulty_score,
            }
        )

    return pd.DataFrame(records)


def generate_eda_figures(
    demo_df: pd.DataFrame,
    scenario_df: pd.DataFrame,
    table6_path: Path | str = "data/raw/paper_tables/table6_needs.csv",
    output_dir: Path | str = "reports/figures",
) -> List[Path]:
    """Generate publication-ready visualization figures for EDA."""
    assert_local_only()
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    generated_figures: List[Path] = []

    # Modern visual aesthetic styling
    sns.set_theme(style="whitegrid", font="sans-serif")

    # Figure 1: Demographic comparison (Synthetic N=60 vs Paper Table 5)
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    vars_to_plot = [
        ("age", "Age Distribution", axes[0, 0]),
        ("gender", "Gender Distribution", axes[0, 1]),
        ("education", "Education Level", axes[1, 0]),
        ("socioeconomic", "Employment / Socioeconomic", axes[1, 1]),
    ]

    for var, title, ax in vars_to_plot:
        sub = demo_df[demo_df["variable"] == var].copy()
        if sub.empty:
            continue

        x = np.arange(len(sub))
        width = 0.35

        ax.bar(x - width / 2, sub["paper_pct"], width, label="Paper (Table 5)", color="#4A90E2")
        ax.bar(
            x + width / 2,
            sub["synth_pct"],
            width,
            label="Synthetic (N=60)",
            color="#E74C3C",
            alpha=0.85,
        )

        ax.set_title(title, fontsize=12, fontweight="bold", pad=8)
        ax.set_ylabel("Percentage (%)", fontsize=10)
        ax.set_xticks(x)
        ax.set_xticklabels(sub["category"], rotation=25, ha="right", fontsize=9)
        ax.legend(fontsize=9, loc="upper right")
        ax.set_ylim(0, max(sub["paper_pct"].max(), sub["synth_pct"].max()) * 1.25)

    plt.tight_layout()
    fig1_path = out_dir / "figure_persona_demographics.png"
    fig.savefig(fig1_path, dpi=300)
    plt.close(fig)
    generated_figures.append(fig1_path)

    # Figure 2: Scenario Difficulty vs Assistance Needed
    fig, ax = plt.subplots(figsize=(10, 6))
    risk_colors = {
        "critical": "#D9534F",
        "high": "#F0AD4E",
        "medium": "#5BC0DE",
        "low": "#5CB85C",
    }

    for _, row in scenario_df.iterrows():
        color = risk_colors.get(str(row["risk_level"]), "#999999")
        size = row["num_failure_points"] * 80 + 100
        ax.scatter(
            row["num_correct_steps"],
            row["assistance_needed_pct"],
            s=size,
            color=color,
            alpha=0.8,
            edgecolors="black",
            linewidth=1.2,
        )
        ax.annotate(
            f"{row['scenario_id']} ({row['question_code']})",
            (row["num_correct_steps"], row["assistance_needed_pct"]),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=9,
            fontweight="semibold",
        )

    # Custom legend for risk levels
    legend_handles = [
        plt.Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            label=lvl.capitalize(),
            markerfacecolor=col,
            markersize=10,
        )
        for lvl, col in risk_colors.items()
    ]
    ax.legend(handles=legend_handles, title="Risk Level", loc="lower right", frameon=True)

    ax.set_title(
        "Scenario Complexity: Assistance Needed (%) vs Step Count", fontsize=13, fontweight="bold"
    )
    ax.set_xlabel("Number of Correct Steps (Procedural Complexity)", fontsize=11)
    ax.set_ylabel("Assistance Needed (% in Sein et al. Table 6)", fontsize=11)
    ax.set_ylim(40, 95)
    ax.set_xlim(2.5, 6.5)

    plt.tight_layout()
    fig2_path = out_dir / "figure_scenario_difficulty_risk.png"
    fig.savefig(fig2_path, dpi=300)
    plt.close(fig)
    generated_figures.append(fig2_path)

    # Figure 3: Full Table 6 Needs Ranking from Sein et al. (2026)
    t6_p = Path(table6_path)
    if t6_p.exists():
        t6_full = pd.read_csv(t6_p)
        t6_sorted = t6_full.sort_values(by="assistance_needed_pct", ascending=True)

        fig, ax = plt.subplots(figsize=(11, 8))
        eval_codes = set(scenario_df["question_code"])
        bar_colors = ["#D9534F" if item in eval_codes else "#95A5A6" for item in t6_sorted["item"]]

        bars = ax.barh(
            t6_sorted["short_description"] + " (" + t6_sorted["item"] + ")",
            t6_sorted["assistance_needed_pct"],
            color=bar_colors,
            height=0.7,
        )

        ax.set_title(
            "Cybersecurity Support Needs Ranking (Sein et al. 2026, Table 6, n=147)\n"
            "Red = Selected in DT147 Evaluation Scenarios (n=10), Gray = Other Survey Items",
            fontsize=12,
            fontweight="bold",
        )
        ax.set_xlabel("Assistance Needed Percentage (%)", fontsize=11)
        ax.set_xlim(0, 100)

        # Annotate percentages at bar ends
        for bar in bars:
            width = bar.get_width()
            ax.text(
                width + 1,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.1f}%",
                va="center",
                fontsize=8.5,
            )

        plt.tight_layout()
        fig3_path = out_dir / "figure_needs_ranking_paper.png"
        fig.savefig(fig3_path, dpi=300)
        plt.close(fig)
        generated_figures.append(fig3_path)

    return generated_figures


def run_eda(
    tables_dir: Path | str = "reports/tables",
    figures_dir: Path | str = "reports/figures",
    table5_path: Path | str = "data/raw/paper_tables/table5_demographics.csv",
    table6_path: Path | str = "data/raw/paper_tables/table6_needs.csv",
    seed: int = 2026,
) -> Dict[str, Any]:
    """Execute the complete EDA pipeline, generating tables and figures.

    Returns:
        Dict[str, Any]: Execution summary with record counts and file paths.
    """
    assert_local_only()
    t_dir = Path(tables_dir)
    f_dir = Path(figures_dir)
    t_dir.mkdir(parents=True, exist_ok=True)
    f_dir.mkdir(parents=True, exist_ok=True)

    # 1. Persona EDA
    demo_df, imbalance_df = compute_persona_eda(table5_path=table5_path, seed=seed)
    demo_csv = t_dir / "eda_persona_demographics.csv"
    imbalance_csv = t_dir / "eda_imbalance_report.csv"
    demo_df.to_csv(demo_csv, index=False)
    imbalance_df.to_csv(imbalance_csv, index=False)

    # 2. Scenario EDA
    scenario_df = compute_scenario_eda(table6_path=table6_path)
    scenario_csv = t_dir / "eda_scenario_distribution.csv"
    scenario_df.to_csv(scenario_csv, index=False)

    # 3. Figures
    figures = generate_eda_figures(
        demo_df=demo_df,
        scenario_df=scenario_df,
        table6_path=table6_path,
        output_dir=f_dir,
    )

    return {
        "status": "success",
        "persona_variables_analyzed": int(demo_df["variable"].nunique()),
        "scenarios_analyzed": len(scenario_df),
        "imbalance_records": len(imbalance_df),
        "tables_generated": [str(demo_csv), str(imbalance_csv), str(scenario_csv)],
        "figures_generated": [str(f) for f in figures],
    }
