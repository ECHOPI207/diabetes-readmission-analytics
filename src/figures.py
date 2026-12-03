"""Matplotlib figures with one consistent, restrained style."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.calibration import calibration_curve  # noqa: E402
from sklearn.metrics import precision_recall_curve, roc_curve  # noqa: E402

from config import (COLOR_GRID, COLOR_MUTED, COLOR_PRIMARY, COLOR_SECONDARY,  # noqa: E402
                    COLOR_TEXT, FIGURES_DIR)

MODEL_COLORS = {"Logistic regression": COLOR_PRIMARY, "Gradient boosting": COLOR_SECONDARY}
SOURCE_NOTE = "Source: UCI Diabetes 130-US Hospitals 1999–2008 (CC BY 4.0). Educational analysis — not for clinical use."
DPI = 150
CALIBRATION_BINS = 10


def _style(ax: plt.Axes, title: str, xlabel: str, ylabel: str) -> None:
    ax.set_title(title, loc="left", fontsize=11, color=COLOR_TEXT, fontweight="bold")
    ax.set_xlabel(xlabel, color=COLOR_MUTED)
    ax.set_ylabel(ylabel, color=COLOR_MUTED)
    ax.tick_params(colors=COLOR_MUTED)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(COLOR_GRID)
    ax.grid(axis="y", color=COLOR_GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _save(fig: plt.Figure, name: str) -> None:
    fig.text(0.01, 0.01, SOURCE_NOTE, fontsize=7, color=COLOR_MUTED)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES_DIR / name, dpi=DPI)
    plt.close(fig)


def rate_bar(rates: pd.DataFrame, overall_pct: float, title: str, xlabel: str, name: str) -> None:
    """Readmission rate per level with 95% CI whiskers and an overall reference line."""
    fig, ax = plt.subplots(figsize=(7, 4))
    x = np.arange(len(rates))
    err = [rates["rate_pct"] - rates["ci_low_pct"], rates["ci_high_pct"] - rates["rate_pct"]]
    ax.bar(x, rates["rate_pct"], width=0.6, color=COLOR_PRIMARY)
    ax.errorbar(x, rates["rate_pct"], yerr=err, fmt="none", ecolor=COLOR_TEXT,
                elinewidth=1, capsize=3)
    ax.axhline(overall_pct, color=COLOR_MUTED, linestyle="--", linewidth=1)
    ax.text(-0.45, overall_pct, f"all patients {overall_pct:.1f}%", va="bottom",
            ha="left", fontsize=8, color=COLOR_MUTED)
    labels = [f"{lvl}\nn={n:,}" for lvl, n in zip(rates["level"], rates["encounters"])]
    ax.set_xticks(x, labels, fontsize=8)
    _style(ax, title, xlabel, "30-day readmission rate (%)")
    _save(fig, name)


