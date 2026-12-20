# CRISPR-MGR manuscript results · V4.0

[View Tables 1, 2, S1 and S2](tables.md) · [Figure 2 data](data/deep_ablation_v4.csv) · [Figure 3 data](data/shap_attribution.csv)

## Which results belong to this version?

| Manuscript item | Source | Scope |
| --- | --- | --- |
| Table 1 | [Random splits](../data/random_split.csv) | Rows with `population=full` only. The `LightGBM` rows report CRISPR-MGR with seed 12345. |
| Table 2 | [Generalization](data/generalization_v4.csv) | Four models, three unseen-guide evaluations and one cross-assay evaluation. |
| Table S1 | [Dataset sizes](data/datasets.csv) | Counts for the three benchmarks and the filtered GUIDE-seq test set. |
| Table S2 | [Three-seed ablations](../data/regional_global_three_seeds.csv) | Mean AUPRC and sample standard deviation on SITE-seq and CIRCLE-seq. |

Table 2 uses the full feature set available to CRISPR-MGR in each evaluation. A held-out guide receives a common unknown identifier. The earlier [Table 9 archive](../data/model_macro_ap.csv) used sequence-only inputs for generalization and omitted the DeepCRISPR unseen-guide evaluation. We retain those results separately.

In V4.0, Table 1 pools all test records. Table 2 counts each distinct sequence pair once and averages scores over guides with at least one positive site. For GUIDE-seq, 44 of the 57 guides met this criterion.

## Figure 2. Feature ablations on DeepCRISPR

![AUPRC changes for six ablations across three training seeds](figure2.svg)

The [CSV](data/deep_ablation_v4.csv) gives AUPRC for each seed. Each difference is the ablated score minus the full model score for the same seed. The rows `global_only` and `regional_only` identify the summaries retained. The plot labels identify the summaries removed.

## Figure 3. TreeSHAP attribution by feature group

![Shares of absolute TreeSHAP values by feature group and dataset](figure3.svg)

The [CSV](data/shap_attribution.csv) contains the seven feature groups plotted for each dataset. The column `abs_feature_share` is a fraction of the weighted sum of absolute TreeSHAP values. The figure displays percentages. A dash indicates a group with zero features.

## Verify the archive

Run the following command from the repository root with Python 3. It checks all four tables against the CSVs, recomputes the ablation statistics and verifies that feature shares sum to one for each dataset.

```bash
python3 results/v4/render.py --check
```

Omit `--check` to regenerate [tables.md](tables.md). The script uses the Python standard library and archived aggregate results. The two SVGs are the vector exports of the manuscript figures. No training or downloads are required.
