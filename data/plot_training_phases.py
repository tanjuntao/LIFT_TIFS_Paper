"""Draw the default training phases and matched ablation phase costs."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"
METHODS = ("LIFT", "SiGBDT", "Guard-GBDT", "Gibbon")
ABLATIONS = ("LIFT", "Weighted aggregation", "Split selection", "Leaf protocol")
PHASES = {
    "derivatives": ("Derivatives", "#767b87"),
    "aggregation": ("Aggregation", "#3269a8"),
    "scoring": ("Scoring", "#ce7837"),
    "selection": ("Selection", "#e9bb50"),
    "leaves": ("Leaf layer", "#2d8b70"),
    "other": ("Other", "#d1d3d9"),
}


def phase_plot(axis, phases, methods, *, normalized):
    totals = [sum(phases[method, phase] for phase in PHASES) for method in methods]
    offsets = [0.0] * len(methods)
    for phase, (label, color) in PHASES.items():
        widths = [phases[method, phase] for method in methods]
        if normalized:
            widths = [width / total for width, total in zip(widths, totals)]
        axis.barh(range(len(methods)), widths, left=offsets, height=0.61, color=color, label=label)
        offsets = [offset + width for offset, width in zip(offsets, widths)]

    for index, (offset, total) in enumerate(zip(offsets, totals)):
        axis.annotate(
            f"{total:.2f}", (offset, index), xytext=(4, 0), textcoords="offset points",
            va="center", annotation_clip=False,
        )
    axis.set_yticks(range(len(methods)), methods)
    axis.invert_yaxis()
    axis.tick_params(axis="y", length=0, pad=4)
    axis.tick_params(axis="x", length=2, pad=3)
    axis.spines[["left", "right", "top"]].set_visible(False)


def plot_training_phases():
    with (DATA_DIR / "training_phases.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))

    figure, axes = plt.subplots(1, 2, figsize=(7.12, 1.79))
    figure.subplots_adjust(left=0.108, right=0.902, bottom=0.27, top=0.86, wspace=0.68)
    for axis, network in zip(axes, ("WAN-A", "WAN-B")):
        seconds = {
            (row["method"], row["phase"]): float(row["seconds_per_tree"])
            for row in rows if row["network"] == network
        }
        phase_plot(axis, seconds, METHODS, normalized=True)
        axis.set_title(network, fontsize=9)
        axis.set_xlim(0, 1)
        axis.set_xticks([0, 0.25, 0.50, 0.75, 1])
        axis.xaxis.set_major_formatter(PercentFormatter(xmax=1))

    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="lower center", ncol=6, frameon=False)
    figure.savefig(FIGURES / "lift_training_phases.pdf")
    plt.close(figure)


def plot_ablation_phases():
    with (DATA_DIR / "ablation_phases.csv").open(newline="") as source:
        phases = {
            (row["replacement"], row["phase"]): float(row["seconds_per_tree"])
            for row in csv.DictReader(source)
        }

    figure, axis = plt.subplots(figsize=(3.47, 1.79))
    figure.subplots_adjust(left=0.29, right=0.91, bottom=0.26, top=0.94)
    phase_plot(axis, phases, ABLATIONS, normalized=False)
    axis.set_xlim(0, 36)
    axis.set_xticks([0, 10, 20, 30])
    axis.set_yticklabels(("Full LIFT", "Agg. replaced", "Split replaced", "Leaf replaced"))
    axis.set_xlabel("Online time (s/tree)", labelpad=2)
    figure.savefig(FIGURES / "lift_ablation_phases.pdf")
    plt.close(figure)


def main():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 8,
            "pdf.fonttype": 42,
            "axes.linewidth": 0.6,
        }
    )
    plot_training_phases()
    plot_ablation_phases()


if __name__ == "__main__":
    main()
