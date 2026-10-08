# Community recognition

Verified against Kaggle's notebook, discussion, and write-up APIs on **October 8, 2026**. These are public acknowledgments and reported downstream measurements.

## Adoption in a 14th-place solution

**Author:** Taemyung Heo (@tmheo74)  
**Published:** September 2, 2026  
**Source:** [14th Place — 278 Shared OOF Sets + 36 Own Models, All Judged on a Sealed Fold](https://www.kaggle.com/competitions/playground-series-s6e8/writeups/14th-place-278-shared-oof-sets-36-own-models)

> My four strongest own members are ports of it.

The acknowledgment names @tamerlanomralinov and the Lookup-Transformer notebook. The write-up describes a fold-local port and reports 0.96941 OOF AUC for its best Lookup-Transformer variant. It also identifies the architecture in @szymonkapiski's and @paiky1995's shared libraries. Those downstream implementations modify the original and their metrics belong to their authors.

## Independent reproduction and practical gains

**Discussion:** [What actually creates a decorrelated model when you work alone?](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/735861)  
**Follow-up author:** YKuma (@ykumazaki)  
**Follow-up date:** August 19, 2026  
**Evidence:** [Comment 3514347](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/735861#3514347)

YKuma explicitly attributes the screen-time budget features to Tamerlan's notebook and reports reproducing the row count and boundary count. His before/after OOF AUC measurements:

| Downstream model | Before budget features | After | Gain |
| :--- | ---: | ---: | ---: |
| LightGBM + target encoding, 10 folds | 0.96726 | 0.96809 | +0.00083 |
| XGBoost + target encoding, 10 folds, 3 seeds | 0.96755 | 0.96835 | +0.00080 |
| CatBoost + target encoding, 10 folds | 0.96700 | 0.96787 | +0.00087 |
| Embedding neural network | 0.96538 | 0.96607 | +0.00069 |

He then describes rebuilding the neural model around lookup + PLR embeddings, attention, and masking, reaching **0.96719** OOF AUC. The rebuilt member received blend weight **0.223**, the largest in that blend, with rank correlations of **0.963–0.969** against trees.

His overall blend moved from **0.96821 → 0.96905 OOF** and **0.96922 → 0.97012 LB** during the described work. That combined change includes multiple interventions and should not be attributed solely to one feature or architecture component.

An earlier [comment by Tilii](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/735861#3514096) recommends the notebook among strong single-model approaches.

## Citation in follow-up feature analysis

**Author:** kito_pl (@kitopl)  
**Published:** August 25, 2026  
**Source:** [max_bin is worth +0.0024 or +0.0005 here — it depends on whether you already encode the values](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/737422)

The opening explicitly credits @tamerlanomralinov's per-value residual analysis as evidence that exact values carry predictive signal beyond magnitude. It then investigates overlap between frequency encoding and finer LightGBM bins.

This is a citation of the diagnostic finding, with new experiments by the discussion author.

## Scope

The evidence supports three distinct claims: direct recommendation, independent reproduction, and downstream adoption. The downstream competition placement and scores remain attributed to their respective authors.

