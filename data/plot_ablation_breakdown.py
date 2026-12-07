"""Plot unified 2-panel ablation Time + Comm. phase breakdown (WAN-B, default 100K)."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import PHASE_COLORS, PHASE_LABELS, apply_ieee_style, save_pdf, style_axes

DATA_DIR = Path(__file__).resolve().parent
FIGURES = DATA_DIR.parent / "figures"

CONFIGS = [
    ("Matched FSS", "Matched FSS"),
    ("Replace Agg", r"Replace $\Pi_{\mathrm{Agg}}$"),
    ("Replace Split", r"Replace $\Pi_{\mathrm{BestSplit}}$"),
    ("Replace Leaf", r"Replace $\Pi_{\mathrm{Leaf}}$"),
    ("Full LIFT", "Full LIFT"),
]
PHASES = ("derivatives", "aggregation", "scoring", "selection", "leaves", "other")


def main() -> None:
    apply_ieee_style()
    with (DATA_DIR / "ablation_breakdown.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))

    time_map = {(r["config"], r["phase"]): float(r["seconds_per_tree"]) for r in rows}
    tx_map = {(r["config"], r["phase"]): float(r["mib_per_tree"]) for r in rows}

    fig, (ax_t, ax_tx) = plt.subplots(1, 2, figsize=(7.14, 1.92), sharey=True)
    fig.subplots_adjust(left=0.145, right=0.985, bottom=0.19, top=0.76, wspace=0.12)

    ys = list(range(len(CONFIGS)))
    bar_h = 0.56

    lift_time = sum(time_map[("Full LIFT", p)] for p in PHASES)
    lift_tx = sum(tx_map[("Full LIFT", p)] for p in PHASES)

    for ax, value_map, title, xlabel, xlim, lift_ref, unit_fmt in (
        (ax_t, time_map, "(a) WAN-B online time breakdown", "Online time (s/tree)", 69.0, lift_time, "{:.2f}"),
        (ax_tx, tx_map, "(b) Communication breakdown", "Communication (MiB/tree)", 50.0, lift_tx, "{:.2f}"),
    ):
        style_axes(ax, grid_axis="x")
        lefts = [0.0] * len(CONFIGS)
        for phase in PHASES:
            vals = [value_map[(cfg, phase)] for cfg, _ in CONFIGS]
            ax.barh(
                ys, vals, left=lefts, height=bar_h,
                color=PHASE_COLORS[phase], edgecolor="white", linewidth=0.35,
                label=PHASE_LABELS[phase],
            )
            lefts = [l + v for l, v in zip(lefts, vals)]

        for idx, total in enumerate(lefts):
            ratio = total / lift_ref
            if CONFIGS[idx][0] == "Full LIFT":
                label_txt = f"{unit_fmt.format(total)} (1.0×)"
                weight = "bold"
                color = "#0F766E"
            else:
                label_txt = f"{unit_fmt.format(total)} ({ratio:.1f}×)"
                weight = "normal"
                color = "#1E293B"
            ax.text(total + xlim * 0.015, idx, label_txt, va="center", ha="left",
                    fontsize=7.0, fontweight=weight, color=color)

        ax.set_title(title, loc="left", pad=5)
        ax.set_xlabel(xlabel, labelpad=3)
        ax.set_xlim(0, xlim)

    ax_t.set_yticks(ys, [lbl for _, lbl in CONFIGS])
    ax_t.invert_yaxis()
    ax_tx.tick_params(axis="y", length=0)

    handles, labels = ax_t.get_legend_handles_labels()
    fig.legend(
        handles, labels, loc="upper center", ncol=6,
        bbox_to_anchor=(0.54, 0.995), frameon=False,
        handlelength=1.1, handletextpad=0.35, columnspacing=0.95, fontsize=7.2,
    )
    save_pdf(fig, FIGURES / "lift_ablation_breakdown.pdf")


if __name__ == "__main__":
    main()
