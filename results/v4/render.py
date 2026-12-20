"""Render or verify the four V4.0 manuscript tables from aggregate CSVs."""

import argparse
import csv
from math import isclose
from pathlib import Path
from statistics import mean, stdev

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
SHARED = HERE.parent / "data"
DATASETS = {"deepcrispr": "DeepCRISPR", "site": "SITE-seq", "circle": "CIRCLE-seq"}
TASKS = {**DATASETS, "transfer": "SITE-seq → GUIDE-seq"}
MODELS = ("CRISPR-Net", "R-CRISPR", "CRISPR-IP", "CRISPR-MGR")


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def table(headers, rows):
    def line(cells):
        return "| " + " | ".join(cells) + " |"

    return "\n".join([line(headers), line(["---"] + ["---:"] * (len(headers) - 1))]
                     + [line(row) for row in rows])


def ranked(values, deviations=None):
    """Bold all exact maxima, comparing the values before display rounding."""
    cells = []
    for i, value in enumerate(values):
        text = f"{value:.4f}"
        if deviations is not None:
            text += f" ± {deviations[i]:.4f}"
        cells.append(f"**{text}**" if value == max(values) else text)
    return cells


def random_splits():
    records = read(SHARED / "random_split.csv")
    metrics = ["AUPRC", "AUROC", "F1", "Precision", "Recall", "Accuracy"]
    names = {"LightGBM": "CRISPR-MGR", "DeepCRISPR": "DeepCRISPR (supervised)"}
    rows = []
    for key, dataset in DATASETS.items():
        group = [r for r in records if r["dataset"] == key and r["population"] == "full"]
        rows.append([f"**{dataset}**"] + [""] * len(metrics))
        columns = [ranked([float(r[m.lower()]) for r in group]) for m in metrics]
        for r, values in zip(group, zip(*columns)):
            rows.append([names.get(r["model"], r["model"]), *values])
    return table(["Model", *metrics], rows)


def generalization():
    records = read(DATA / "generalization_v4.csv")
    by_key = {(r["task"], r["model"]): r for r in records}
    if len(records) != len(by_key) or set(by_key) != {(t, m) for t in TASKS for m in MODELS}:
        raise ValueError("Expected one row for each task and model")
    for task, count in zip(TASKS, (29, 9, 10, 44)):
        if any(int(by_key[task, model]["positive_guides"]) != count for model in MODELS):
            raise ValueError(f"Table 2: unexpected guide count for {task}")
    rows = []
    for metric, label in [("macro_ap", "Macro AP"), ("macro_recall_at_20", "Recall@20"),
                          ("macro_recall_at_50", "Recall@50")]:
        rows.append([f"**{label}**"] + [""] * len(TASKS))
        columns = [ranked([float(by_key[t, m][metric]) for m in MODELS]) for t in TASKS]
        rows.extend([model, *values] for model, values in zip(MODELS, zip(*columns)))
    return table(["Model", *TASKS.values()], rows)


def dataset_counts():
    rows = []
    for r in read(DATA / "datasets.csv"):
        n, pos = int(r["samples"]), int(r["positives"])
        rows.append([r["dataset"], r["guides"], f"{n:,}", f"{pos:,}", f"{n - pos:,}", f"{pos/n:.2%}"])
    return table(["Dataset", "Guides", "Samples", "Positives", "Negatives", "Positive rate"], rows)


def ablations():
    records = read(SHARED / "regional_global_three_seeds.csv")
    configs = {"full": "Full CRISPR-MGR", "global_only": "Without regional summaries",
               "regional_only": "Without sequence-wide summaries",
               "no_summary": "Without both sets of summaries"}
    columns = []
    for dataset in ("site", "circle"):
        by_config = {r["configuration"]: r for r in records if r["dataset"] == dataset}
        columns.append(ranked([float(by_config[c]["auprc_mean"]) for c in configs],
                              [float(by_config[c]["auprc_sd"]) for c in configs]))
    return table(["Model configuration", "SITE-seq", "CIRCLE-seq"],
                 zip(configs.values(), *columns))


def check_figure_data():
    """Check the archived ablation statistics and the normalization of TreeSHAP shares."""
    runs = read(DATA / "deep_ablation_v4.csv")
    expected_runs = {"full", "global_only", "regional_only", "no_summary",
                     "no_epi", "no_crisot", "no_guide_id"}
    if len(runs) != len(expected_runs) or {r["configuration"] for r in runs} != expected_runs:
        raise ValueError("Figure 2: expected six ablations and the full model")
    full = next(float(r["auprc_mean"]) for r in runs if r["configuration"] == "full")
    for r in runs:
        values = [float(r[f"auprc_{s}"]) for s in (12345, 23456, 34567)]
        for field, expected in [("auprc_mean", mean(values)), ("auprc_sd", stdev(values)),
                                ("mean_delta_vs_full", mean(values) - full)]:
            if not isclose(float(r[field]), expected, abs_tol=1e-12):
                raise ValueError(f"Figure 2: {r['configuration']} {field}")
    shares = read(DATA / "shap_attribution.csv")
    for dataset in DATASETS:
        group = [r for r in shares if r["dataset"] == dataset]
        values = [float(r["abs_feature_share"]) for r in group]
        if (len(group) != 7 or len({r["group"] for r in group}) != 7
                or not all(0 <= x <= 1 for x in values) or not isclose(sum(values), 1)):
            raise ValueError(f"Figure 3: invalid feature shares for {dataset}")


def render():
    return "\n\n".join([
        "# CRISPR-MGR V4.0 tables",
        "Bold values identify the highest scores before rounding, including exact ties.",
        "## Table 1. Fixed random splits",
        random_splits(),
        "The classification threshold was 0.5. Each model was evaluated on the full test set "
        "for its dataset. CRISPR-MGR results use training seed 12345.",
        "## Table 2. Unseen guides and cross-assay transfer",
        generalization(),
        "The first three datasets use five-fold guide-grouped validation. The last column reports "
        "transfer from SITE-seq to GUIDE-seq. Each guide with at least one positive site "
        "contributes equally (29, 9, 10 and 44 guides, respectively).",
        "## Table S1. Dataset sizes",
        dataset_counts(),
        "## Table S2. Regional and sequence-wide summaries",
        ablations(),
        "Values are mean AUPRC ± sample standard deviation across three training seeds.",
    ]) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare with tables.md without writing.")
    args = parser.parse_args()
    check_figure_data()
    output = HERE / "tables.md"
    text = render()
    if args.check:
        if output.read_text(encoding="utf-8") != text:
            raise SystemExit("V4.0 tables differ from the CSV archive")
        print("Verified V4.0 tables, Figure 2 statistics and Figure 3 share totals.")
    else:
        output.write_text(text, encoding="utf-8")
        print(f"Wrote {output}")
