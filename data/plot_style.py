"""Unified IEEE TIFS / Security Big-4 publication styling for all LIFT figures."""

from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt

# Cohesive, colorblind-safe Okabe-Ito / IEEE palette
PALETTE = {
    "lift": "#0F766E",         # Hero deep teal
    "lift_light": "#2DD4BF",
    "matched": "#3B6EA5",      # Steel blue (Matched FSS / primary reference)
    "sigbdt": "#2563EB",       # Royal blue
    "gibbon": "#D97706",       # Warm amber
    "guard": "#C0392B",        # Muted crimson
    "wan_a": "#2563EB",        # WAN-A blue
    "wan_b": "#D97706",        # WAN-B amber-orange
    "tx": "#0F766E",           # TX teal
    "tx_alt": "#475569",       # Secondary slate for dual-axis TX
    "gray": "#64748B",
    "grid": "#D8DEE9",
}

PHASE_COLORS = {
    "derivatives": "#7A869A",  # Neutral cool slate
    "aggregation": "#2B6CB0",  # Deep blue (\Pi_Agg)
    "scoring": "#D97724",      # Amber orange (\Pi_BestSplit scoring)
    "selection": "#EAB308",    # Warm gold (\Pi_BestSplit GC32)
    "leaves": "#0F766E",       # Hero teal (\Pi_Leaf)
    "other": "#CBD5E1",        # Light gray
}

PHASE_LABELS = {
    "derivatives": "Derivatives",
    "aggregation": r"Aggregation ($\Pi_{\mathrm{Agg}}$)",
    "scoring": r"Scoring ($\Pi_{\mathrm{BestSplit}}$)",
    "selection": r"Selection ($\Pi_{\mathrm{BestSplit}}$)",
    "leaves": r"Leaf layer ($\Pi_{\mathrm{Leaf}}$)",
    "other": "Other",
}


def apply_ieee_style() -> None:
    """Apply consistent IEEEtran-compatible typography and clean vector styling."""
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "mathtext.fontset": "dejavusans",
            "font.size": 8.0,
            "axes.titlesize": 8.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 8.0,
            "xtick.labelsize": 7.5,
            "ytick.labelsize": 7.5,
            "legend.fontsize": 7.4,
            "axes.linewidth": 0.65,
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "xtick.major.size": 2.6,
            "ytick.major.size": 2.6,
            "lines.linewidth": 1.35,
            "lines.markersize": 4.2,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "savefig.pad_inches": 0.03,
        }
    )


def style_axes(ax, grid_axis: str = "y") -> None:
    """Clean top/right spines, crisp subtle gridlines."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.65)
    ax.spines["bottom"].set_linewidth(0.65)
    ax.tick_params(pad=2.5)
    if grid_axis:
        ax.grid(axis=grid_axis, color=PALETTE["grid"], linewidth=0.5, alpha=0.8)
    ax.set_axisbelow(True)


def save_pdf(fig, path) -> None:
    fig.savefig(path, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
