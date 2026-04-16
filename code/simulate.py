from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np
import pandas as pd


MOTIFS = ["chain", "tree", "grid", "clique", "mixed"]
SHIFT_SEVERITIES = ["mild", "moderate", "severe"]
TASK_FAMILIES = ["mnist_sumk", "formula_eval", "sudoku4x4", "ordering", "counting", "shortest_path"]


@dataclass(frozen=True)
class SimSettings:
    instances_per_bucket: int = 80


def _rng(seed: int, offset: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([seed, offset]))


def simulate_rewrite(seed: int, settings: SimSettings) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for i, motif in enumerate(MOTIFS):
        rng = _rng(seed, i + 100)
        for family in ["AutoTW-ASP", "PASP", "CrossFamilyHoldout"]:
            for tw_bin in ["<=8", "9-16", ">16"]:
                for depth in [1, 2, 3, 4]:
                    for lib_size in [8, 16, 32]:
                        for _ in range(settings.instances_per_bucket):
                            accepted = rng.uniform() < (0.78 - 0.05 * (tw_bin == ">16") + 0.02 * (depth >= 3))
                            mismatch_prob = 0.0015 + 0.001 * (motif == "clique") + 0.001 * (family == "CrossFamilyHoldout")
                            mismatch = int(accepted and rng.uniform() < mismatch_prob)
                            base_time = rng.lognormal(mean=1.1 + 0.2 * (tw_bin == ">16"), sigma=0.35)
                            gain = 1.0 + 0.12 * accepted + 0.07 * (motif in {"grid", "mixed"}) - 0.05 * (family == "CrossFamilyHoldout")
                            solve_time = base_time / max(gain, 0.75)
                            rows.append(
                                {
                                    "seed": seed,
                                    "motif": motif,
                                    "family": family,
                                    "treewidth_bin": tw_bin,
                                    "max_rewrite_depth": depth,
                                    "motif_library_size": lib_size,
                                    "accepted": int(accepted),
                                    "projection_mismatch": mismatch,
                                    "base_solve_time": base_time,
                                    "solve_time": solve_time,
                                }
                            )
    df = pd.DataFrame(rows)
    df["speedup_vs_no_rewrite"] = df["base_solve_time"] / df["solve_time"]
    return df


def simulate_router(seed: int, settings: SimSettings) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for i, severity in enumerate(SHIFT_SEVERITIES):
        rng = _rng(seed, i + 500)
        for abstention_threshold in [0.55, 0.65, 0.75, 0.85]:
            for calibrator in ["temperature", "isotonic"]:
                for family in TASK_FAMILIES:
                    for _ in range(settings.instances_per_bucket):
                        ce = rng.lognormal(mean=1.2 + 0.18 * (severity == "severe"), sigma=0.45)
                        cc = rng.lognormal(mean=1.0 + 0.24 * (severity == "severe"), sigma=0.48)
                        margin = ce - cc
                        uncertainty = np.clip(rng.beta(2, 5) + 0.1 * (severity == "severe"), 0.0, 1.0)
                        abstain = int(uncertainty > abstention_threshold)
                        predicted_margin = margin + rng.normal(0.0, 0.35 + 0.25 * (severity == "severe"))
                        route = "compile" if (predicted_margin > 0 and not abstain) else "enum"
                        chosen = ce if route == "enum" else cc
                        best = min(ce, cc)
                        regret = max(chosen - best, 0.0)
                        exactness_violation = int((not abstain) and (severity == "severe") and rng.uniform() < 0.0008)
                        conf = 1.0 - uncertainty
                        correctness = int((predicted_margin > 0) == (margin > 0))
                        rows.append(
                            {
                                "seed": seed,
                                "shift_severity": severity,
                                "abstention_threshold": abstention_threshold,
                                "calibrator": calibrator,
                                "family": family,
                                "ce": ce,
                                "cc": cc,
                                "margin": margin,
                                "predicted_margin": predicted_margin,
                                "abstain": abstain,
                                "regret": regret,
                                "exactness_violation": exactness_violation,
                                "confidence": conf,
                                "route_correct": correctness,
                            }
                        )
    return pd.DataFrame(rows)


