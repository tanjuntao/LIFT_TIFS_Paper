"""Plot 1x4 full-width dual-axis parameter sensitivity (WAN-B Time + Comm.)."""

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


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "parameter_study.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))

    by_param = {}
    for r in rows:
        by_param.setdefault(r["parameter"], {})[int(r["value"])] = (
            float(r["seconds_per_tree"]),
            float(r["max_tx_mib_per_tree"]),
            r["timing_contract"],
        )

    fig, axes = plt.subplots(1, 4, figsize=(7.14, 1.82))
    fig.subplots_adjust(left=0.068, right=0.935, bottom=0.22, top=0.77, wspace=0.34)

    for idx, (ax, (param, xlabel, values)) in enumerate(zip(axes, PANELS)):
        style_axes(ax, grid_axis="y")
        xs = list(range(len(values)))
        times = [by_param[param][v][0] for v in values]
        txs = [by_param[param][v][1] for v in values]
        contracts = [by_param[param][v][2] for v in values]

        # Plot comm. on secondary axis first so Time sits visually on top
        ax2 = ax.twinx()
        ax2.spines["top"].set_visible(False)
        ax2.spines["left"].set_visible(False)
        ax2.spines["right"].set_linewidth(0.6)
        ax2.spines["right"].set_color(PALETTE["tx_alt"])
        ax2.tick_params(axis="y", labelsize=7.0, colors=PALETTE["tx_alt"],
                        length=2.2, width=0.55, pad=2)
        tx_line, = ax2.plot(
            xs, txs, color=PALETTE["tx_alt"], linestyle="--", linewidth=1.15,
            marker="^", markersize=3.6, markerfacecolor="white", markeredgewidth=0.9,
            label="Comm. (MiB/tree)",
        )
        ax2.set_ylim(0, 12.2)
        ax2.set_yticks([0, 4, 8, 12])
        if idx == 3:
            ax2.set_ylabel("Comm. (MiB/tree)", color=PALETTE["tx_alt"], labelpad=3)
        else:
            ax2.set_yticklabels([])

        # Connect contiguous points that share the same timing contract; dotted connector across contract shifts
        for i in range(len(xs) - 1):
            same = contracts[i] == contracts[i + 1]
            ax.plot(
                xs[i : i + 2], times[i : i + 2],
                color=PALETTE["lift"],
                linestyle="-" if same else ":",
                linewidth=1.35 if same else 1.0,
                zorder=3,
            )

        for x, t, tx_val, c in zip(xs, times, txs, contracts):
            is_active = c == "active_online"
            ax.plot(
                x, t, color=PALETTE["lift"],
                marker="s" if is_active else "o",
                markersize=4.3,
                markerfacecolor="white" if is_active else PALETTE["lift"],
                markeredgewidth=1.2,
                zorder=4,
            )
            # Place time label cleanly away from the secondary TX curve
            tx_in_time_scale = tx_val * (38.0 / 12.2)
            place_below = t <= tx_in_time_scale + 3.0
            ax.annotate(
                f"{t:.1f}", (x, t),
                xytext=(0, -9.5 if place_below else 5.5),
                textcoords="offset points",
                ha="center", va="top" if place_below else "bottom",
                fontsize=6.5, fontweight="bold", color=PALETTE["lift"],
            )

        ax.set_xlabel(xlabel, labelpad=3)
        ax.set_xticks(xs, [str(v) for v in values])
        ax.set_xlim(-0.35, len(values) - 0.65)
        ax.set_ylim(0, 40)
        ax.set_yticks([0, 10, 20, 30, 40])
        if idx == 0:
            ax.set_ylabel("WAN-B time (s/tree)", color=PALETTE["lift"], labelpad=3)
        else:
            ax.set_yticklabels([])

    # Shared legend across top (automatically collapses to 2 entries once all points share one contract)
    all_contracts = {r["timing_contract"] for r in rows}
    h_tx = plt.Line2D([0], [0], color=PALETTE["tx_alt"], linestyle="--", marker="^",
                      markerfacecolor="white", markeredgewidth=0.9, markersize=3.8,
                      linewidth=1.15, label="Communication (MiB/tree)")
    if len(all_contracts) == 1:
        h_time = plt.Line2D([0], [0], color=PALETTE["lift"], marker="o", markerfacecolor=PALETTE["lift"],
                            markeredgewidth=1.2, markersize=4.3, linewidth=1.35,
                            label="WAN-B online time (s/tree)")
        handles = [h_time, h_tx]
    else:
        h_act = plt.Line2D([0], [0], color=PALETTE["lift"], marker="s", markerfacecolor="white",
                           markeredgewidth=1.2, markersize=4.3, linewidth=1.35,
                           label="Time: active-online (s/tree)")
        h_con = plt.Line2D([0], [0], color=PALETTE["lift"], marker="o", markerfacecolor=PALETTE["lift"],
                           markeredgewidth=1.2, markersize=4.3, linewidth=1.35,
                           label="Time: continuous-online (s/tree)")
        handles = [h_act, h_con, h_tx]
    fig.legend(
        handles=handles, loc="upper center", ncol=len(handles),
        bbox_to_anchor=(0.50, 0.995), frameon=False,
        handlelength=1.8, columnspacing=1.4, fontsize=7.3,
    )
    save_pdf(fig, FIGURES / "parameter_study.pdf")


if __name__ == "__main__":
    main()
