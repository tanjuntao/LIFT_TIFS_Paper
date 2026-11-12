"""Plot the Q16 plaintext reference's internal-validation learning curves."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("pdf")

from matplotlib import pyplot as plt
from matplotlib.ticker import FormatStrFormatter


DATASETS = {
    "breast-cancer": ("Breast cancer", "#0072B2", "o", "-"),
    "phishing": ("Phishing", "#D55E00", "s", "--"),
    "a9a": ("a9a", "#009E73", "^", "-."),
    "cod-rna": ("cod-rna", "#744A90", "D", ":"),
    "skin_nonskin": ("Skin/Nonskin", "#A36A00", "v", "-"),
    "covtype.binary": ("Covtype", "#3C3C3C", "P", "--"),
}
METRICS = (
    ("accuracy", "Accuracy", (0.76, 1.018), (0.80, 0.85, 0.90, 0.95, 1.00)),
    ("f1", "F1 score", (0.16, 1.058), (0.20, 0.40, 0.60, 0.80, 1.00)),
    ("roc_auc", "ROC-AUC", (0.85, 1.012), (0.85, 0.90, 0.95, 1.00)),
)


def main():
    data_dir = Path(__file__).resolve().parent
    with (data_dir / "plaintext_learning_curves.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))

    plt.rcParams.update(
        {
            "font.family": "STIXGeneral",
            "font.size": 9,
            "axes.titlesize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "pdf.fonttype": 42,
        }
    )
    fig, axes = plt.subplots(1, 3, figsize=(7.12, 2.12))
    fig.subplots_adjust(left=0.062, right=0.990, bottom=0.285, top=0.88, wspace=0.33)

    for ax, (metric, title, limits, ticks) in zip(axes, METRICS):
        for dataset, (label, color, marker, linestyle) in DATASETS.items():
            series = sorted(
                (row for row in rows if row["dataset"] == dataset and row[metric]),
                key=lambda row: int(row["trees"]),
            )
            if not series:
                continue
            ax.plot(
                [int(row["trees"]) for row in series],
                [float(row[metric]) for row in series],
                label=label,
                color=color,
                linestyle=linestyle,
                linewidth=1.12,
                marker=marker,
                markersize=3.7,
                markerfacecolor="white",
                markeredgewidth=0.95,
            )

        ax.set_title(title, pad=5)
        ax.set_xlim(7, 53)
        ax.set_xticks([10, 30, 50])
        ax.set_ylim(limits)
        ax.set_yticks(ticks)
        ax.yaxis.set_major_formatter(FormatStrFormatter("%.2f"))
        ax.grid(axis="y", color="#D5D7DA", linewidth=0.45)
        ax.set_axisbelow(True)
        ax.tick_params(length=2.5, width=0.5, pad=2)
        for edge in ("top", "right"):
            ax.spines[edge].set_visible(False)
        for edge in ("left", "bottom"):
            ax.spines[edge].set_linewidth(0.6)

    fig.supxlabel("Number of trees", y=0.136, fontsize=9)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=6,
        bbox_to_anchor=(0.5, 0.015),
        frameon=False,
        handlelength=2.2,
        columnspacing=1.35,
    )
    fig.savefig(
        data_dir.parent / "figures" / "plaintext_learning_curves.pdf",
        metadata={"CreationDate": None, "ModDate": None},
    )
    plt.close(fig)


if __name__ == "__main__":
    main()
