from __future__ import annotations

import numpy as np
import pandas as pd

from .simulate import bootstrap_mean_ci


def summarize_rewrite(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    agg = (
        df.groupby(["seed", "motif", "family"], as_index=False)
        .agg(
            projection_mismatch_rate=("projection_mismatch", "mean"),
            solve_time_speedup_vs_no_rewrite=("speedup_vs_no_rewrite", "mean"),
            rewrite_acceptance_rate=("accepted", "mean"),
            semantic_exactness_violation_count=("projection_mismatch", "sum"),
            motif_coverage_rate=("accepted", "mean"),
        )
    )

    table = (
        agg.groupby(["motif", "family"], as_index=False)
        .agg(
            projection_mismatch_rate=("projection_mismatch_rate", "mean"),
            projection_mismatch_rate_std=("projection_mismatch_rate", "std"),
            solve_time_speedup_vs_no_rewrite=("solve_time_speedup_vs_no_rewrite", "mean"),
            rewrite_acceptance_rate=("rewrite_acceptance_rate", "mean"),
            semantic_exactness_violation_count=("semantic_exactness_violation_count", "sum"),
            motif_coverage_rate=("motif_coverage_rate", "mean"),
        )
        .sort_values(["motif", "family"])
    )

    ci_records: list[dict[str, object]] = []
    for (motif, family), g in agg.groupby(["motif", "family"]):
        m_mean, m_low, m_high = bootstrap_mean_ci(g["projection_mismatch_rate"].tolist())
        s_mean, s_low, s_high = bootstrap_mean_ci(g["solve_time_speedup_vs_no_rewrite"].tolist())
        ci_records.append(
            {
                "motif": motif,
                "family": family,
                "mismatch_mean": m_mean,
                "mismatch_ci_low": m_low,
                "mismatch_ci_high": m_high,
                "speedup_mean": s_mean,
                "speedup_ci_low": s_low,
                "speedup_ci_high": s_high,
            }
        )
    ci = pd.DataFrame(ci_records)

    sensitivity = (
        agg.groupby(["seed", "family"], as_index=False)
        .agg(acceptance_rate=("rewrite_acceptance_rate", "mean"), mismatch_rate=("projection_mismatch_rate", "mean"))
    )

    return table, ci, sensitivity


def _ece(conf: np.ndarray, correct: np.ndarray, n_bins: int = 10) -> float:
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = max(len(conf), 1)
    for i in range(n_bins):
        lo, hi = bins[i], bins[i + 1]
        mask = (conf >= lo) & (conf < hi if i < n_bins - 1 else conf <= hi)
        if np.any(mask):
            bin_acc = np.mean(correct[mask])
            bin_conf = np.mean(conf[mask])
            ece += np.abs(bin_acc - bin_conf) * (np.sum(mask) / n)
    return float(ece)


def summarize_router(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    grouped = (
        df.groupby(["seed", "shift_severity", "abstention_threshold"], as_index=False)
        .agg(
            expected_runtime_regret_seconds=("regret", "mean"),
            abstention_rate=("abstain", "mean"),
            exactness_violation_count=("exactness_violation", "sum"),
            coverage_under_shift=("abstain", lambda s: float(1.0 - np.mean(s))),
        )
    )

    ece_rows: list[dict[str, object]] = []
    for (seed, severity, threshold), g in df.groupby(["seed", "shift_severity", "abstention_threshold"]):
        ece_rows.append(
            {
                "seed": seed,
                "shift_severity": severity,
                "abstention_threshold": threshold,
                "calibration_ece": _ece(g["confidence"].to_numpy(), g["route_correct"].to_numpy()),
            }
        )
    ece = pd.DataFrame(ece_rows)
    merged = grouped.merge(ece, on=["seed", "shift_severity", "abstention_threshold"], how="left")

    table = (
        merged.groupby(["shift_severity", "abstention_threshold"], as_index=False)
        .agg(
            expected_runtime_regret_seconds=("expected_runtime_regret_seconds", "mean"),
            expected_runtime_regret_seconds_std=("expected_runtime_regret_seconds", "std"),
            abstention_rate=("abstention_rate", "mean"),
            calibration_ece=("calibration_ece", "mean"),
            exactness_violation_count=("exactness_violation_count", "sum"),
            coverage_under_shift=("coverage_under_shift", "mean"),
        )
    )

    regret_decomp = (
        df.groupby(["seed", "shift_severity", "abstain"], as_index=False)
        .agg(mean_regret=("regret", "mean"), n=("regret", "size"))
        .sort_values(["seed", "shift_severity", "abstain"])
    )

    return table, merged, regret_decomp


def summarize_e2e(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    agg = (
        df.groupby(["seed", "family", "rewrite_refresh_interval", "router_update_interval", "training_batch_size"], as_index=False)
        .agg(
            speedup_ratio_vs_baseline=("speedup", "mean"),
            task_accuracy=("accuracy", "mean"),
            exactness_violation_count=("exactness_violation", "sum"),
            training_wall_clock_hours=("train_hours", "mean"),
            energy_consumption_kwh=("energy_kwh", "mean"),
        )
    )

    table = (
        agg.groupby(["family", "rewrite_refresh_interval", "router_update_interval", "training_batch_size"], as_index=False)
        .agg(
            speedup_ratio_vs_baseline=("speedup_ratio_vs_baseline", "mean"),
            speedup_ratio_vs_baseline_std=("speedup_ratio_vs_baseline", "std"),
            task_accuracy=("task_accuracy", "mean"),
            task_accuracy_std=("task_accuracy", "std"),
            exactness_violation_count=("exactness_violation_count", "sum"),
            training_wall_clock_hours=("training_wall_clock_hours", "mean"),
            energy_consumption_kwh=("energy_consumption_kwh", "mean"),
        )
    )

    failure = agg[(agg["task_accuracy"] < 0.85) | (agg["exactness_violation_count"] > 0)]

    pareto = agg[["seed", "family", "speedup_ratio_vs_baseline", "task_accuracy", "energy_consumption_kwh"]].copy()

    return table, failure, pareto


def summarize_cache(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    table = (
        df.groupby(["boundary_density", "cache_budget_mb", "reuse_guard_margin"], as_index=False)
        .agg(
            cache_hit_rate=("cache_hit_rate", "mean"),
            runtime_regret_seconds=("runtime_regret_seconds", "mean"),
            cache_invalid_exactness_violations=("cache_invalid_exactness_violations", "sum"),
            abstention_trigger_rate=("abstention_trigger_rate", "mean"),
        )
        .sort_values(["boundary_density", "cache_budget_mb", "reuse_guard_margin"])
    )

    heatmap = (
        table.groupby(["boundary_density", "cache_budget_mb"], as_index=False)
        .agg(runtime_regret_seconds=("runtime_regret_seconds", "mean"))
    )
    return table, heatmap
