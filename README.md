# CRISPR-MGR

This repository contains the code and archived results for *CRISPR-MGR: A Multi-Granularity Representation for CRISPR-Cas9 Off-Target Prediction*.

CRISPR-MGR uses LightGBM to rank candidate sites from position-wise features, regional summaries and sequence-wide statistics. The [data guide](data/README.md) links to the four datasets and the CRISOT scores. Some archived tables use `LightGBM` as the model key for CRISPR-MGR.

## Manuscript results · V4.0

[Tables 1, 2, S1 and S2](results/v4/tables.md) · [Figures 2–3 with source data](results/v4/README.md) · [Table 2 CSV](results/v4/data/generalization_v4.csv)

Table 2 covers four models on three unseen-guide evaluations and transfer from SITE-seq to GUIDE-seq. CRISPR-MGR uses the full feature set available for each task. The earlier sequence-only comparisons remain in the [previous results archive](results/README.md).

To check the four manuscript tables and the figure statistics offline, run this command from the repository root with Python 3.

```bash
python3 results/v4/render.py --check
```

Omit `--check` to regenerate the tables from the archived CSV files.

## Train and evaluate CRISPR-MGR

The commands below prepare the inputs and reproduce the DeepCRISPR random-split benchmark. Python 3.12 is recommended. On macOS, install the OpenMP runtime with `brew install libomp` if it is missing.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python data/prepare.py --download
python model/run_benchmark.py --dataset deepcrispr
```

Use `--dataset site` for SITE-seq, `--dataset circle` for CIRCLE-seq, or `--dataset all` to run all three in sequence. Each fit uses one CPU thread. To verify existing input files against the archived checksums, run `python data/prepare.py --check`. The training script writes the fitted model, a metrics JSON file and an NPZ file containing test row indices, labels and scores to `outputs/model/`.

### Results on the fixed random splits

| Dataset | Features | Positive-class weight | Trees | Test records | AUPRC | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DeepCRISPR | 312 | 5 | 653 | 30,647 | 0.8285 | 0.7570 |
| SITE-seq | 222 | 20 | 701 | 43,547 | 0.8796 | 0.7481 |
| CIRCLE-seq | 229 | 20 | 1,200 | 116,990 | 0.7592 | 0.6070 |

Each dataset uses an 80/20 record-level split stratified by label (seed 12345). The model combines position-level features with regional and sequence-wide summaries, CRISOT scores and, for DeepCRISPR, epigenetic tracks. AUPRC is the trapezoidal area under the precision–recall curve across all test records. F1 uses a score threshold of 0.5.

The training command uses the settings in the table. To repeat parameter selection within the training set, run:

```bash
python model/run_benchmark.py --dataset deepcrispr --select-parameters
```

This command sets aside 20% of the training records for validation (seed 12346). For each candidate positive-class weight, early stopping selects the number of trees using validation average precision (AP). On DeepCRISPR, the script then selects among weights 5, 10, 20, 30 and 50 using validation trapezoidal AUPRC. SITE-seq and CIRCLE-seq use a fixed weight of 20. Selection results are saved to `outputs/model/*_selection.json`.

## Baselines and additional experiments

| To reproduce or inspect | Start here |
| --- | --- |
| Dataset versions, download options and SHA-256 checksums | [Data guide](data/README.md) |
| CRISPR-MBTF checkpoint evaluation and same-split baseline training | [Baseline guide](baselines/README.md) |
| V4.0 tables, figures and aggregate data | [V4.0 results](results/v4/README.md) |
| Earlier ablations, sequence-only comparisons and input overlap controls | [Experiment guide](experiments/README.md) |
| Earlier tables, figures and paired comparisons | [Previous results archive](results/README.md) |

For DeepCRISPR, the CRISPR-MBTF metrics were recomputed from the authors' checkpoint on the same test records. V4.0 Table 1 includes only models evaluated on each complete test set. The shared CSV also retains the published CRISPR-MBTF reference values for SITE-seq and CIRCLE-seq and the CIRCLE-seq subset results. The `population` column distinguishes these rows. [Random-split results](results/data/random_split.csv) · [CRISPR-MBTF paper](https://doi.org/10.1093/bib/bbag216)

The repository tracks source code, the input manifest and the archived results. Downloaded datasets go in `data/raw/`, optional external inputs and checkpoints in `data/external/`, and generated files in `outputs/`. Git ignores these directories.