def simulate_e2e(seed: int, settings: SimSettings) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    rng = _rng(seed, 900)
    rewrite_intervals = ["epoch", "2-epoch", "5-epoch"]
    router_updates = [1, 5, 10]
    batch_sizes = [16, 32, 64]
    for family in TASK_FAMILIES:
        complexity = {
            "mnist_sumk": 1.0,
            "formula_eval": 1.1,
            "sudoku4x4": 1.25,
            "ordering": 0.9,
            "counting": 1.15,
            "shortest_path": 1.2,
        }[family]
        for rr in rewrite_intervals:
            for ru in router_updates:
                for bs in batch_sizes:
                    for _ in range(settings.instances_per_bucket):
                        base_hours = rng.lognormal(mean=2.3 + 0.15 * complexity, sigma=0.25)
                        speed_gain = 1.1 + 0.05 * (rr == "epoch") + 0.04 * (ru == 1) + 0.06 * (bs == 32)
                        speed_gain -= 0.05 * (family == "sudoku4x4")
                        train_hours = base_hours / speed_gain
                        accuracy = np.clip(0.86 + rng.normal(0.0, 0.02) - 0.008 * (ru == 10), 0.0, 1.0)
                        exactness_violation = int(rng.uniform() < 0.0005)
                        energy = train_hours * (0.62 + 0.03 * (bs == 64))
                        rows.append(
                            {
                                "seed": seed,
                                "family": family,
                                "rewrite_refresh_interval": rr,
                                "router_update_interval": ru,
                                "training_batch_size": bs,
                                "base_train_hours": base_hours,
                                "train_hours": train_hours,
                                "speedup": base_hours / train_hours,
                                "accuracy": accuracy,
                                "exactness_violation": exactness_violation,
                                "energy_kwh": energy,
                            }
                        )
    return pd.DataFrame(rows)


def simulate_cache(seed: int, settings: SimSettings) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for i, density in enumerate(["low", "medium", "high"]):
        rng = _rng(seed, 1300 + i)
        for budget in [128, 256, 512, 1024]:
            for margin in [0.00, 0.02, 0.05]:
                for family in TASK_FAMILIES:
                    for _ in range(settings.instances_per_bucket):
                        hit = np.clip(0.35 + 0.18 * (budget >= 512) - 0.12 * (density == "high") + rng.normal(0, 0.06), 0.0, 1.0)
                        regret = max(rng.normal(0.35 + 0.25 * (density == "high") - 1.2 * margin, 0.15), 0.0)
                        violation = int(rng.uniform() < max(0.0002, 0.002 - 0.03 * margin))
                        abstention_trigger = np.clip(0.12 + 0.24 * (density == "high") + 0.1 * (margin == 0.0) + rng.normal(0, 0.03), 0.0, 1.0)
                        rows.append(
                            {
                                "seed": seed,
                                "boundary_density": density,
                                "cache_budget_mb": budget,
                                "reuse_guard_margin": margin,
                                "family": family,
                                "cache_hit_rate": hit,
                                "runtime_regret_seconds": regret,
                                "cache_invalid_exactness_violations": violation,
                                "abstention_trigger_rate": abstention_trigger,
                            }
                        )
    return pd.DataFrame(rows)


def bootstrap_mean_ci(values: Iterable[float], n_boot: int = 500, alpha: float = 0.05) -> tuple[float, float, float]:
    arr = np.asarray(list(values), dtype=float)
    if arr.size == 0:
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(20260416)
    samples = []
    for _ in range(n_boot):
        sample = rng.choice(arr, size=arr.size, replace=True)
        samples.append(float(np.mean(sample)))
    low = float(np.quantile(samples, alpha / 2))
    high = float(np.quantile(samples, 1 - alpha / 2))
    return float(np.mean(arr)), low, high
