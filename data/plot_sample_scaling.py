"""Plot synthetic sample scaling (50K to 1M) in unified IEEE TIFS style.

Automatically plots LIFT across all 5 measured sizes (50K, 100K, 250K, 500K, 1M)
and will overlay baseline curves (SiGBDT, Gibbon, Guard-GBDT) once added to CSV.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import PALETTE, apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"

ROW_TICKS = [50_000, 100_000, 250_000, 500_000, 1_000_000]
ROW_LABELS = ["50k", "100k", "250k", "500k", "1M"]


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "sample_scaling.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))

    methods = {r["method"] for r in rows}
    has_baselines = len(methods - {"LIFT"}) > 0

    lift_a = {int(r["rows"]): float(r["seconds_per_tree"]) for r in rows if r["method"] == "LIFT" and r["network"] == "WAN-A"}
    lift_b = {int(r["rows"]): float(r["seconds_per_tree"]) for r in rows if r["method"] == "LIFT" and r["network"] == "WAN-B"}
    lift_tx = {int(r["rows"]): float(r["mib_per_tree"]) for r in rows if r["method"] == "LIFT" and r["network"] == "WAN-B"}

    xs = list(range(len(ROW_TICKS)))
    row_to_x = {n: i for i, n in enumerate(ROW_TICKS)}

    if has_baselines:
        fig, (ax_t, ax_tx) = plt.subplots(1, 2, figsize=(3.55, 2.05))
        fig.subplots_adjust(left=0.14, right=0.98, bottom=0.20, top=0.77, wspace=0.42)
        method_styles = [
            ("LIFT", PALETTE["lift"], "o", "-"),
            ("SiGBDT", PALETTE["sigbdt"], "s", "-"),
            ("Gibbon", PALETTE["gibbon"], "^", "--"),
            ("Guard-GBDT", PALETTE["guard"], "D", ":"),
        ]
        style_axes(ax_t)
        style_axes(ax_tx)
        for m, color, marker, ls in method_styles:
            mb = sorted((int(r["rows"]), float(r["seconds_per_tree"]), float(r["mib_per_tree"]))
                        for r in rows if r["method"] == m and r["network"] == "WAN-B")
            if not mb:
                continue
            mx = [row_to_x[n] for n, _, _ in mb if n in row_to_x]
            mt = [t for n, t, _ in mb if n in row_to_x]
            mtx = [tx for n, _, tx in mb if n in row_to_x]
            ax_t.plot(mx, mt, color=color, marker=marker, linestyle=ls, linewidth=1.35, markersize=3.8, label=m)
            ax_tx.plot(mx, mtx, color=color, marker=marker, linestyle=ls, linewidth=1.35, markersize=3.8, label=m)
        ax_t.set_yscale("log")
        ax_tx.set_yscale("log")
        ax_t.set_title("(a) WAN-B time", loc="left", pad=4)
        ax_t.set_ylabel("Time (s/tree)", labelpad=2)
        ax_tx.set_title("(b) Communication", loc="left", pad=4)
        ax_tx.set_ylabel("Comm. (MiB/tree)", labelpad=2)
        for ax in (ax_t, ax_tx):
            ax.set_xticks(xs, ROW_LABELS, fontsize=6.5)
            ax.set_xlim(-0.35, 4.35)
        handles, labels = ax_t.get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center", ncol=4, bbox_to_anchor=(0.54, 0.995),
                   frameon=False, handlelength=1.3, handletextpad=0.3, columnspacing=0.7, fontsize=6.6)
        fig.supxlabel("Training samples ($N$)", y=0.02, fontsize=8.0)
        save_pdf(fig, FIGURES / "lift_sample_scaling.pdf")
        return

    ya = [lift_a[n] for n in ROW_TICKS]
    yb = [lift_b[n] for n in ROW_TICKS]
    ytx = [lift_tx[n] for n in ROW_TICKS]

    fig, (ax_t, ax_tx) = plt.subplots(1, 2, figsize=(3.55, 1.88))
    fig.subplots_adjust(left=0.125, right=0.98, bottom=0.22, top=0.84, wspace=0.40)

    # Panel (a): Online Time (s/tree)
    style_axes(ax_t)
    ax_t.plot(xs, ya, color=PALETTE["wan_a"], marker="o", markerfacecolor="white",
              markeredgewidth=1.2, label="WAN-A")
    ax_t.plot(xs, yb, color=PALETTE["wan_b"], marker="s", label="WAN-B")
    ax_t.set_title("(a) Online time", loc="left", pad=4)
    ax_t.set_ylabel("Time (s/tree)", labelpad=2)
    ax_t.set_xticks(xs, ROW_LABELS, fontsize=6.6)
    ax_t.set_xlim(-0.35, 4.35)
    ax_t.set_ylim(0, 65)
    ax_t.set_yticks([0, 20, 40, 60])
    ax_t.legend(loc="upper left", frameon=False, handlelength=1.4, borderaxespad=0.2, labelspacing=0.2)
    # Direct value labels on endpoints & 100k without touching the x-axis
    ax_t.annotate(f"{yb[0]:.1f}", (0, yb[0]), xytext=(1, 5), textcoords="offset points",
                  ha="center", fontsize=6.4, color=PALETTE["wan_b"])
    ax_t.annotate(f"{yb[4]:.1f}", (4, yb[4]), xytext=(-3, 5), textcoords="offset points",
                  ha="center", fontsize=6.4, color=PALETTE["wan_b"])
    ax_t.annotate(f"{ya[0]:.1f}", (0, ya[0]), xytext=(7, -3.5), textcoords="offset points",
                  ha="left", va="center", fontsize=6.4, color=PALETTE["wan_a"])
    ax_t.annotate(f"{ya[4]:.1f}", (4, ya[4]), xytext=(-2, -10), textcoords="offset points",
                  ha="center", fontsize=6.4, color=PALETTE["wan_a"])

    # Panel (b): Max-Party Comm. (MiB/tree)
    style_axes(ax_tx)
    ax_tx.plot(xs, ytx, color=PALETTE["tx"], marker="D", label="WAN-A/B")
    ax_tx.set_title("(b) Communication", loc="left", pad=4)
    ax_tx.set_ylabel("Comm. (MiB/tree)", labelpad=2)
    ax_tx.set_xticks(xs, ROW_LABELS, fontsize=6.6)
    ax_tx.set_xlim(-0.35, 4.35)
    ax_tx.set_ylim(0, 49)
    ax_tx.set_yticks([0, 15, 30, 45])
    for idx, dx, dy in ((0, 1, 5), (1, 0, 5), (4, -4, 5)):
        ax_tx.annotate(f"{ytx[idx]:.1f}", (idx, ytx[idx]), xytext=(dx, dy),
                       textcoords="offset points", ha="center", fontsize=6.4, color=PALETTE["tx"])

    fig.supxlabel("Training samples ($N$)", y=0.02, fontsize=8.0)
    save_pdf(fig, FIGURES / "lift_sample_scaling.pdf")


if __name__ == "__main__":
    main()
