from __future__ import annotations

from pathlib import Path

from autotw_validation.config import load_plan
from autotw_validation.simulate import SimSettings, simulate_rewrite
from autotw_validation.sympy_checks import run_sympy_checks


def test_plan_loads() -> None:
    plan = load_plan(Path("experiments/autotw_validation/configs/benchmark_plan.json"))
    assert plan["seeds"] == [7, 11, 23, 47, 101]
    assert len(plan["experiments"]) == 4


def test_rewrite_has_expected_columns() -> None:
    df = simulate_rewrite(seed=7, settings=SimSettings(instances_per_bucket=2))
    required = {
        "projection_mismatch",
        "speedup_vs_no_rewrite",
        "accepted",
        "motif",
        "family",
    }
    assert required.issubset(set(df.columns))


def test_sympy_checks_emit_outputs(tmp_path: Path) -> None:
    report = tmp_path / "report.md"
    table = tmp_path / "table.csv"
    result = run_sympy_checks(report, table)
    assert report.exists()
    assert table.exists()
    assert "checks" in result
