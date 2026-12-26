#!/usr/bin/env python3
"""Thesis Figure 2: generator size and generator use by start period, newest facilities = 100."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
FIGURE_DIR = Path(__file__).resolve().parent
CONTRAST_PATH = ROOT / "output" / "figure3_adjusted_components.csv"
DECOMPOSITION_PATH = ROOT / "output" / "common_control_component_decomposition.csv"
INTERVALS_PATH = ROOT / "output" / "component_intervals.csv"
FACTOR_PATH = ROOT / "output" / "review_capacity_factor_comparison.csv"
PNG_OUT = FIGURE_DIR / "thesis_cohort_components.png"
PDF_OUT = FIGURE_DIR / "thesis_cohort_components.pdf"

INK = "#1a1a1a"
MID = "#8a8a8a"
LIGHT = "#d9d9d9"
GRID = "#dcdcdc"

COHORT_ORDER = ("Before 1990", "1990-1999", "2000-2009", "2010 or later")
COHORT_LABELS = ("Before 1990", "1990-1999", "2000-2009", "2010 or later")
DECOMPOSITION_ORDER = ("Before 1990", "1990-1999", "2000-2009")


def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if not all(path.exists() for path in (CONTRAST_PATH, DECOMPOSITION_PATH, INTERVALS_PATH, FACTOR_PATH)):
        raise SystemExit("Run the component and examiner analyses before the thesis cohort figure.")
    contrasts = pd.read_csv(CONTRAST_PATH)
    decomposition = pd.read_csv(DECOMPOSITION_PATH)
    contrast_cols = {
        "component", "cohort", "percent_difference", "ci_low_percent",
        "ci_high_percent",
    }
    decomposition_cols = {
        "sample", "cohort", "log_design_component",
        "log_capacity_factor_component", "negative_log_utilization_component",
        "direct_log_gross_intensity_difference", "identity_error",
    }
    if contrast_cols.difference(contrasts.columns):
        raise ValueError("Cohort-contrast input is incomplete.")
    if decomposition_cols.difference(decomposition.columns):
        raise ValueError("Common-control decomposition input is incomplete.")
    decomposition = decomposition[decomposition["sample"].eq("Primary engineering frame")]
    if len(decomposition) != 3:
        raise ValueError("Expected three primary common-control cohort rows.")
    if decomposition["identity_error"].abs().max() > 1e-10:
        raise ValueError("Component identity does not reconcile within tolerance.")
    intervals = pd.read_csv(INTERVALS_PATH)
    merged = intervals.merge(
        decomposition.melt(
            id_vars="cohort",
            value_vars=sorted(set(intervals["component"])),
            var_name="component",
            value_name="reported",
        ),
        on=["cohort", "component"],
    )
    if len(merged) != 12 or (merged["estimate"] - merged["reported"]).abs().max() > 1e-5:
        raise ValueError("Component intervals do not match the common-control decomposition.")
    factor = pd.read_csv(FACTOR_PATH)
    factor = factor[factor["sample"].isin(["All records", "Without start-year records"])]
    if sorted(factor.groupby("sample").size()) != [3, 3]:
        raise ValueError("Expected three cohort rows for each capacity-factor sample.")
    # The all-records rows must be the capacity-factor part of the decomposition.
    same = factor[factor["sample"].eq("All records")].set_index("cohort")["estimate"]
    part = decomposition.set_index("cohort")["log_capacity_factor_component"]
    if (same - part).abs().max() > 1e-5:
        raise ValueError("Capacity-factor comparison does not match the decomposition.")
    return contrasts, decomposition, intervals, factor


def style_axis(ax: plt.Axes, title: str) -> None:
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(INK)
    ax.spines["left"].set_linewidth(0.8)
    ax.tick_params(axis="x", colors=INK, labelsize=8.2, length=0)
    ax.tick_params(axis="y", colors=INK, labelsize=8.4, length=0, pad=5)
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.axvline(100, color=INK, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    ax.set_axisbelow(True)
    # One scale for both panels, starting at zero, so the bars can be compared by eye.
    ax.set_xlim(0, 126)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_yticks(np.arange(len(COHORT_ORDER) - 1, -1, -1, dtype=float), COHORT_LABELS)
    ax.set_ylim(-0.55, len(COHORT_ORDER) - 0.45)
    ax.set_title(title, loc="left", fontsize=9.0, fontweight="bold", pad=6)


def bars(ax: plt.Axes, y: np.ndarray, level: np.ndarray, low: np.ndarray, high: np.ndarray, color: str, height: float, label: str | None = None) -> None:
    ax.barh(y, level, height=height, color=color, edgecolor=INK, linewidth=0.5, label=label, zorder=2)
    ax.errorbar(level, y, xerr=np.vstack([level - low, high - level]), fmt="none", ecolor=INK, elinewidth=0.9, capsize=2.0, zorder=3)
    for position, value, end in zip(y, level, high):
        ax.text(end + 1.6, position, f"{value:.0f}", va="center", ha="left", fontsize=8.4, zorder=4,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6})


def size_panel(ax: plt.Axes, data: pd.DataFrame) -> None:
    rows = data[data["component"].eq("Installed electrical capacity")].set_index("cohort").loc[list(COHORT_ORDER)]
    level, low, high = (100 + rows[name].to_numpy(float) for name in ("percent_difference", "ci_low_percent", "ci_high_percent"))
    style_axis(ax, "A. Generator size, for the size of the facility")
    bars(ax, np.arange(len(COHORT_ORDER) - 1, -1, -1, dtype=float), level, low, high, MID, 0.56)


def use_panel(ax: plt.Axes, data: pd.DataFrame) -> None:
    style_axis(ax, "B. Generator use")
    y = np.arange(len(COHORT_ORDER) - 1, 0, -1, dtype=float)
    for sample, label, color, offset in (
        ("All records", "All records", MID, 0.19),
        ("Without start-year records", "Without each facility's first year", LIGHT, -0.19),
    ):
        rows = data[data["sample"].eq(sample)].set_index("cohort").loc[list(DECOMPOSITION_ORDER)]
        level, low, high = (100 * np.exp(rows[name].to_numpy(float)) for name in ("estimate", "ci_low", "ci_high"))
        bars(ax, y + offset, level, low, high, color, 0.34, label)
    ax.barh([0], [100], height=0.56, color=MID, edgecolor=INK, linewidth=0.5, zorder=2)
    ax.text(101.6, 0, "100", va="center", ha="left", fontsize=8.4, zorder=4, bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6})
    ax.set_xlabel("Facilities started in 2010 or later = 100", fontsize=8.4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.42, -0.24), ncol=2, frameon=False, fontsize=8.4, handlelength=1.2, columnspacing=1.6)


def build() -> None:
    contrasts, _, _, factor = load_data()
    plt.rcParams.update({
        "font.family": "DejaVu Serif", "font.size": 8.4, "axes.labelcolor": INK, "text.color": INK,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })
    fig, axes = plt.subplots(2, 1, figsize=(5.4, 4.9), dpi=200)
    size_panel(axes[0], contrasts)
    use_panel(axes[1], factor)
    fig.subplots_adjust(left=0.195, right=0.985, top=0.945, bottom=0.15, hspace=0.36)
    fig.savefig(PNG_OUT, dpi=300, facecolor="white")
    fig.savefig(PDF_OUT, facecolor="white", bbox_inches=None)
    plt.close(fig)


if __name__ == "__main__":
    build()
