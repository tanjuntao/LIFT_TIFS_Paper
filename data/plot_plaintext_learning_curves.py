"""Plot the Q16 plaintext internal-validation learning curves in unified IEEE style."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from plot_style import apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"

DATASETS = {
    "breast-cancer": ("Breast", "#0072B2", "o", "-"),
    "phishing": ("Phishing", "#D55E00", "s", "--"),
    "a9a": ("a9a", "#0F766E", "^", "-."),
    "cod-rna": ("cod-rna", "#744A90", "D", ":"),
    "skin_nonskin": ("Skin", "#B45309", "v", "-"),
    "covtype.binary": ("Covtype", "#334155", "P", "--"),
}
METRICS = (
    ("accuracy", "Accuracy (%)", (76.0, 102.0), (80, 85, 90, 95, 100)),
    ("f1", "F1 score (%)", (16.0, 106.0), (20, 40, 60, 80, 100)),
    ("roc_auc", "ROC-AUC (%)", (85.0, 101.5), (85, 90, 95, 100)),
)


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "plaintext_learning_curves.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))

    fig, axes = plt.subplots(1, 3, figsize=(7.14, 2.12))
    fig.subplots_adjust(left=0.062, right=0.990, bottom=0.315, top=0.88, wspace=0.30)

    for ax, (metric, title, limits, ticks) in zip(axes, METRICS):
        style_axes(ax)
        for dataset, (label, color, marker, linestyle) in DATASETS.items():
            series = sorted(
                (r for r in rows if r["dataset"] == dataset and r[metric]),
                key=lambda r: int(r["trees"]),
            )
            if not series:
                continue
            ax.plot(
                [int(r["trees"]) for r in series],
                [100.0 * float(r[metric]) for r in series],
                label=label, color=color, linestyle=linestyle,
                linewidth=1.2, marker=marker, markersize=3.8,
                markerfacecolor="white", markeredgewidth=1.0,
            )
        ax.set_title(title, loc="left", pad=4)
        ax.set_xlim(7, 53)
        ax.set_xticks([10, 30, 50])
        ax.set_ylim(limits)
        ax.set_yticks(ticks)
        ax.yaxis.set_major_formatter(FormatStrFormatter("%d"))

    fig.supxlabel("Number of trees ($T$)", y=0.135, fontsize=8.0)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels, loc="lower center", ncol=5,
        bbox_to_anchor=(0.5, 0.01), frameon=False,
        handlelength=2.0, columnspacing=1.35, fontsize=7.4,
    )
    save_pdf(fig, FIGURES / "plaintext_learning_curves.pdf")


if __name__ == "__main__":
    main()
