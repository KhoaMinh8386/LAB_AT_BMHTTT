"""Experiment matrix runner executing controlled factorial trials across seeds."""

import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd
import yaml

from dt147.guides.baseline import BaseGuide, BaselineGuide, NullVariantGuide
from dt147.guides.variant import RoleAwareGuide
from dt147.personas.generator import PersonaGenerator
from dt147.scenarios.catalog import SCENARIOS_CATALOG, TaskScenario
from dt147.simulation.sus_model import SimulatedSUSModel
from dt147.simulation.usability_sim import UsabilitySimulator
from dt147.utils.guards import assert_local_only
from dt147.utils.hardware import record_environment
from dt147.utils.logging import JsonlLogger, get_git_sha
from dt147.utils.seed import set_global_seed
from dt147.utils.timing import Timer


def build_guide_registry() -> Dict[str, BaseGuide]:
    """Instantiate available guide conditions including baseline, variant, and ablation variants."""
    assert_local_only()
    return {
        "baseline": BaselineGuide(),
        "null_variant": NullVariantGuide(),
        "variant": RoleAwareGuide(),
        "variant_ablate_scripts": RoleAwareGuide(
            name="variant_ablate_scripts",
            has_communication_scripts=False,
        ),
        "variant_ablate_escalation": RoleAwareGuide(
            name="variant_ablate_escalation",
            has_escalation_decision_tree=False,
        ),
        "variant_ablate_privacy": RoleAwareGuide(
            name="variant_ablate_privacy",
            has_privacy_verification_protocol=False,
        ),
        "variant_ablate_self_reliance": RoleAwareGuide(
            name="variant_ablate_self_reliance",
            has_self_reliance_keywords=False,
        ),
        "variant_ablate_reverification": RoleAwareGuide(
            name="variant_ablate_reverification",
            has_reverification_step=False,
        ),
    }


