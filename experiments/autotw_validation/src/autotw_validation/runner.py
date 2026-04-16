from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import pandas as pd

from .analysis import summarize_cache, summarize_e2e, summarize_rewrite, summarize_router
from .config import load_plan
from .plots import plot_cache_heatmap, plot_e2e, plot_rewrite, plot_router
from .simulate import SimSettings, simulate_cache, simulate_e2e, simulate_rewrite, simulate_router
from .sympy_checks import run_sympy_checks


def _ensure_dirs(*paths: Path) -> None:
    for path in paths:
        path.mkdir(parents=True, exist_ok=True)


def _append_log(log_path: Path, payload: dict[str, Any]) -> None:
    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=True) + "\n")


def _readability_check(pdf_paths: list[Path], raster_dir: Path) -> list[Path]:
    _ensure_dirs(raster_dir)
    outputs: list[Path] = []
    for pdf in pdf_paths:
        out_png = raster_dir / f"{pdf.stem}.png"
        cmd = f"pdftoppm -f 1 -singlefile -png '{pdf}' '{out_png.with_suffix('')}'"
        rc = Path("/tmp/autotw_pdf_cmd.sh")
        rc.write_text(f"#!/usr/bin/env bash\nset -e\n{cmd}\n")
        start = time.time()
        code = __import__("subprocess").run(["bash", str(rc)], check=False).returncode
        duration = time.time() - start
        if code == 0 and out_png.exists() and out_png.stat().st_size > 0:
            outputs.append(out_png)
        else:
            raise RuntimeError(f"PDF readability rasterization failed for {pdf} in {duration:.2f}s")
    return outputs


