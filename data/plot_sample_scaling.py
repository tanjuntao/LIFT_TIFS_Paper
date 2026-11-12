"""Draw measured synthetic scaling on the two WAN links."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


DATA_DIR = Path(__file__).resolve().parent


def main():
    with (DATA_DIR / "sample_scaling.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))

    plt.rcParams.update(
        {"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42, "axes.linewidth": 0.6}
    )
    figure, (latency, volume) = plt.subplots(1, 2, figsize=(3.47, 1.80))
    figure.subplots_adjust(left=0.14, right=0.98, bottom=0.33, top=0.85, wspace=0.43)

    colors = ("#3269a8", "#ce7837")
    for network, color, marker in zip(("WAN-A", "WAN-B"), colors, ("o", "s")):
        points = [row for row in rows if row["network"] == network]
        latency.plot(
            [int(row["rows"]) for row in points], [float(row["seconds_per_tree"]) for row in points],
            marker=marker, color=color, label=network, linewidth=1.4, markersize=4,
        )
    first_link = [row for row in rows if row["network"] == "WAN-A"]
    second_link = [row for row in rows if row["network"] == "WAN-B"]
    assert [(row["rows"], row["mib_per_tree"]) for row in first_link] == [
        (row["rows"], row["mib_per_tree"]) for row in second_link
    ]
    volume.plot(
        [int(row["rows"]) for row in first_link], [float(row["mib_per_tree"]) for row in first_link],
        marker="D", color="#2d8b70", linewidth=1.4, markersize=4,
    )
    for axis in (latency, volume):
        axis.set_xticks([250_000, 500_000, 1_000_000], ["250K", "500K", "1M"])
        axis.grid(axis="y", color="#d1d3d9", linewidth=0.55)
        axis.set_axisbelow(True)
        axis.spines[["right", "top"]].set_visible(False)
    latency.set(ylim=(0, 60), title="Time (s/tree)")
    volume.set(ylim=(0, 45), title="TX (MiB/tree)")
    latency.legend(loc="upper left", frameon=False, fontsize=7, handlelength=1.5, borderpad=0)
    figure.supxlabel("Training rows", y=0.04, fontsize=8)
    figure.savefig(DATA_DIR.parent / "figures/lift_sample_scaling.pdf")
    plt.close(figure)


if __name__ == "__main__":
    main()
