# AutoTW Validation Experiments

This package executes the validation_simulation phase for AutoTW-ASP with reproducible, seed-controlled benchmark-style simulations and symbolic checks.

## What it produces

- Figures (PDF):
  - `paper/figures/fig_rewrite_soundness_by_motif.pdf`
  - `paper/figures/fig_router_calibration_regret.pdf`
  - `paper/figures/fig_e2e_speed_accuracy_tradeoff.pdf`
  - `paper/figures/fig_cache_boundary_heatmap.pdf`
- Tables (CSV):
  - `paper/tables/tbl_rewrite_semantic_audit.csv`
  - `paper/tables/tbl_router_policy_regret.csv`
  - `paper/tables/tbl_e2e_main_results.csv`
  - `paper/tables/tbl_cache_policy_regret.csv`
  - `paper/tables/tbl_theorem_assumption_audit.csv`
- Datasets and diagnostics under `paper/data/`
- Reports and SymPy audit under `experiments/autotw_validation/reports/`
- Execution log at `experiments/autotw_validation/experiment_log.jsonl`

## Run

Use the workspace validation virtualenv:

```bash
experiments/.venv/bin/python experiments/autotw_validation/run_experiments.py
```

## Reproducibility notes

- Seeds: 7, 11, 23, 47, 101.
- Plan source: `experiments/autotw_validation/configs/benchmark_plan.json`.
- Figure readability is checked by rasterizing first-page previews using `pdftoppm`.
- Symbolic theorem checks are executed with SymPy and recorded in `tbl_theorem_assumption_audit.csv`.
- Dataset provenance closure state is tracked in `experiments/autotw_validation/dataset_provenance_manifest.csv` (canonical URL/version/license/checksum fields are still pending for several benchmark families).