def run_experiment_matrix(
    matrix_config_path: Path | str = "configs/experiment_matrix.yaml",
    output_dir: Path | str = "experiments/runs",
    seeds_mode: str = "primary",  # "primary" (3 seeds: 13, 42, 2026) or "all" (10 seeds)
    override_seeds: Optional[List[int]] = None,
    progress_callback: Optional[Any] = None,
) -> Dict[str, Any]:
    """Execute complete controlled experiment matrix across seeds and record reproducible artifacts.

    Args:
        matrix_config_path: Path to YAML matrix configuration.
        output_dir: Root directory to store experiment runs.
        seeds_mode: 'primary' uses 3 core seeds; 'all' uses extended 10 seeds.
        override_seeds: Optional explicit list of seeds.
        progress_callback: Optional callback receiving (completed, total) count.

    Returns:
        Dict[str, Any]: Summary dictionary with run_id, record counts, and metrics.
    """
    assert_local_only()
    cfg_p = Path(matrix_config_path)
    if not cfg_p.exists():
        raise FileNotFoundError(f"Matrix config not found at: {cfg_p}")

    with open(cfg_p, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    mat_cfg = config.get("matrix", {})
    guide_names: List[str] = mat_cfg.get("guides", ["baseline", "variant", "null_variant"])
    guide_registry = build_guide_registry()

    # Determine seeds
    if override_seeds:
        seeds = override_seeds
    elif seeds_mode == "all":
        primary = mat_cfg.get("seeds", {}).get("primary", [13, 42, 2026])
        extended = mat_cfg.get("seeds", {}).get("extended", [7, 21, 99, 123, 314, 555, 777])
        seeds = primary + extended
    else:
        seeds = mat_cfg.get("seeds", {}).get("primary", [13, 42, 2026])

    # Sample sizes
    sample_sizes = mat_cfg.get("sample_sizes", {})
    n_personas: int = sample_sizes.get("n_personas", 60)
    n_scenarios: int = sample_sizes.get("n_scenarios", 10)
    scenarios: List[TaskScenario] = SCENARIOS_CATALOG[:n_scenarios]

    # Initialize run identifier and output artifact directory
    now_str = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    run_id = f"matrix_run_{now_str}"
    run_dir = Path(output_dir) / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    # 1. Record snapshot of config
    with open(run_dir / "config.snapshot.yaml", "w", encoding="utf-8") as f:
        yaml.dump(config, f, sort_keys=False)

    # 2. Record git commit SHA
    git_sha = get_git_sha()
    with open(run_dir / "git_sha.txt", "w", encoding="utf-8") as f:
        f.write(f"{git_sha}\n")

    # 3. Record environment and hardware specifications
    record_environment(run_dir)

    # 4. Initialize structured JSONL logger
    logger = JsonlLogger(
        run_id=run_id, log_path=run_dir / "log.jsonl", config=config, git_sha=git_sha
    )
    logger.log(
        "experiment_started",
        data={
            "run_id": run_id,
            "seeds": seeds,
            "guides": guide_names,
            "n_personas": n_personas,
            "n_scenarios": n_scenarios,
        },
    )

    total_trials = len(seeds) * len(guide_names) * n_personas * len(scenarios)
    completed_trials = 0
    records: List[Dict[str, Any]] = []

    simulator = UsabilitySimulator()
    sus_model = SimulatedSUSModel()
    gen = PersonaGenerator()

    # Track timing
    with Timer("full_experiment_matrix") as timer:
        for seed_idx, seed in enumerate(seeds, start=1):
            set_global_seed(seed)
            # Generate stratified personas for this seed
            personas = gen.generate_stratified_sample_n60(seed=seed)
            if len(personas) > n_personas:
                personas = personas[:n_personas]

            logger.log(
                "seed_started",
                data={"seed": seed, "seed_index": seed_idx, "total_seeds": len(seeds)},
            )

            for g_name in guide_names:
                guide = guide_registry.get(g_name)
                if not guide:
                    continue

                for p in personas:
                    for scn in scenarios:
                        trial_id = f"{run_id}-S{seed}-{g_name}-{p.id}-{scn.id}"
                        trial_res = simulator.run_trial(
                            persona=p,
                            scenario=scn,
                            guide=guide,
                            run_id=trial_id,
                            seed=seed,
                        )
                        sus_res = sus_model.generate_sus(trial_res, seed=seed)

                        records.append(
                            {
                                "run_id": run_id,
                                "seed": seed,
                                "guide_name": g_name,
                                "persona_id": p.id,
                                "scenario_id": scn.id,
                                "role": p.role,
                                "age_band": p.age_band,
                                "gender": p.gender,
                                "education": p.education,
                                "employment": p.employment,
                                "digital_skill": p.digital_skill,
                                "security_anxiety": p.security_anxiety,
                                "trust_in_supporter": p.trust_in_supporter,
                                "has_caregiver": p.has_caregiver,
                                "is_oversampled": p.is_oversampled,
                                "scenario_name": scn.name,
                                "question_code": scn.question_code,
                                "risk_level": scn.risk_level,
                                "rank_in_paper": scn.rank_in_paper,
                                "assistance_needed_pct": scn.assistance_needed_pct,
                                "strict_task_success": trial_res.strict_task_success,
                                "lenient_task_success": trial_res.lenient_task_success,
                                "completion_status": trial_res.completion_status,
                                "total_time_sec": trial_res.total_time_sec,
                                "error_count": trial_res.error_count,
                                "failure_points_count": len(trial_res.failure_points_encountered),
                                "escalation_appropriateness": trial_res.escalation_appropriateness,
                                "sus_score": sus_res.sus_score,
                                "sus_adjective": sus_res.adjective_rating,
                                "guide_quality_score": guide.quality_score,
                                "data_origin": "synthetic",
                            }
                        )

                        completed_trials += 1
                        if progress_callback and (
                            completed_trials % 500 == 0 or completed_trials == total_trials
                        ):
                            progress_callback(completed_trials, total_trials)

    # 5. Write timing.json
    timing_data = {
        "run_id": run_id,
        "start_time": timer.start_time,
        "end_time": timer.end_time,
        "elapsed_seconds": round(timer.elapsed_seconds, 3),
        "total_trials": total_trials,
        "avg_time_per_trial_ms": (
            round((timer.elapsed_seconds / total_trials) * 1000.0, 3) if total_trials > 0 else 0.0
        ),
    }
    with open(run_dir / "timing.json", "w", encoding="utf-8") as f:
        yaml.safe_dump(timing_data, f, sort_keys=False)

    # 6. Save results to DataFrame and write results.parquet
    df = pd.DataFrame(records)
    parquet_path = run_dir / "results.parquet"
    df.to_parquet(parquet_path, index=False)

    # Also keep a pointer/copy at root of experiments/runs/results.parquet for downstream phases
    root_parquet = Path(output_dir) / "results.parquet"
    shutil.copyfile(parquet_path, root_parquet)

    logger.log(
        "experiment_completed",
        data={
            "run_id": run_id,
            "total_trials": total_trials,
            "elapsed_seconds": timing_data["elapsed_seconds"],
            "parquet_file": str(parquet_path),
        },
    )

    # Compute key summary indicators
    baseline_sub = df[df["guide_name"] == "baseline"]
    variant_sub = df[df["guide_name"] == "variant"]

    summary: Dict[str, Any] = {
        "run_id": run_id,
        "run_dir": str(run_dir),
        "parquet_path": str(parquet_path),
        "total_trials": total_trials,
        "seeds_evaluated": seeds,
        "guides_evaluated": guide_names,
        "n_personas": n_personas,
        "n_scenarios": len(scenarios),
        "elapsed_seconds": timing_data["elapsed_seconds"],
        "baseline_strict_success_pct": (
            round(float(baseline_sub["strict_task_success"].mean() * 100.0), 2)
            if not baseline_sub.empty
            else 0.0
        ),
        "variant_strict_success_pct": (
            round(float(variant_sub["strict_task_success"].mean() * 100.0), 2)
            if not variant_sub.empty
            else 0.0
        ),
        "baseline_mean_sus": (
            round(float(baseline_sub["sus_score"].mean()), 2) if not baseline_sub.empty else 0.0
        ),
        "variant_mean_sus": (
            round(float(variant_sub["sus_score"].mean()), 2) if not variant_sub.empty else 0.0
        ),
        "status": "success",
    }

    return summary
