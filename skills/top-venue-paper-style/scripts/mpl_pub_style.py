#!/usr/bin/env python3
"""Publication Matplotlib style presets, semantic palettes, and 1:1 print-scale helpers.

Implements the author's visual standards across:
  - Systems venues (OSDI / SOSP / USENIX ATC / EuroSys): `systems_single`, `systems_double`
  - ML venues (ICLR / NeurIPS / ICML): `iclr`
  - AI 2-column venues (AAAI / ACL / IJCAI): `aaai_single`, `aaai_double`
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np


def _register_optional_arial() -> str:
    """Register local Arial TrueType fonts if available; fall back cleanly to DejaVu Sans."""
    search_roots = [
        Path.home() / ".local/share/fonts",
        Path("/usr/share/fonts"),
        Path("/usr/local/share/fonts"),
    ]
    found = False
    for root in search_roots:
        if not root.is_dir():
            continue
        for ttf in sorted(root.rglob("arial*.ttf")) + sorted(root.rglob("Arial*.ttf")):
            try:
                fm.fontManager.addfont(str(ttf))
                found = True
            except Exception:
                continue
    if found or any("arial" in f.name.lower() for f in fm.fontManager.ttflist):
        return "Arial"
    return "DejaVu Sans"


# ---------------------------------------------------------------------------
# Semantic Color Palettes
# ---------------------------------------------------------------------------

SYSTEMS_PALETTE = {
    "ours": "#0F766E",        # Bold Emerald-Teal (hero solid curve)
    "ours_alt": "#136F63",    # Deep Emerald-Teal (CDF variant)
    "native": "#64748B",      # Cool Slate Gray-Blue (system baseline, e.g., vLLM)
    "comp1": "#C85A17",       # Burnt Terracotta (strongest prior system)
    "comp2": "#7E57C2",       # Muted Amethyst Purple (secondary competitor)
    "comp3": "#0072B2",       # Okabe-Ito Blue (ablation variant)
    "accent_navy": "#23486E", # Right-axis metric accent
    "latency_red": "#CC3311", # Right-axis tail-latency reduction accent
    "ink": "#0F172A",
    "spine": "#475569",
    "tick": "#334155",
    "grid": "#E2E8F0",
    "rule": "#CBD5E1",
    "legend_edge": "#C0C8D2",
}

# (Fill, Edge, Text) triplets for Systems grouped bar charts
SYSTEMS_BAR_TRIPLETS = {
    "native": ("#D5DDE7", "#7A8EA6", "#33475B"),
    "comp1": ("#DEB08E", "#9E6035", "#6B3B19"),
    "ours": ("#73B2AA", "#276660", "#134741"),
    "bad_cell": ("#FAF0EF", "none", "#96322B"),
    "good_cell": ("#EEF7F5", "none", "#1B534D"),
}

ICLR_EDITORIAL_PALETTE = {
    "ours": "#AE526F",        # Rose-Burgundy hero
    "ours_grid": "#D55E00",   # High-contrast Okabe-Ito Vermilion for dense 3x3 grids
    "full_ref": "#30383F",    # Charcoal Full-KV ceiling
    "base_gray": "#8B9298",   # Eviction baseline (e.g., CUR)
    "base_blue": "#477DB3",   # Merging competitor (e.g., AsymKV)
    "base_teal": "#329386",   # Merging competitor (e.g., D2O)
    "base_ochre": "#CB9534",  # Merging competitor (e.g., CaM)
    "stage_passive_1": "#DDE3E8",
    "stage_passive_2": "#BAC3CD",
}

AAAI_TABLEAU_PALETTE = {
    "ours": "#D64F4A",        # Coral Red hero
    "ours_text": "#B13A36",
    "comp_a": "#4C78A8",      # Steel Blue (+Component 1)
    "comp_b": "#72A24D",      # Sage Green (+Component 2 / Easy stratum)
    "oracle_gold": "#E0A526", # Ochre Gold (Medium stratum / Oracle ceiling)
    "hard_red": "#C0392B",    # Brick Red (Hard stratum / Mismatch)
    "baseline": "#8E8E8E",    # Neutral Gray baseline bar
    "cost_slate": "#46577A",  # Dashed verification cost curve
    "zebra": "#F6F6F6",       # Alternating category band
}

# Recommended 1:1 physical canvas dimensions (width, height) in inches
CANVAS_SIZES = {
    "systems_single": (3.35, 2.25),
    "systems_double": (7.00, 3.85),
    "iclr_full": (5.50, 3.20),
    "iclr_3x3": (5.50, 5.10),
    "aaai_single": (3.45, 2.15),
    "aaai_double": (7.05, 2.35),
}


def apply_pub_style(preset: str = "systems_single", prefer_arial: bool = True) -> dict:
    """Apply 1:1 print-scale Matplotlib rcParams with Type 42 vector font embedding."""
    font_family = _register_optional_arial() if prefer_arial else "DejaVu Sans"

    base = {
        "font.family": font_family,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "figure.dpi": 300,
    }

    presets = {
        "systems_single": {
            "font.size": 7.0,
            "axes.titlesize": 7.4,
            "axes.titleweight": "bold",
            "axes.labelsize": 6.9,
            "xtick.labelsize": 6.3,
            "ytick.labelsize": 6.3,
            "legend.fontsize": 6.4,
            "axes.edgecolor": SYSTEMS_PALETTE["spine"],
            "axes.linewidth": 0.65,
            "xtick.major.width": 0.55,
            "ytick.major.width": 0.55,
            "xtick.major.size": 2.2,
            "ytick.major.size": 2.2,
            "xtick.color": SYSTEMS_PALETTE["tick"],
            "ytick.color": SYSTEMS_PALETTE["tick"],
        },
        "systems_double": {
            "font.size": 7.2,
            "axes.titlesize": 8.0,
            "axes.titleweight": "bold",
            "axes.labelsize": 7.2,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.4,
            "legend.fontsize": 7.0,
            "axes.edgecolor": SYSTEMS_PALETTE["spine"],
            "axes.linewidth": 0.65,
            "xtick.major.width": 0.55,
            "ytick.major.width": 0.55,
            "xtick.major.size": 2.2,
            "ytick.major.size": 2.2,
            "xtick.color": SYSTEMS_PALETTE["tick"],
            "ytick.color": SYSTEMS_PALETTE["tick"],
        },
        "iclr": {
            "font.family": "DejaVu Sans",
            "font.size": 8.5,
            "axes.titlesize": 9.5,
            "axes.labelsize": 9.0,
            "xtick.labelsize": 8.0,
            "ytick.labelsize": 8.0,
            "legend.fontsize": 8.0,
            "axes.edgecolor": "#91979C",
            "axes.linewidth": 0.65,
            "xtick.color": "#454B50",
            "ytick.color": "#454B50",
            "text.color": "#252A2E",
            "axes.labelcolor": "#252A2E",
        },
        "aaai_single": {
            "font.family": "DejaVu Sans",
            "font.size": 7.0,
            "axes.titlesize": 7.8,
            "axes.labelsize": 7.6,
            "xtick.labelsize": 7.0,
            "ytick.labelsize": 6.8,
            "legend.fontsize": 6.8,
            "axes.linewidth": 0.85,
        },
        "aaai_double": {
            "font.family": "DejaVu Sans",
            "font.size": 7.4,
            "axes.titlesize": 8.2,
            "axes.labelsize": 7.8,
            "xtick.labelsize": 7.0,
            "ytick.labelsize": 7.0,
            "legend.fontsize": 7.0,
            "axes.linewidth": 0.85,
        },
    }
    if preset not in presets:
        raise ValueError(f"Unknown preset {preset!r}. Choose from {sorted(presets)}")

    cfg = {**base, **presets[preset]}
    plt.rcParams.update(cfg)
    return cfg


def ours_line_kwargs(color: str = SYSTEMS_PALETTE["ours"], marker: str = "D") -> dict:
    """Return high-hierarchy line kwargs for the proposed system/method."""
    return dict(
        color=color,
        marker=marker,
        markersize=4.2,
        linewidth=2.0,
        linestyle="-",
        markerfacecolor=color,
        markeredgecolor="white",
        markeredgewidth=0.65,
        alpha=1.0,
        zorder=7,
        clip_on=False,
    )


def baseline_line_kwargs(
    color: str,
    marker: str = "o",
    linestyle: str = "--",
    zorder: int = 3,
) -> dict:
    """Return hollow-marker, softer-stroke kwargs for baseline curves."""
    return dict(
        color=color,
        marker=marker,
        markersize=3.5,
        linewidth=1.18,
        linestyle=linestyle,
        markerfacecolor="white",
        markeredgecolor=color,
        markeredgewidth=0.92,
        alpha=0.88,
        zorder=zorder,
        clip_on=False,
    )


def style_axes(ax: plt.Axes, mode: str = "despine", grid_axis: str = "y") -> None:
    """Configure spines and background gridlines according to paper standards."""
    if mode == "despine":
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    elif mode == "box":
        for side in ("top", "right", "bottom", "left"):
            ax.spines[side].set_visible(True)
    ax.set_axisbelow(True)
    if grid_axis in ("y", "x", "both"):
        ax.grid(True, axis=grid_axis, color="#E2E8F0", linewidth=0.5, linestyle="--", zorder=0)
        if grid_axis == "y":
            ax.grid(False, axis="x")
    else:
        ax.grid(False)


def fill_advantage_ribbon(
    ax: plt.Axes,
    xs: Sequence[float],
    ours_ys: Sequence[float],
    baseline_series: Sequence[Sequence[float]],
    *,
    higher_is_better: bool = True,
    color: str = SYSTEMS_PALETTE["ours"],
    alpha: float = 0.11,
) -> None:
    """Shade the winning margin between `ours_ys` and the strongest baseline at each x."""
    xs_arr = np.asarray(xs, dtype=float)
    ours_arr = np.asarray(ours_ys, dtype=float)
    base_mat = np.vstack([np.asarray(b, dtype=float) for b in baseline_series])
    best_base = np.max(base_mat, axis=0) if higher_is_better else np.min(base_mat, axis=0)
    cond = (ours_arr >= best_base) if higher_is_better else (ours_arr <= best_base)
    ax.fill_between(
        xs_arr,
        best_base,
        ours_arr,
        where=cond,
        interpolate=True,
        color=color,
        alpha=alpha,
        linewidth=0,
        zorder=2,
    )


def plot_empirical_cdf(
    ax: plt.Axes,
    values: Sequence[float],
    *,
    add_percentile_guides: bool = True,
    **plot_kwargs,
) -> None:
    """Plot a crisp empirical step CDF starting from (min_val, 0.0)."""
    sorted_vals = np.sort(np.asarray(values, dtype=float))
    if sorted_vals.size == 0:
        return
    ys = np.arange(1, sorted_vals.size + 1, dtype=float) / sorted_vals.size
    x_step = np.concatenate(([sorted_vals[0]], sorted_vals))
    y_step = np.concatenate(([0.0], ys))
    if add_percentile_guides:
        for q in (0.5, 0.9):
            ax.axhline(q, color="#CBD5E1", lw=0.55, ls="--", zorder=1)
    ax.plot(x_step, y_step, **plot_kwargs)


def save_pub_figure(
    fig: plt.Figure,
    out_stem: Path | str,
    *,
    rows: Iterable[Mapping[str, object]] | None = None,
    dpi: int = 300,
    pad_inches: float = 0.02,
    tight: bool = True,
) -> tuple[Path, Path]:
    """Export the reproducible publication triad: vector `.pdf`, raster `.png`, and optional `.csv`."""
    stem = Path(out_stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    pdf_path = stem.with_suffix(".pdf")
    png_path = stem.with_suffix(".png")
    bbox = "tight" if tight else None
    fig.savefig(pdf_path, dpi=dpi, bbox_inches=bbox, pad_inches=pad_inches)
    fig.savefig(png_path, dpi=dpi, bbox_inches=bbox, pad_inches=pad_inches)

    if rows is not None:
        row_list = list(rows)
        if row_list:
            csv_path = stem.with_suffix(".csv")
            fieldnames = list(row_list[0].keys())
            with csv_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(row_list)
    plt.close(fig)
    return pdf_path, png_path
