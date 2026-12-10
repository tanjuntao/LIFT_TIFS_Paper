"""Plot measured sample-scaling points on the common active-online boundary."""

from __future__ import annotations

import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter
from plot_style import PALETTE, apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"

ROW_TICKS = (50_000, 100_000, 250_000, 500_000, 1_000_000)
ROW_LABELS = ("50K", "100K", "250K", "500K", "1M")
METHOD_STYLES = (
    ("LIFT", PALETTE["lift"], "o", "-"),
    ("SiGBDT", PALETTE["sigbdt"], "s", "--"),
    ("Guard-GBDT", PALETTE["guard"], "D", "-."),
    ("Gibbon-R64", PALETTE["gibbon"], "^", ":"),
)
PANELS = (
    ("(a) WAN-A time", "WAN-A", "seconds_per_tree", "s/tree", (5, 1200)),
    ("(b) WAN-B time", "WAN-B", "seconds_per_tree", "s/tree", (5, 1200)),
    ("(c) WAN-B communication", "WAN-B", "mib_per_tree", "MiB/tree", (2, 3000)),
)


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "sample_scaling.csv").open(newline="") as stream:
        rows = {
            (int(row["rows"]), row["network"], row["method"]): row
            for row in csv.DictReader(stream)
        }

    fig, axes = plt.subplots(1, 3, figsize=(7.14, 1.98))
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.25, top=0.76, wspace=0.38)
    for ax, (title, network, metric, unit, limits) in zip(axes, PANELS):
        style_axes(ax)
        for method, color, marker, line in METHOD_STYLES:
            values = [float(rows[n, network, method][metric]) if (n, network, method) in rows else math.nan
                      for n in ROW_TICKS]
            ax.plot(ROW_TICKS, values, color=color, marker=marker, linestyle=line, label=method)

        ax.set_title(title, loc="left", pad=4)
        ax.set_xscale("log")
        ax.set_xticks(ROW_TICKS, ROW_LABELS)
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.tick_params(axis="x", which="minor", bottom=False)
        ax.set_xlim(42_000, 1_180_000)
        ax.set_yscale("log")
        ax.set_ylim(*limits)
        ax.set_yticks((10, 100, 1000), ("10", "100", "1,000"))
        ax.set_ylabel(unit, labelpad=2)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=4, frameon=False)
    fig.supxlabel("Training rows ($N$)", y=0.025, fontsize=8.0)
    save_pdf(fig, FIGURES / "lift_sample_scaling.pdf")


if __name__ == "__main__":
    main()
