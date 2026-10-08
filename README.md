# Lookup-Transformer
### Exact-value embeddings meet dataset-driven feature engineering

**A custom tabular neural network by [Tamerlan Omralinov](https://www.kaggle.com/tamerlanomralinov), adopted in a 14th-place Kaggle solution.**

[![Kaggle notebook](https://img.shields.io/badge/Kaggle-original_notebook-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/code/tamerlanomralinov/s6e8-lookup-transformer-insights-lb-0-97041)
[![Reported LB](https://img.shields.io/badge/reported_LB_AUC-0.97041-2563EB)](#results)
[![Community adoption](https://img.shields.io/badge/adopted_in-14th_place_solution-059669)](#community-recognition)
[![Kaggle references](https://img.shields.io/badge/verified_Kaggle_pages-11-7C3AED)](docs/community-recognition.md)
[![Validation](https://github.com/Spydonny/s6e8-lookup-transformer/actions/workflows/validate.yml/badge.svg)](https://github.com/Spydonny/s6e8-lookup-transformer/actions/workflows/validate.yml)

Built for [Predicting Smartphone Addiction — Kaggle Playground S6E8](https://www.kaggle.com/competitions/playground-series-s6e8). The contribution connects empirical analysis to model design: identify repeated exact-value signal and a screen-time constraint, then give the network an architecture that can represent both.

[Explore the notebook](notebooks/lookup_transformer.ipynb) · [Read the recognition record](docs/community-recognition.md) · [Reproduce the pipeline](docs/reproducibility.md)

## Community recognition

**11 verified Kaggle pages** document architecture reuse, independent feature measurements, prediction reuse, and analytical citations. The work became a starting point for other competitors and a measured contributor to their ensembles.

- **Adopted in the 14th-place solution.** Taemyung Heo credits this notebook as the basis for his four strongest own members. His write-up also identifies derivatives in the shared libraries of @szymonkapiski and @paiky1995. [Read the write-up](https://www.kaggle.com/competitions/playground-series-s6e8/writeups/14th-place-278-shared-oof-sets-36-own-models).
- **Largest single gain in a public OOF blend.** Szymon Kłapiński explicitly credits the architecture, retrains it on his own folds, and reports **+0.000109 OOF AUC** added to his blend. [Read the notebook](https://www.kaggle.com/code/szymonkapiski/s6e8-honest-oof-blend).
- **Measured in a controlled ensemble study.** Praneeth Paikray ports and retrains the architecture, reporting **+0.000577 OOF AUC** over his XGBoost + LightGBM blend, about **44×** the contribution of his encoded-MLP control. [Read the study](https://www.kaggle.com/code/paiky1995/s6e8-correlation-does-not-predict-contribution).
- **Independently reproduced across four model families.** YKuma reports improvements from the budget features in LightGBM, XGBoost, CatBoost, and an embedding neural network. A subsequent architecture rebuild following the notebook improved his single-model OOF AUC from 0.96607 to 0.96719; the neural member received the largest weight in his blend. [Read the discussion](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/735861#3514347).
- **Features independently validated on five folds.** Georgy Mamarin attributes `slack` and the observed-component count to this work and reports **+0.00071 OOF AUC** in LightGBM, with a positive effect on all five folds. [Read the measurement](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/733730#3510375).
- **Cited in follow-up research.** kito_pl explicitly credits the per-value residual analysis when studying how exact-value encoding interacts with LightGBM binning. [Read the analysis](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/737422).

The [full recognition record](docs/community-recognition.md) also covers Omid's credited fork (**displayed private AUC 0.97003**), direct prediction reuse, a public stack's acknowledgment, an attached ensemble input, and a Japanese analytical citation. Each result is attributed to its downstream author and experimental setup; the 14th-place finish belongs to the downstream competitor.

## The two findings

### 1. Exact values carry signal beyond their magnitude

A feature can have almost no monotone predictive power and still contain a reproducible lookup pattern. In the notebook, `notifications_per_day` has reported univariate AUC **0.492**, while its per-value residual means correlate at approximately **0.72** across independent held-out subsets.

The dataset's repeated, quantized values motivate **one learned exact-value embedding table per column**, combined with a smooth numeric branch. Generator memorization is the notebook's interpretation of the observed pattern.

### 2. Screen time has a budget structure

The notebook reports the following relation in **859,029 train + test rows**, with **546 rows on the boundary**:

```text
daily_screen_time_hours ≥ social_media_hours + gaming_hours + work_study_hours
```

The remainder becomes `other_screen`; additional totals and fractions become explicit feature tokens. These combinations make the budget structure readily available to both the neural network and the tree companions. The diagnostic uses pandas' default skip-missing summation; see [reproducibility notes](docs/reproducibility.md) for its precise meaning.

## Architecture

```mermaid
flowchart LR
    A[Exact feature values] --> B[Per-column lookup embeddings]
    C[Rank-Gauss numeric values] --> D[Periodic-Linear embeddings]
    B --> E[Add: one token per raw feature]
    D --> E
    F[Screen-time budget features] --> G[Periodic-Linear budget tokens]
    E --> H[Transformer + CLS token]
    G --> H
    H --> I[Binary classification head]
    I --> J[OOF predictions]
    K[CatBoost + LightGBM] --> L[Rank blend]
    J --> L
```

- **Lookup + smooth encoding:** exact-value embeddings plus learned Fourier numeric embeddings.
- **Learned missingness:** a dedicated missing-value embedding per raw column; missing numerics suppress the smooth branch.
- **Interactions:** four Transformer layers, width 128, eight heads, and a CLS readout.
- **Training:** AdamW, stronger embedding weight decay, OneCycle scheduling, EMA weights, and random value masking.
- **Ensembling:** optional CatBoost and LightGBM companions, inner-fold target encoding for LightGBM, and rank blending.

## Results

Historical numbers reported in the original notebook:

| Model | Reported OOF ROC AUC |
| :--- | ---: |
| Raw LightGBM reference (3 folds) | 0.96432 |
| LightGBM + value-level target encoding + constraint | 0.96824 |
| CatBoost + constraint | 0.96832 |
| **Lookup-Transformer** | **0.96872** |
| **Three-model blend** | **0.96940** |

The notebook title reports **LB 0.97041**. It does not establish that score as the standalone neural model's score.

The introduction attributes the main comparison to 10-fold experiments, while the current exported version defaults to **11 folds**. The raw baseline uses three folds. These are historical reported results, not fresh benchmarks from this repository. The blend weights are selected on the same OOF predictions used to report blend AUC; that estimate is not nested validation.

## Run it

### On Kaggle

Open the [original notebook](https://www.kaggle.com/code/tamerlanomralinov/s6e8-lookup-transformer-insights-lb-0-97041), attach the competition data, enable a GPU, and run all cells.

### Locally

Use Python 3.10 or 3.11. A CUDA GPU is recommended for the full run.

```bash
git clone https://github.com/Spydonny/s6e8-lookup-transformer.git
cd s6e8-lookup-transformer
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
kaggle competitions download -c playground-series-s6e8 -p data
# Extract the downloaded archive into data/.
python scripts/train.py --data-dir data --output-dir outputs --quick --no-gbdt
```

The download command requires the separately installed Kaggle CLI, authentication, and acceptance of the competition rules. Remove `--quick --no-gbdt` for the full pipeline. Use `--folds 10` to match the fold count described in the historical comparison. Use `--proof` to rerun the residual diagnostic. CPU execution is supported by the repository edition but will be slow.

Each model writes OOF predictions, test predictions, and its own submission; the final blend writes `submission.csv`. See [all run controls and outputs](docs/reproducibility.md).

## Repository

| Path | Purpose |
| :--- | :--- |
| `notebooks/original_kaggle_v4.ipynb` | Unmodified source exported from Kaggle version 4 |
| `notebooks/lookup_transformer.ipynb` | Repository edition with configurable paths and CPU-safe autocast |
| `src/lookup_transformer.py` | Reusable neural architecture |
| `scripts/train.py` | Command-line runner for the repository notebook |
| `docs/community-recognition.md` | Linked evidence of citations and downstream adoption |
| `docs/reproducibility.md` | Configuration, validation scope, and provenance |

## Author and citation

**Tamerlan Omralinov** · [Kaggle](https://www.kaggle.com/tamerlanomralinov) · [GitHub](https://github.com/Spydonny)

If you build on the architecture, diagnostics, or budget features, please cite the [original Kaggle notebook](https://www.kaggle.com/code/tamerlanomralinov/s6e8-lookup-transformer-insights-lb-0-97041) and this repository. GitHub's **Cite this repository** menu provides citation metadata.

Code is released under the [MIT License](LICENSE). Competition data and linked third-party work retain their own terms.
