# CRISPR-MGR V4.0 tables

Bold values identify the highest scores before rounding, including exact ties.

## Table 1. Fixed random splits

| Model | AUPRC | AUROC | F1 | Precision | Recall | Accuracy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **DeepCRISPR** |  |  |  |  |  |  |
| CRISPR-MGR | **0.8285** | **0.9979** | **0.7570** | **0.7917** | 0.7252 | **0.9980** |
| CRISPR-MBTF | 0.7825 | 0.9966 | 0.7133 | 0.6581 | 0.7786 | 0.9973 |
| CRISPR-DIPOFF | 0.7578 | 0.9940 | 0.6448 | 0.5294 | **0.8244** | 0.9961 |
| CnnCrispr | 0.6982 | 0.9877 | 0.5899 | 0.4667 | 0.8015 | 0.9952 |
| CRISPR-IP | 0.5219 | 0.9916 | 0.5271 | 0.5354 | 0.5191 | 0.9960 |
| DeepCRISPR (supervised) | 0.4959 | 0.9714 | 0.4545 | 0.6716 | 0.3435 | 0.9965 |
| CNN_std | 0.3592 | 0.9532 | 0.4050 | 0.4414 | 0.3740 | 0.9953 |
| AttnToMismatch | 0.3346 | 0.9568 | 0.2572 | 0.1718 | 0.5115 | 0.9874 |
| **SITE-seq** |  |  |  |  |  |  |
| CRISPR-MGR | **0.8796** | **0.9938** | **0.7481** | 0.6681 | 0.8499 | 0.9901 |
| R-CRISPR | 0.8214 | 0.9917 | 0.7180 | 0.8788 | 0.6069 | 0.9918 |
| CRISPR-IP | 0.8144 | 0.9901 | 0.7164 | 0.8913 | 0.5989 | **0.9918** |
| CRISPR-Net | 0.7051 | 0.9746 | 0.6024 | **0.9762** | 0.4356 | 0.9901 |
| CnnCrispr | 0.6784 | 0.9838 | 0.3719 | 0.2322 | **0.9336** | 0.9455 |
| CNN_std | 0.6390 | 0.9563 | 0.6072 | 0.6971 | 0.5378 | 0.9880 |
| **CIRCLE-seq** |  |  |  |  |  |  |
| CRISPR-MGR | **0.7592** | **0.9888** | 0.6070 | 0.4820 | **0.8195** | 0.9866 |
| CRISPR-IP | 0.7446 | 0.9862 | 0.6486 | **0.8608** | 0.5204 | **0.9929** |
| R-CRISPR | 0.7427 | 0.9878 | **0.6680** | 0.7727 | 0.5882 | 0.9926 |
| CRISPR-Net | 0.6937 | 0.9850 | 0.6150 | 0.7488 | 0.5217 | 0.9918 |

The classification threshold was 0.5. Each model was evaluated on the full test set for its dataset. CRISPR-MGR results use training seed 12345.

## Table 2. Unseen guides and cross-assay transfer

| Model | DeepCRISPR | SITE-seq | CIRCLE-seq | SITE-seq → GUIDE-seq |
| --- | ---: | ---: | ---: | ---: |
| **Macro AP** |  |  |  |  |
| CRISPR-Net | 0.1473 | 0.5230 | 0.3982 | 0.3680 |
| R-CRISPR | 0.3299 | 0.6473 | 0.3888 | 0.4462 |
| CRISPR-IP | 0.6198 | 0.7445 | **0.4033** | **0.4839** |
| CRISPR-MGR | **0.6306** | **0.7474** | 0.3532 | 0.3398 |
| **Recall@20** |  |  |  |  |
| CRISPR-Net | 0.2485 | 0.0924 | 0.0619 | 0.4661 |
| R-CRISPR | 0.4384 | 0.1139 | 0.0579 | 0.5333 |
| CRISPR-IP | **0.7274** | **0.1216** | **0.0641** | **0.5871** |
| CRISPR-MGR | 0.7123 | **0.1216** | 0.0562 | 0.4936 |
| **Recall@50** |  |  |  |  |
| CRISPR-Net | 0.3553 | 0.1705 | 0.1298 | 0.5854 |
| R-CRISPR | 0.6121 | 0.2278 | 0.1245 | 0.6693 |
| CRISPR-IP | 0.8349 | 0.2471 | **0.1305** | **0.6876** |
| CRISPR-MGR | **0.8369** | **0.2548** | 0.1157 | 0.6258 |

The first three datasets use five-fold guide-grouped validation. The last column reports transfer from SITE-seq to GUIDE-seq. Each guide with at least one positive site contributes equally (29, 9, 10 and 44 guides, respectively).

## Table S1. Dataset sizes

| Dataset | Guides | Samples | Positives | Negatives | Positive rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| DeepCRISPR | 29 | 153,233 | 656 | 152,577 | 0.43% |
| SITE-seq | 9 | 217,733 | 3,767 | 213,966 | 1.73% |
| CIRCLE-seq | 10 | 584,949 | 7,371 | 577,578 | 1.26% |
| GUIDE-seq (test set) | 57 | 1,163,904 | 1,340 | 1,162,564 | 0.12% |

## Table S2. Regional and sequence-wide summaries

| Model configuration | SITE-seq | CIRCLE-seq |
| --- | ---: | ---: |
| Full CRISPR-MGR | **0.8788 ± 0.0008** | **0.7618 ± 0.0026** |
| Without regional summaries | 0.8719 ± 0.0024 | 0.7493 ± 0.0022 |
| Without sequence-wide summaries | 0.7980 ± 0.0028 | 0.7477 ± 0.0020 |
| Without both sets of summaries | 0.7481 ± 0.0006 | 0.7249 ± 0.0026 |

Values are mean AUPRC ± sample standard deviation across three training seeds.
