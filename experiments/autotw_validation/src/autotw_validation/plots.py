from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def setup_theme() -> None:
    sns.set_theme(style="whitegrid", context="talk", palette="colorblind")


def plot_rewrite(ci_df: pd.DataFrame, out_path: Path) -> None:
    setup_theme()
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)

    sns.barplot(data=ci_df, x="motif", y="mismatch_mean", hue="family", ax=axes[0])
    axes[0].set_ylabel("Projection mismatch rate")
    axes[0].set_xlabel("Motif family")
    axes[0].set_title("Rewrite soundness by motif")

    sns.barplot(data=ci_df, x="motif", y="speedup_mean", hue="family", ax=axes[1])
    axes[1].set_ylabel("Solve-time speedup (x)")
    axes[1].set_xlabel("Motif family")
    axes[1].set_title("Solve-time speedup by motif")

    handles, labels = axes[1].get_legend_handles_labels()
    axes[0].legend_.remove()
    axes[1].legend(handles, labels, title="Program family", loc="best")

    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def plot_router(router_seed_df: pd.DataFrame, out_path: Path) -> None:
    setup_theme()
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)

    sns.lineplot(
        data=router_seed_df,
        x="abstention_threshold",
        y="calibration_ece",
        hue="shift_severity",
        marker="o",
        ax=axes[0],
    )
    axes[0].set_ylabel("Calibration ECE")
    axes[0].set_xlabel("Abstention threshold")
    axes[0].set_title("Calibration under shift")

    sns.lineplot(
        data=router_seed_df,
        x="abstention_threshold",
        y="expected_runtime_regret_seconds",
        hue="shift_severity",
        marker="o",
        ax=axes[1],
    )
    axes[1].set_ylabel("Expected runtime regret (seconds)")
    axes[1].set_xlabel("Abstention threshold")
    axes[1].set_title("Regret across shift regimes")

    handles, labels = axes[1].get_legend_handles_labels()
    axes[0].legend_.remove()
    axes[1].legend(handles, labels, title="Shift severity", loc="best")

    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def plot_e2e(pareto_df: pd.DataFrame, out_path: Path) -> None:
    setup_theme()
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)

    sns.scatterplot(
        data=pareto_df,
        x="speedup_ratio_vs_baseline",
        y="task_accuracy",
        hue="family",
        style="family",
        ax=axes[0],
    )
    axes[0].set_xlabel("Speedup ratio vs baseline (x)")
    axes[0].set_ylabel("Task accuracy")
    axes[0].set_title("Speed-accuracy tradeoff")

    sns.scatterplot(
        data=pareto_df,
        x="speedup_ratio_vs_baseline",
        y="energy_consumption_kwh",
        hue="family",
        style="family",
        ax=axes[1],
    )
    axes[1].set_xlabel("Speedup ratio vs baseline (x)")
    axes[1].set_ylabel("Energy consumption (kWh)")
    axes[1].set_title("Speed-energy profile")

    handles, labels = axes[1].get_legend_handles_labels()
    axes[0].legend_.remove()
    axes[1].legend(handles, labels, title="Task family", loc="best")

    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def plot_cache_heatmap(heat_df: pd.DataFrame, out_path: Path) -> None:
    setup_theme()
    pivot = heat_df.pivot(index="boundary_density", columns="cache_budget_mb", values="runtime_regret_seconds")
    fig, ax = plt.subplots(1, 1, figsize=(8, 5), constrained_layout=True)
    sns.heatmap(pivot, annot=True, fmt=".2f", cmap="YlOrRd", cbar_kws={"label": "Runtime regret (seconds)"}, ax=ax)
    ax.set_xlabel("Cache budget (MB)")
    ax.set_ylabel("Boundary density")
    ax.set_title("Cache-boundary regret heatmap")
    fig.savefig(out_path, format="pdf")
    plt.close(fig)
