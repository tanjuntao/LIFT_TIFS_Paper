"""Render the WAN-B one-parameter-at-a-time measurements as a vector PDF."""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


PANELS = (
    ("F", r"Features ($F$)", (8, 16, 32, 64)),
    ("D_root0", r"Tree depth ($D$)", (3, 4, 5, 6)),
    ("B", r"Bins ($B$)", (4, 8, 16, 32)),
    ("T", r"Trees ($T$)", (5, 10, 15, 20)),
)
INK = "#1A476C"
MARKERS = {
    "active_online": dict(marker="s", markerfacecolor="white"),
    "ready_continuous_online_v1": dict(marker="o", markerfacecolor=INK),
}


def main():
    data_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=data_dir / "parameter_study.csv")
    parser.add_argument("--output", type=Path,
                        default=data_dir.parent / "figures" / "parameter_study.pdf")
    args = parser.parse_args()

    with args.csv.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    points = {(row["parameter"], int(row["value"])): row for row in rows}
    if len(points) != len(rows):
        raise ValueError("Duplicate measurement for one parameter and value.")

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8,
        "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42,
        "text.color": "#23272C",
        "axes.labelcolor": "#23272C",
        "xtick.color": "#23272C",
        "ytick.color": "#23272C",
    })
    figure, axes = plt.subplots(2, 2, figsize=(3.47, 2.85), sharey=True)
    figure.subplots_adjust(left=0.17, right=0.98, top=0.97, bottom=0.15, wspace=0.22, hspace=0.54)

    for axis, (key, label, levels) in zip(axes.flat, PANELS):
        for position, level in enumerate(levels):
            point = points.get((key, level))
            if point is None or not point["seconds_per_tree"]:
                continue
            seconds = float(point["seconds_per_tree"])
            axis.plot(position, seconds, linestyle="none", markersize=4.2,
                      markeredgecolor=INK, markeredgewidth=1,
                      **MARKERS[point["timing_contract"]])
            axis.annotate(f"{seconds:.1f}", (position, seconds),
                          xytext=(0, 5), textcoords="offset points",
                          ha="center", va="bottom", fontsize=7.1, color=INK)

        axis.set(xlim=(-0.42, len(levels) - 0.58), ylim=(0, 37),
                 xticks=range(len(levels)), xticklabels=levels,
                 yticks=(0, 10, 20, 30), xlabel=label)
        axis.grid(axis="y", color="#E0E5EA", linewidth=0.55, zorder=0)
        axis.tick_params(axis="both", which="major", length=2.2, width=0.55, pad=2.2)
        for side in ("top", "right"):
            axis.spines[side].set_visible(False)
        for side in ("bottom", "left"):
            axis.spines[side].set_color("#B4BDC6")
            axis.spines[side].set_linewidth(0.65)

    figure.supylabel("Online time (s/tree)", x=0.025, fontsize=8)
    figure.savefig(args.output, metadata={
        "Title": "WAN-B parameter sensitivity",
        "CreationDate": None,
        "ModDate": None,
    })


if __name__ == "__main__":
    main()
