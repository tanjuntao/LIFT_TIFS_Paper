"""Plot 4-panel isolated protocol microbenchmarks in unified IEEE TIFS style.

Panel (d) uses a clean log-scale grouped bar chart with reduction badges instead
of a diagonal slopegraph.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullLocator
from plot_style import PALETTE, apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"
NODES = (1, 2, 4, 8)


def layer_lines(ax, rows, operation, metric, methods):
    styles = (
        (PALETTE["matched"], "s", "white"),
        (PALETTE["lift"], "o", PALETTE["lift"]),
    )
    for method, (color, marker, mfc) in zip(methods, styles):
        series = {
            int(r["layer_nodes"]): float(r[metric])
            for r in rows
            if r["operation"] == operation and r["implementation"] == method
        }
        ax.plot(
            NODES, [series[n] for n in NODES], color=color, marker=marker,
            markerfacecolor=mfc, markeredgewidth=1.1, markersize=4.0,
            linewidth=1.35, label=method,
        )
    ax.set_xscale("log", base=2)
    ax.set_xlim(0.86, 9.4)
    ax.set_xticks(NODES, [str(n) for n in NODES])
    ax.set_xlabel("Nodes in layer", labelpad=2)
    ax.legend(loc="upper left", frameon=False, handlelength=1.6,
              borderaxespad=0.2, labelspacing=0.25)


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "microbenchmarks.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))

    fig, axes = plt.subplots(2, 2, figsize=(7.14, 2.72))
    fig.subplots_adjust(left=0.082, right=0.985, bottom=0.16, top=0.92,
                        hspace=0.72, wspace=0.30)

    # (a) Histogram aggregation local time
    ax = axes[0, 0]
    style_axes(ax)
    layer_lines(ax, rows, "histogram", "local_time_ms", ("Batched FSS", "LIFT"))
    ax.set_title("(a) Histogram aggregation local time", loc="left", pad=4)
    ax.set_yscale("log")
    ax.set_ylim(10, 4500)
    ax.set_yticks([10, 100, 1000], ["10", "100", "1,000"])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_ylabel("Local time (ms)", labelpad=3)
    ax.annotate("29.4×", (8, 61.93), xytext=(-4, -13), textcoords="offset points",
                ha="right", fontsize=7.0, fontweight="bold", color=PALETTE["lift"])

    # (b) Histogram comm. (excl. path bits)
    ax = axes[0, 1]
    style_axes(ax)
    layer_lines(ax, rows, "histogram", "max_party_tx_kib", ("Batched FSS", "LIFT"))
    ax.set_title("(b) Histogram comm. (excl. path bits)", loc="left", pad=4)
    ax.set_ylim(-350, 7400)
    ax.set_yticks([0, 2000, 4000, 6000])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_ylabel("Comm. (KiB)", labelpad=3)
    ax.set_xticks(NODES, ["1 (root)", "2", "4", "8"])
    for node in (2, 4, 8):
        ax.annotate("0", (node, 0), xytext=(0, 5), textcoords="offset points",
                    ha="center", fontsize=7.0, fontweight="bold", color=PALETTE["lift"])

    # (c) Split scoring comm.
    ax = axes[1, 0]
    style_axes(ax)
    layer_lines(ax, rows, "scoring", "max_party_tx_kib",
                ("Newton reciprocal", "LIFT residual-log"))
    ax.set_title("(c) Split scoring comm. ($K=112$)", loc="left", pad=4)
    ax.set_ylim(0, 445)
    ax.set_yticks([0, 100, 200, 300, 400])
    ax.set_ylabel("Comm. (KiB)", labelpad=3)
    ax.annotate("7.4×", (8, 51.15), xytext=(-2, 7), textcoords="offset points",
                ha="right", fontsize=7.0, fontweight="bold", color=PALETTE["lift"])

    # (d) Leaf operations comm. — Clean log-scale grouped bar chart!
    ax = axes[1, 1]
    style_axes(ax)
    ax.set_title("(d) Leaf operations comm. (16 leaves)", loc="left", pad=4)
    ops = [
        ("terminal_statistics", "Gated reduction", "Terminal stats\n(ref.: gated red.)"),
        ("prediction_update", "FSS membership", "Prediction update\n(ref.: FSS memb.)"),
    ]
    xs = [0.0, 1.0]
    w = 0.28
    ref_vals = [
        next(float(r["max_party_tx_kib"]) for r in rows
             if r["operation"] == op and r["implementation"] == ref)
        for op, ref, _ in ops
    ]
    lift_vals = [
        next(float(r["max_party_tx_kib"]) for r in rows
             if r["operation"] == op and r["implementation"] == "LIFT")
        for op, _, _ in ops
    ]
    ax.bar([x - w / 2 - 0.02 for x in xs], ref_vals, width=w,
           color=PALETTE["matched"], edgecolor="white", linewidth=0.5, label="Reference")
    ax.bar([x + w / 2 + 0.02 for x in xs], lift_vals, width=w,
           color=PALETTE["lift"], edgecolor="white", linewidth=0.5, label="LIFT")

    for x, rv, lv in zip(xs, ref_vals, lift_vals):
        ax.annotate(f"{rv:,.0f}" if rv >= 1000 else f"{rv:.1f}",
                    (x - w / 2 - 0.02, rv), xytext=(0, 3), textcoords="offset points",
                    ha="center", va="bottom", fontsize=6.9, color=PALETTE["matched"])
        ratio = rv / lv
        ax.annotate(f"{lv:.2f}\n({ratio:.0f}×)",
                    (x + w / 2 + 0.02, lv), xytext=(0, 3), textcoords="offset points",
                    ha="center", va="bottom", fontsize=6.8, fontweight="bold",
                    color=PALETTE["lift"])

    ax.set_yscale("log")
    ax.set_ylim(0.1, 120000)
    ax.set_yticks([0.1, 1, 10, 100, 1000, 10000],
                  ["0.1", "1", "10", "100", "1,000", "10,000"])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlim(-0.55, 1.55)
    ax.set_xticks(xs, [lbl for _, _, lbl in ops])
    ax.set_ylabel("Comm. (KiB)", labelpad=3)
    ax.legend(loc="upper right", frameon=False, ncol=2, handlelength=1.1,
              columnspacing=0.8, borderaxespad=0.1)

    save_pdf(fig, FIGURES / "lift_microbenchmarks.pdf")
    # Also save PNG preview for quick checks
    fig_dummy = None


if __name__ == "__main__":
    main()