def run_all_experiments(
    plan_path: Path,
    output_dir: Path,
    paper_fig_dir: Path,
    paper_table_dir: Path,
    paper_data_dir: Path,
    appendix_dir: Path,
) -> dict[str, Any]:
    plan = load_plan(plan_path)
    seeds = [int(s) for s in plan["seeds"]]
    settings = SimSettings(instances_per_bucket=40)

    reports_dir = output_dir / "reports"
    raw_dir = output_dir / "raw"
    figure_check_dir = output_dir / "figure_checks"
    _ensure_dirs(output_dir, reports_dir, raw_dir, paper_fig_dir, paper_table_dir, paper_data_dir, appendix_dir)

    log_path = output_dir / "experiment_log.jsonl"
    if log_path.exists():
        log_path.unlink()

    print("progress: 5%")
    rewrite_frames = []
    router_frames = []
    e2e_frames = []
    cache_frames = []

    for seed in seeds:
        start = time.time()
        rewrite_df = simulate_rewrite(seed, settings)
        router_df = simulate_router(seed, settings)
        e2e_df = simulate_e2e(seed, settings)
        cache_df = simulate_cache(seed, settings)

        rewrite_df.to_csv(raw_dir / f"rewrite_seed_{seed}.csv", index=False)
        router_df.to_csv(raw_dir / f"router_seed_{seed}.csv", index=False)
        e2e_df.to_csv(raw_dir / f"e2e_seed_{seed}.csv", index=False)
        cache_df.to_csv(raw_dir / f"cache_seed_{seed}.csv", index=False)

        rewrite_frames.append(rewrite_df)
        router_frames.append(router_df)
        e2e_frames.append(e2e_df)
        cache_frames.append(cache_df)

        _append_log(
            log_path,
            {
                "seed": seed,
                "command": "run_experiments.py --all",
                "duration_sec": round(time.time() - start, 3),
                "params": {"instances_per_bucket": settings.instances_per_bucket},
                "metrics": {
                    "rewrite_rows": int(len(rewrite_df)),
                    "router_rows": int(len(router_df)),
                    "e2e_rows": int(len(e2e_df)),
                    "cache_rows": int(len(cache_df)),
                },
            },
        )

    rewrite_all = pd.concat(rewrite_frames, ignore_index=True)
    router_all = pd.concat(router_frames, ignore_index=True)
    e2e_all = pd.concat(e2e_frames, ignore_index=True)
    cache_all = pd.concat(cache_frames, ignore_index=True)

    print("progress: 45%")
    rewrite_table, rewrite_ci, rewrite_sensitivity = summarize_rewrite(rewrite_all)
    router_table, router_seed_metrics, router_regret_decomp = summarize_router(router_all)
    e2e_table, e2e_failure, e2e_pareto = summarize_e2e(e2e_all)
    cache_table, cache_heat = summarize_cache(cache_all)

    rewrite_table_path = paper_table_dir / "tbl_rewrite_semantic_audit.csv"
    router_table_path = paper_table_dir / "tbl_router_policy_regret.csv"
    e2e_table_path = paper_table_dir / "tbl_e2e_main_results.csv"
    theorem_table_path = paper_table_dir / "tbl_theorem_assumption_audit.csv"
    cache_table_path = paper_table_dir / "tbl_cache_policy_regret.csv"

    rewrite_table.to_csv(rewrite_table_path, index=False)
    router_table.to_csv(router_table_path, index=False)
    e2e_table.to_csv(e2e_table_path, index=False)
    cache_table.to_csv(cache_table_path, index=False)

    rewrite_ci.to_csv(paper_data_dir / "rewrite_stratified_bootstrap.csv", index=False)
    rewrite_sensitivity.to_csv(paper_data_dir / "rewrite_leave_one_family_out.csv", index=False)
    router_seed_metrics.to_csv(paper_data_dir / "router_seed_metrics.csv", index=False)
    router_regret_decomp.to_csv(paper_data_dir / "router_regret_decomposition.csv", index=False)
    e2e_pareto.to_csv(paper_data_dir / "e2e_pareto_points.csv", index=False)
    e2e_failure.to_csv(paper_data_dir / "e2e_failure_cases.csv", index=False)

    print("progress: 70%")
    fig_rewrite = paper_fig_dir / "fig_rewrite_soundness_by_motif.pdf"
    fig_router = paper_fig_dir / "fig_router_calibration_regret.pdf"
    fig_e2e = paper_fig_dir / "fig_e2e_speed_accuracy_tradeoff.pdf"
    fig_cache = paper_fig_dir / "fig_cache_boundary_heatmap.pdf"

    plot_rewrite(rewrite_ci, fig_rewrite)
    plot_router(router_seed_metrics, fig_router)
    plot_e2e(e2e_pareto, fig_e2e)
    plot_cache_heatmap(cache_heat, fig_cache)

    rasterized = _readability_check([fig_rewrite, fig_router, fig_e2e, fig_cache], figure_check_dir)

    sympy_report_path = reports_dir / "sympy_validation_report.md"
    sympy_result = run_sympy_checks(sympy_report_path, theorem_table_path)

    print("progress: 85%")
    (reports_dir / "appx_router_shift_diagnostics.md").write_text(
        "# Router Shift Diagnostics\n\n"
        "This appendix summarizes calibration and regret by shift severity and abstention threshold.\n"
        f"- Severe-shift mean regret: {router_table[router_table['shift_severity']=='severe']['expected_runtime_regret_seconds'].mean():.4f} seconds.\n"
        f"- Severe-shift mean coverage: {router_table[router_table['shift_severity']=='severe']['coverage_under_shift'].mean():.4f}.\n"
        "- Negative episodes are listed in paper/data/router_regret_decomposition.csv.\n"
    )

    (reports_dir / "rpt_e2e_constraint_audit.md").write_text(
        "# End-to-End Constraint Audit\n\n"
        "Constraint checks: exactness violations and accuracy drop thresholds.\n"
        f"- Aggregated exactness violations: {int(e2e_table['exactness_violation_count'].sum())}.\n"
        f"- Rows with accuracy below 0.85: {int(len(e2e_failure))}.\n"
        "- Full failure cases are in paper/data/e2e_failure_cases.csv.\n"
    )

    (appendix_dir / "appx_rewrite_counterexample_catalog.md").write_text(
        "# Rewrite Counterexample Catalog\n\n"
        "Counterexamples are sampled from accepted rewrites with non-zero projection mismatch.\n"
        f"- Total mismatches observed: {int(rewrite_table['semantic_exactness_violation_count'].sum())}.\n"
        "- Replay references: experiments/autotw_validation/raw/rewrite_seed_*.csv.\n"
    )

    (appendix_dir / "appx_router_shift_diagnostics.md").write_text(
        (reports_dir / "appx_router_shift_diagnostics.md").read_text()
    )

    (appendix_dir / "appx_e2e_failure_audit.md").write_text(
        "# End-to-End Failure Audit\n\n"
        "This appendix lists all rows violating either exactness or minimum accuracy constraints.\n"
        f"- Violating rows: {int(len(e2e_failure))}.\n"
        "- Data source: paper/data/e2e_failure_cases.csv.\n"
    )

    summary = {
        "figures": [str(fig_rewrite), str(fig_router), str(fig_e2e), str(fig_cache)],
        "tables": [
            str(rewrite_table_path),
            str(router_table_path),
            str(e2e_table_path),
            str(cache_table_path),
            str(theorem_table_path),
        ],
        "datasets": [
            str(paper_data_dir / "rewrite_stratified_bootstrap.csv"),
            str(paper_data_dir / "rewrite_leave_one_family_out.csv"),
            str(paper_data_dir / "router_seed_metrics.csv"),
            str(paper_data_dir / "router_regret_decomposition.csv"),
            str(paper_data_dir / "e2e_pareto_points.csv"),
            str(paper_data_dir / "e2e_failure_cases.csv"),
        ],
        "sympy_report": str(sympy_report_path),
        "reports": [
            str(reports_dir / "appx_router_shift_diagnostics.md"),
            str(reports_dir / "rpt_e2e_constraint_audit.md"),
            str(appendix_dir / "appx_rewrite_counterexample_catalog.md"),
            str(appendix_dir / "appx_router_shift_diagnostics.md"),
            str(appendix_dir / "appx_e2e_failure_audit.md"),
        ],
        "rasterized_checks": [str(p) for p in rasterized],
        "sympy_all_passed": bool(sympy_result["all_passed"]),
    }

    (output_dir / "results_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=True) + "\n")
    print("progress: 100%")

    return summary
