# Community recognition

Verified against Kaggle's notebook, discussion, and write-up APIs and public pages on **October 8, 2026**. These are public acknowledgments and reported downstream measurements.

## Evidence index: 11 distinct Kaggle pages

The count covers **7 notebooks, 3 discussions, and 1 competition write-up**, excluding the original notebook. Notebook aliases, version links, comments, and Input tabs are counted with their parent page. This is a verified lower bound on public references, rather than a count of independent replications or a complete dependency census.

| # | Kaggle page | Author | Verified relationship |
| ---: | :--- | :--- | :--- |
| 1 | [14th-place solution](https://www.kaggle.com/competitions/playground-series-s6e8/writeups/14th-place-278-shared-oof-sets-36-own-models) | Taemyung Heo | Architecture ports; four strongest own members |
| 2 | [What actually creates a decorrelated model when you work alone?](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/735861) | YKuma; recommendation by Tilii | Independent feature reproduction and architecture rebuild |
| 3 | [max_bin is worth +0.0024 or +0.0005 here](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/737422) | kito_pl | Explicit citation of exact-value residual analysis |
| 4 | [S6E8 honest OOF blend](https://www.kaggle.com/code/szymonkapiski/s6e8-honest-oof-blend) | Szymon Kłapiński | Architecture retrain and measured blend contribution |
| 5 | [S6E8: Correlation Does Not Predict Contribution](https://www.kaggle.com/code/paiky1995/s6e8-correlation-does-not-predict-contribution) | Praneeth Paikray | Architecture port, retrain, and controlled ablation |
| 6 | [Lookup-Transformer:Predicting Smartphone Addiction](https://www.kaggle.com/code/omidbaghchehsaraei/lookup-transformer-predicting-smartphone-addiction) | OMID BAGHCHEH SARAEI | Credited fork; Kaggle displays copied-from attribution |
| 7 | [S6E8: single model fe (CV-0.96947)](https://www.kaggle.com/code/mhamza0810/s6e8-single-model-fe-cv-0-96947) | hamzah | Direct loading of original OOF and test prediction files |
| 8 | [The strongest fully-reproducible stack — LB 0.9708](https://www.kaggle.com/code/dariushafshar/the-strongest-fully-reproducible-stack-lb-0-9708) | Dariush Afshar | Explicit credit and attached source; library-based reuse |
| 9 | [Hill Climbing Ensemble → 0.97052](https://www.kaggle.com/code/nawfeelrahman1124444/hill-climbing-ensemble-0-97052/input) | @nawfeelrahman1124444 | Original notebook listed as an attached input |
| 10 | [【日本語】max_bin の最適値は値の種類の数で決まる](https://www.kaggle.com/code/kitopl/max-bin) | kito_pl | Japanese analytical citation of Finding 1 |
| 11 | [My finding on the data and some questions](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/733730#3510375) | Comment by Georgy Mamarin | Five-fold LightGBM feature measurement |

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

## Architecture reuse in public notebooks

### S6E8 honest OOF blend

**Source:** [Szymon Kłapiński's notebook](https://www.kaggle.com/code/szymonkapiski/s6e8-honest-oof-blend), retrieved version **5**, notebook ID **129459642**.

The Credits section attributes the architecture to @tamerlanomralinov and identifies it as the largest single improvement in this notebook. The author explains that he retrained it on his own five-fold split rather than importing the original predictions.

His reported `lookup` member has **0.96853 OOF AUC**, maximum correlation **0.9869** with another pool member, and **+0.000109 OOF AUC** contribution to the blend. The eight feature-view models in the comparison contribute **+0.000007** together. These are measurements within his pool, not universal gains.

### Correlation Does Not Predict Contribution

**Source:** [Praneeth Paikray's notebook](https://www.kaggle.com/code/paiky1995/s6e8-correlation-does-not-predict-contribution), retrieved version **9**, notebook ID **131743769**.

The author explicitly credits the original notebook for the architecture and describes a port retrained from scratch on his own folds. His contribution is the controlled comparison, EMA changes, and ablation study.

| Downstream neural member | Solo OOF AUC | Mean Spearman vs trees | Gain over XGBoost + LightGBM |
| :--- | ---: | ---: | ---: |
| Encoded MLP control | 0.965032 | 0.9665 | +0.000013 |
| Lookup-Transformer port | 0.968305 | 0.9658 | +0.000577 |

The study reports approximately **44×** greater contribution despite similar correlations with trees. Its conclusion is that competitive standalone strength matters alongside diversity; correlation alone does not predict contribution. The architecture attribution is explicit, while these experimental results belong to Praneeth.

### Credited fork by Omid

**Source:** [Lookup-Transformer:Predicting Smartphone Addiction](https://www.kaggle.com/code/omidbaghchehsaraei/lookup-transformer-predicting-smartphone-addiction), retrieved version **1**, notebook ID **131178822**.

The notebook opens with an acknowledgment linking to @tamerlanomralinov and the original work. Kaggle's public page also displays **“Copied from Tamerlan Omralinov”** and a **private score of 0.97003**. That score is attached to Omid's version, with its own training settings, rather than a new benchmark of the unmodified original.

## Prediction reuse and ensemble inputs

### Direct prediction loading

**Source:** [hamzah's S6E8: single model fe (CV-0.96947)](https://www.kaggle.com/code/mhamza0810/s6e8-single-model-fe-cv-0-96947), retrieved version **2**, notebook ID **129804705**.

The code directly loads `oof_lookup_transformer.npy` and `test_lookup_transformer.npy` from the original notebook's Kaggle input path. It also loads the original notebook's CatBoost and LightGBM OOF/test pairs.

This verifies reuse of prediction artifacts. It does not establish an architecture reproduction, and the notebook title's CV score is its own reported result.

### Explicit credit in a public stack

**Source:** [Dariush Afshar's strongest fully-reproducible stack](https://www.kaggle.com/code/dariushafshar/the-strongest-fully-reproducible-stack-lb-0-9708), retrieved version **3**, notebook ID **129931045**.

The original notebook appears in the input metadata. More substantially, the Credits table names @tamerlanomralinov for the Lookup-Transformer and describes it as the most valuable individual member of the pool. The stack reads the community OOF library, so this supports acknowledgment and downstream library-based use, rather than a fresh architecture retrain in that notebook.

### Attached input in a hill-climbing ensemble

**Source:** [Hill Climbing Ensemble → 0.97052 — Input](https://www.kaggle.com/code/nawfeelrahman1124444/hill-climbing-ensemble-0-97052/input), retrieved version **11**, notebook ID **132287242**.

Kaggle's Input page and `kernel_data_sources` metadata list the original Lookup-Transformer notebook. The notebook's retrieved source does not explicitly name it, so this entry establishes an attached dependency; it does not by itself prove which files affected the final prediction or their marginal contribution. The score in the title belongs to this downstream ensemble.

## Japanese analytical citation

**Source:** [【日本語】max_bin の最適値は値の種類の数で決まる](https://www.kaggle.com/code/kitopl/max-bin), retrieved version **4**, notebook ID **130648058**.

Section 1 names Tamerlan, links the original notebook, and introduces **Finding 1** as the basis for examining exact-value identity and LightGBM bins. It specifically discusses the reported **0.492** univariate AUC and **0.72** per-value residual correlation. This is a separate analytical notebook by the same author as discussion #737422, rather than another independent replication.

## Independent five-fold feature measurement

**Source:** [Georgy Mamarin's comment 3510375](https://www.kaggle.com/competitions/playground-series-s6e8/discussion/733730#3510375) in *My finding on the data and some questions*, posted **August 8, 2026**.

The comment explicitly attributes `slack` and the observed-component count to @tamerlanomralinov. On a reference LightGBM with five folds, it reports **+0.00071 OOF AUC**, positive on every fold. A placebo feature measured **−0.00002**. These are the comment author's reported measurements in his setup.

## Scope

The evidence covers architecture ports, a credited fork, independently tested features, prediction reuse, analytical citations, and an attached dependency. These relationships carry different evidential weight. Downstream competition placements, scores, and gains remain attributed to their respective authors; the 11-page count does not imply 11 independent experiments.
