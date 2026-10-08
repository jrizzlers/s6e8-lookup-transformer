# Reproducibility and provenance

## Source

The authoritative source is [Tamerlan Omralinov's Kaggle notebook](https://www.kaggle.com/code/tamerlanomralinov/s6e8-lookup-transformer-insights-lb-0-97041), notebook ID **129603648**, exported version **4**, retrieved October 8, 2026. The API reports its last run at October 5, 2026, 10:11 UTC and an NVIDIA T4 environment.

`original_kaggle_v4.ipynb` preserves the returned notebook source. Its cells have no saved execution outputs. Historical results come from its narrative and title, not from output logs.

## Repository edition

`lookup_transformer.ipynb` preserves the modeling procedure and adds environment-based data/output paths, output-directory creation, run controls, and autocast/scaler handling that disables mixed precision on CPU. The runner executes its cells in order. `src/lookup_transformer.py` exposes the original architecture independently.

| CLI flag | Purpose |
| :--- | :--- |
| `--data-dir PATH` | Directory containing train.csv and test.csv |
| `--output-dir PATH` | Artifact destination; default outputs/ |
| `--quick` | Three folds and 16 epochs |
| `--folds N` | Explicit fold count, overrides quick/default |
| `--no-gbdt` | Skip both tree companions |
| `--proof` | Train the additional residual-diagnostic LightGBM |

Full defaults: **11 folds**, **32 epochs**, split seed **42**, both tree companions enabled. The introduction's **10-fold** historical results therefore do not describe the exported defaults. Choosing ten folds aligns that setting; it does not guarantee identical historical scores.

Requirements are compatibility ranges, not a recovered lockfile. Package versions, GPU type, and nondeterministic kernels can affect outcomes. Fold IDs seed neural initialization; tree seeds follow the source notebook.

## Data

Download competition data through Kaggle after accepting its rules. Keep it outside Git. The runner requires `train.csv` and `test.csv`; labels are in `addicted_label`, and submission IDs are in `id`.

A full neural run holds each fold's tensors on the selected device. GPU memory requirements depend on the data and configuration. Quick mode shortens training but is still a substantial dataset run.

## Validation scope

- Exact-value vocabularies, numeric quantile transforms, and frequency counts use train + test features. This is transductive preprocessing without test labels; it is not a strictly fold-local evaluation.
- LightGBM target encodings are computed using inner folds for outer training rows. The smoothing prior in the source is the global training target mean, so the procedure is not wholly independent of outer validation labels.
- Blend weights are searched on the same OOF matrix used to report blend AUC. Use nested validation or a sealed holdout to judge blend selection independently.
- The baseline in the narrative uses three folds; the other comparison numbers are described as ten-fold results.
- LB 0.97041 is reported in the source title. The retrieved metadata does not identify the submission/model behind it.
- The time-budget diagnostic uses `sum(axis=1)` with pandas' default `skipna=True`. Missing components contribute zero to the sum, and missing daily totals are dropped. A complete-case physical-constraint claim requires a separate complete-case check.
- The exported notebook retains these behaviors for provenance. A stricter research fork should fit preprocessing and priors inside each training fold and separately evaluate blending.

## Outputs

| Artifact | Content |
| :--- | :--- |
| `oof_<model>.npy` | Validation predictions in training-row order |
| `test_<model>.npy` | Fold-averaged test predictions |
| `submission_<model>.csv` | Rank-normalized prediction for one model |
| `submission.csv` | Final rank blend, or neural-only output |

Model names: `lookup_transformer`, `catboost`, `lightgbm`.

## Repository checks

The validation workflow compiles notebook code and Python files, then checks the standalone architecture with a synthetic batch: output shape, finite values, missing-value tokens, and backward propagation. It does not rerun full competition training or verify leaderboard scores.

