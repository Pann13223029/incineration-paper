#!/usr/bin/env python3
"""Thesis Figure 1: the share of facilities with a generator and the share of waste handled."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
FIGURE_DIR = Path(__file__).resolve().parent
DATA_PATH = ROOT / "output" / "fleet_decomposition.csv"
PNG_OUT = FIGURE_DIR / "thesis_shares.png"
PDF_OUT = FIGURE_DIR / "thesis_shares.pdf"

INK = "#1a1a1a"
MUTED = "#6a6a6a"
GRID = "#d8d8d8"

# column, end label, color, line style, marker
SERIES = (
    ("throughput_coverage_pct", "Share of the waste handled\nat facilities that generate", MUTED, "--", "s"),
    ("facility_participation_pct", "Share of facilities\nwith a generator", INK, "-", "o"),
)


def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise SystemExit("Run the fleet decomposition analysis before thesis Figure 1.")
    data = pd.read_csv(DATA_PATH).sort_values("fiscal_year")
    if data["fiscal_year"].tolist() != list(range(2005, 2025)):
        raise ValueError("Thesis Figure 1 expects one row for each year FY2005-FY2024.")
    for column, *_ in SERIES:
        if not data[column].between(0, 100).all():
            raise ValueError(f"{column} contains values outside 0-100 percent.")
    return data


def build() -> None:
    data = load_data()
    plt.rcParams.update({
        "font.family": "DejaVu Serif", "font.size": 8.4, "axes.labelcolor": INK, "text.color": INK,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })
    fig, ax = plt.subplots(figsize=(5.6, 3.0), dpi=200)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK)
    ax.spines["bottom"].set_linewidth(0.7)
    ax.tick_params(colors=INK, labelsize=8.2, length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)

    years = data["fiscal_year"]
    for column, label, color, style, marker in SERIES:
        values = data[column]
        ax.plot(years, values, color=color, linestyle=style, linewidth=1.5, zorder=3)
        ends = data[years.isin([2005, 2024])]
        ax.plot(ends["fiscal_year"], ends[column], linestyle="none", marker=marker, markersize=5,
                markerfacecolor="white", markeredgecolor=color, markeredgewidth=1.2, zorder=4)
        first, last = float(values.iloc[0]), float(values.iloc[-1])
        ax.annotate(f"{first:.1f}%", (2005, first), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8.4)
        ax.annotate(f"{last:.1f}%", (2024, last), xytext=(0, 7), textcoords="offset points", ha="right", fontsize=8.4)
        ax.annotate(label, (2024, last), xytext=(12, -4), textcoords="offset points", ha="left", va="center", fontsize=8.4)

    ax.set_xlabel("Fiscal year", fontsize=8.4)
    ax.set_xlim(2004.2, 2024.6)
    ax.set_ylim(0, 100)
    ax.set_xticks([2005, 2010, 2015, 2020, 2024])
    ax.set_yticks([0, 20, 40, 60, 80, 100], ["0%", "20%", "40%", "60%", "80%", "100%"])
    fig.subplots_adjust(left=0.085, right=0.67, top=0.97, bottom=0.16)
    fig.savefig(PNG_OUT, dpi=300, facecolor="white")
    fig.savefig(PDF_OUT, facecolor="white", bbox_inches=None)
    plt.close(fig)


if __name__ == "__main__":
    build()
