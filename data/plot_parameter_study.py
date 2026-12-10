"""Plot per-tree active-online time and communication for the WAN-B sweeps."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import PALETTE, apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"

PANELS = (
    ("F", "Features ($F$)", (8, 16, 32, 64)),
    ("D_root0", "Tree depth ($D$)", (3, 4, 5, 6)),
    ("B", "Bins per feature ($B$)", (4, 8, 16, 32)),
    ("T", "Trees ($T$)", (5, 10, 15, 20)),
)
TIME_MAX = 30
TRAFFIC_MAX = 10


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "parameter_study.csv").open(newline="") as stream:
        measurements = {
            (row["parameter"], int(row["value"])): (
                float(row["seconds_per_tree"]), float(row["max_tx_mib_per_tree"])
            )
            for row in csv.DictReader(stream)
        }

    fig, axes = plt.subplots(1, 4, figsize=(7.14, 1.82), sharey=True)
    fig.subplots_adjust(left=0.07, right=0.925, bottom=0.24, top=0.80, wspace=0.29)

    for ax, (parameter, xlabel, values) in zip(axes, PANELS):
        style_axes(ax)
        xs = range(len(values))
        times, traffic = zip(*(measurements[parameter, value] for value in values))
        tx_axis = ax.twinx()
        tx_axis.spines["top"].set_visible(False)
        tx_axis.spines["left"].set_visible(False)
        tx_axis.spines["right"].set_color(PALETTE["tx_alt"])
        tx_axis.tick_params(axis="y", colors=PALETTE["tx_alt"], labelright=ax is axes[-1])
        tx_axis.set_ylim(0, TRAFFIC_MAX)
        tx_axis.set_yticks([0, 2, 4, 6, 8, 10])

        tx_line, = tx_axis.plot(
            xs, traffic, color=PALETTE["tx_alt"], linestyle="--", marker="^",
            markerfacecolor="white", label="Sender traffic",
        )
        time_line, = ax.plot(xs, times, color=PALETTE["lift"], marker="o", label="Online time")
        for x, time, amount in zip(xs, times, traffic):
            below = time <= amount * TIME_MAX / TRAFFIC_MAX
            ax.annotate(
                f"{time:.1f}", (x, time), xytext=(0, -6 if below else 4),
                textcoords="offset points", ha="center", va="top" if below else "bottom",
                fontsize=7, color=PALETTE["lift"],
            )
        ax.set_xlabel(xlabel, labelpad=3)
        ax.set_xticks(xs, [str(value) for value in values])
        ax.set_xlim(-0.35, len(values) - 0.65)
        ax.set_ylim(0, TIME_MAX)
        ax.set_yticks([0, 10, 20, 30])

    axes[0].set_ylabel("Time (s/tree)", color=PALETTE["lift"])
    tx_axis.set_ylabel("Traffic (MiB/tree)", color=PALETTE["tx_alt"])
    fig.legend(handles=[time_line, tx_line], loc="upper center", ncol=2, frameon=False)
    save_pdf(fig, FIGURES / "parameter_study.pdf")


if __name__ == "__main__":
    main()
