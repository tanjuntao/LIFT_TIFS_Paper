"""Draw isolated protocol measurements on a two-party in-memory link.

The CSV transcribes the displayed values in supplement_experiments.tex,
Tables supp-layer and supp-leaf, checked against the A02 experiment summary.
All calls use 100K samples. Histogram calls use 16 features and 8 bins;
scoring calls use 112 candidates per node. Leaf calls use 8 parent nodes
and 16 leaves. TX is the larger party's application-layer send volume.

The histogram root call initializes the masks. Subsequent histogram calls
start from established partitions and tree-level G/H wires; their zero TX
does not include partition updates. Terminal statistics start from parent
state and final splits. Prediction update starts from retained routing state
and shared leaf weights. These are per-call measurements, not WAN timings.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullLocator


DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"
REFERENCE_COLOR = "#3269a8"
LIFT_COLOR = "#2d8b70"
NODES = (1, 2, 4, 8)


def style_axis(axis):
    axis.spines[["right", "top"]].set_visible(False)
    axis.tick_params(length=2, pad=3)
    axis.grid(axis="y", color="#d1d3d9", linewidth=0.4, alpha=0.7)
    axis.set_axisbelow(True)


def layer_lines(axis, rows, operation, metric, methods):
    for method, color, marker in zip(
        methods, (REFERENCE_COLOR, LIFT_COLOR), ("s", "o")
    ):
        series = {
            int(row["layer_nodes"]): float(row[metric])
            for row in rows
            if row["operation"] == operation and row["implementation"] == method
        }
        axis.plot(
            NODES, [series[node] for node in NODES], color=color,
            marker=marker, markersize=3.4, linewidth=1.1, label=method,
        )
    axis.set_xscale("log", base=2)
    axis.set_xlim(0.88, 9.1)
    axis.set_xticks(NODES, [str(node) for node in NODES])
    axis.set_xlabel("Nodes in layer", labelpad=2)
    axis.legend(loc="upper left", frameon=False, handlelength=1.7,
                borderaxespad=0.2, labelspacing=0.25)


def plot_microbenchmarks():
    with (DATA_DIR / "microbenchmarks.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))

    figure, axes = plt.subplots(2, 2, figsize=(7.12, 3.2))
    figure.subplots_adjust(
        left=0.087, right=0.985, bottom=0.15, top=0.93,
        hspace=0.70, wspace=0.36,
    )
    for axis in axes.flat:
        style_axis(axis)

    axis = axes[0, 0]
    layer_lines(axis, rows, "histogram", "local_time_ms", ("Batched FSS", "LIFT"))
    axis.set_title("(a) Histogram aggregation time", loc="left", fontsize=8.5, pad=5)
    axis.set_yscale("log")
    axis.set_ylim(10, 4000)
    axis.set_yticks([10, 100, 1000], ["10", "100", "1,000"])
    axis.yaxis.set_minor_locator(NullLocator())
    axis.set_ylabel("Local time (ms)", labelpad=3)

    axis = axes[0, 1]
    layer_lines(axis, rows, "histogram", "max_party_tx_kib", ("Batched FSS", "LIFT"))
    axis.set_title("(b) Histogram aggregation TX", loc="left", fontsize=8.5, pad=5)
    axis.set_ylim(-300, 7200)
    axis.set_yticks([0, 2000, 4000, 6000])
    axis.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}"))
    axis.set_ylabel("TX (KiB)", labelpad=3)
    axis.set_xticks(NODES, ["1 (root)", "2", "4", "8"])
    for node in (2, 4, 8):
        axis.annotate("0", (node, 0), xytext=(0, 5), textcoords="offset points",
                      ha="center", color=LIFT_COLOR, fontsize=7.5)

    axis = axes[1, 0]
    layer_lines(
        axis, rows, "scoring", "max_party_tx_kib",
        ("Newton reciprocal", "LIFT residual-log"),
    )
    axis.set_title("(c) Split scoring TX", loc="left", fontsize=8.5, pad=5)
    axis.set_ylim(0, 440)
    axis.set_yticks([0, 100, 200, 300, 400])
    axis.set_ylabel("TX (KiB)", labelpad=3)

    axis = axes[1, 1]
    axis.set_title("(d) Leaf operations TX", loc="left", fontsize=8.5, pad=5)
    for index, (operation, reference) in enumerate(
        (("terminal_statistics", "Gated reduction"),
         ("prediction_update", "FSS membership"))
    ):
        points = []
        for method, offset, color, marker in (
            (reference, -0.16, REFERENCE_COLOR, "s"),
            ("LIFT", 0.16, LIFT_COLOR, "o"),
        ):
            value = next(
                float(row["max_party_tx_kib"]) for row in rows
                if row["operation"] == operation and row["implementation"] == method
            )
            position = index + offset
            points.append((position, value))
            axis.plot(position, value, marker=marker, color=color, markersize=4,
                      linestyle="none", label=("Reference" if offset < 0 else "LIFT")
                      if index == 0 else None)
            axis.annotate(
                f"{value:,.2f}", (position, value), xytext=(0, 5),
                textcoords="offset points", ha="center", va="bottom", fontsize=7.5,
            )
        axis.plot(*zip(*points), color="#aeb2ba", linewidth=0.7, zorder=0)
    axis.set_yscale("log")
    axis.set_ylim(0.1, 180000)
    axis.set_yticks([0.1, 1, 10, 100, 1000, 10000],
                   ["0.1", "1", "10", "100", "1,000", "10,000"])
    axis.yaxis.set_minor_locator(NullLocator())
    axis.set_xlim(-0.48, 1.48)
    axis.set_xticks(
        [0, 1],
        ["Terminal statistics\n(ref.: gated reduction)",
         "Prediction update\n(ref.: FSS membership)"],
    )
    axis.set_ylabel("TX (KiB)", labelpad=3)
    axis.legend(loc="upper right", frameon=False, ncol=2, handletextpad=0.4,
                handlelength=0.8, columnspacing=0.8, borderaxespad=0.0)

    figure.savefig(FIGURES / "lift_microbenchmarks.pdf")
    figure.savefig(FIGURES / "lift_microbenchmarks.png", dpi=220)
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
    plot_microbenchmarks()


if __name__ == "__main__":
    main()
