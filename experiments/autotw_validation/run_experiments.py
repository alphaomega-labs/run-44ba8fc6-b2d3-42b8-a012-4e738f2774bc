#!/usr/bin/env python3
# ruff: noqa: E402
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


def _bootstrap_src_path() -> None:
    root = Path(__file__).resolve().parent
    src = root / "src"
    if src.exists():
        sys.path.insert(0, str(src))


_bootstrap_src_path()

from autotw_validation.runner import run_all_experiments


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run AutoTW validation experiments")
    parser.add_argument(
        "--plan",
        default="experiments/autotw_validation/configs/benchmark_plan.json",
        help="Path to experiment plan JSON",
    )
    parser.add_argument(
        "--output-dir",
        default="experiments/autotw_validation",
        help="Output directory for logs and reports",
    )
    parser.add_argument("--paper-fig-dir", default="paper/figures")
    parser.add_argument("--paper-table-dir", default="paper/tables")
    parser.add_argument("--paper-data-dir", default="paper/data")
    parser.add_argument("--appendix-dir", default="paper/appendix")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summary = run_all_experiments(
        plan_path=Path(args.plan),
        output_dir=Path(args.output_dir),
        paper_fig_dir=Path(args.paper_fig_dir),
        paper_table_dir=Path(args.paper_table_dir),
        paper_data_dir=Path(args.paper_data_dir),
        appendix_dir=Path(args.appendix_dir),
    )
    print(json.dumps({"summary_path": str(Path(args.output_dir) / "results_summary.json"), "figures": summary["figures"]}))


if __name__ == "__main__":
    main()
