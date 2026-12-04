"""
Shared Visualization Style Module — World Bank DECDG Publication Standards
Script: 05_Scripts/wb_style_viz.py
Author: Marco Crapanzano
Purpose: Enforce deterministic typography from `assets/fonts/`, locked World Bank
         colorblind-safe palettes, strict non-overlapping vertical layout zones
         (Title -> Subtitle -> Legend -> Axes -> X-Label -> Source), and
         450-DPI PNG-only exports.
"""

from pathlib import Path
from typing import Dict, List, Optional, Tuple
import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
FONTS_DIR = BASE_DIR / "assets" / "fonts"

# -------------------------------------------------------------------------
# 1. WORLD BANK DECDG COLORBLIND-SAFE PALETTE (LOCKED ACROSS ALL FIGURES)
# -------------------------------------------------------------------------
WB_PALETTE: Dict[str, str] = {
    "EU & OECD": "#002244",          # World Bank Deep Navy
    "OECD Only (Non-EU)": "#0071BC", # World Bank Cerulean Blue
    "EU Only (Non-OECD)": "#009CA6", # World Bank Teal
    "Italy Benchmark": "#C8102E",    # High-Contrast Crimson Highlight

    "ITA": "#C8102E",                # Italy: Crimson
    "JPN": "#0071BC",                # Japan: World Bank Blue
    "DEU": "#009CA6",                # Germany: Teal
    "FRA": "#6A3D9A",                # France: Deep Violet
    "USA": "#D97706",                # United States: Warm Amber
    "EU27": "#1F2937",               # EU-27 Average: Charcoal Slate

    "Reference Line": "#94A3B8",
    "Grid Gray": "#E2E8F0",
    "Axis Gray": "#64748B",
    "Text Dark": "#0F172A",
    "Text Muted": "#475569",
    "Callout Fill": "#F8FAFC"
}

MAJOR_NATIONS = {
    "ITA", "JPN", "DEU", "FRA", "GBR", "USA", "CAN",
    "ESP", "GRC", "PRT", "NLD", "BEL", "POL", "SWE",
    "FIN", "DNK", "KOR", "AUS", "CHE", "ISR"
}


# -------------------------------------------------------------------------
# 2. DETERMINISTIC PROJECT-BUNDLED FONT REGISTRATION
# -------------------------------------------------------------------------
def register_project_fonts() -> Tuple[str, str]:
    """Register static .ttf fonts from `assets/fonts/` into Matplotlib's FontManager."""
    registered_names: List[str] = []

    if FONTS_DIR.exists():
        for ttf_path in sorted(FONTS_DIR.glob("*.ttf")):
            if "Variable" in ttf_path.name:
                continue
            try:
                fm.fontManager.addfont(str(ttf_path))
                prop = fm.FontProperties(fname=str(ttf_path))
                registered_names.append(prop.get_name())
            except Exception as exc:
                print(f"Warning: Could not register font {ttf_path.name}: {exc}")

    sans_font = "Inter" if "Inter" in registered_names else "DejaVu Sans"
    mono_font = "JetBrains Mono" if "JetBrains Mono" in registered_names else "DejaVu Sans Mono"
    return sans_font, mono_font


def apply_wb_theme(dpi: int = 450) -> None:
    """Configure Matplotlib rcParams to World Bank DECDG publication standards."""
    sans_font, mono_font = register_project_fonts()

    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": [sans_font, "DejaVu Sans"],
        "font.monospace": [mono_font, "DejaVu Sans Mono"],
        "font.size": 10.0,
        "text.antialiased": True,
        "text.hinting": "force_autohint",

        "axes.titlesize": 13.5,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 10.5,
        "axes.labelweight": "bold",
        "axes.labelcolor": WB_PALETTE["Text Dark"],
        "axes.labelpad": 8.0,
        "axes.edgecolor": WB_PALETTE["Axis Gray"],
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,

        "xtick.color": WB_PALETTE["Text Muted"],
        "ytick.color": WB_PALETTE["Text Muted"],
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "xtick.major.size": 4.0,
        "ytick.major.size": 4.0,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "grid.color": WB_PALETTE["Grid Gray"],
        "grid.linestyle": "-",
        "grid.linewidth": 0.7,

        "legend.frameon": False,
        "legend.fontsize": 9.5,
        "legend.handletextpad": 0.5,
        "legend.columnspacing": 1.4,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": dpi,
        "savefig.format": "png",
        "lines.antialiased": True,
        "patch.antialiased": True
    })


# -------------------------------------------------------------------------
# 3. STRICT NON-OVERLAPPING CANVAS & HEADER/FOOTER ENGINE
# -------------------------------------------------------------------------
def create_wb_canvas(
    figsize: Tuple[float, float] = (11.5, 7.6),
    left: float = 0.075,
    right: float = 0.965,
    top: float = 0.79,
    bottom: float = 0.135
) -> Tuple[mpl.figure.Figure, mpl.axes.Axes]:
    """
    Create a figure + axes with guaranteed non-overlapping vertical bands:
      - y = 0.960 .. 0.885 : Title + Subtitle
      - y = 0.865 .. 0.805 : Top-aligned horizontal legend
      - y = bottom .. top  : Data plot area
      - y = 0.055 .. bottom: X-axis ticks + bold X-axis title
      - y = 0.015 .. 0.035 : Bottom institutional source line
    """
    apply_wb_theme(dpi=450)
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=left, right=right, top=top, bottom=bottom)
    return fig, ax


def add_wb_header_and_footer(
    fig: mpl.figure.Figure,
    ax: mpl.axes.Axes,
    title: str,
    subtitle: str,
    source_text: str,
    left_margin: Optional[float] = None
) -> None:
    """Render World Bank title/subtitle and footer strictly outside the axes box."""
    ax.set_title("")
    x0 = left_margin if left_margin is not None else ax.get_position().x0
    fig.text(
        x0, 0.962, title,
        fontsize=13.5, fontweight="bold", color=WB_PALETTE["Text Dark"], ha="left", va="top"
    )
    fig.text(
        x0, 0.924, subtitle,
        fontsize=10.0, fontweight="normal", color=WB_PALETTE["Text Muted"], ha="left", va="top"
    )
    fig.text(
        x0, 0.016, f"Source: Marco Crapanzano's elaboration on {source_text}",
        fontsize=8.2, fontweight="normal", color=WB_PALETTE["Text Muted"], ha="left", va="bottom"
    )


def place_wb_top_legend(
    fig: mpl.figure.Figure,
    ax: mpl.axes.Axes,
    handles: Optional[List[mpl.artist.Artist]] = None,
    labels: Optional[List[str]] = None,
    ncol: int = 3
) -> None:
    """Place a single-row or multi-column legend cleanly in the dedicated band above axes."""
    if handles is None or labels is None:
        handles, labels = ax.get_legend_handles_labels()
    pos = ax.get_position()
    fig.legend(
        handles=handles,
        labels=labels,
        loc="lower left",
        bbox_to_anchor=(pos.x0 - 0.008, pos.y1 + 0.018),
        ncol=ncol,
        frameon=False
    )


def place_non_overlapping_labels(
    ax: mpl.axes.Axes,
    points: List[Tuple[float, float, str, bool]],
    custom_offsets: Optional[Dict[str, Tuple[float, float]]] = None
) -> None:
    """Place scatter point labels deterministically with leader lines for displaced labels."""
    custom_offsets = custom_offsets or {}
    for x, y, label, is_highlight in points:
        dx, dy = custom_offsets.get(label, (7.5, 4.5))
        needs_leader = (abs(dx) > 11.5) or (abs(dy) > 10.5)
        ax.annotate(
            label,
            xy=(x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=9.5 if is_highlight else 8.6,
            fontweight="bold",
            color=WB_PALETTE["Italy Benchmark"] if is_highlight else WB_PALETTE["Text Dark"],
            arrowprops=dict(
                arrowstyle="-",
                color=WB_PALETTE["Axis Gray"],
                lw=0.65,
                shrinkA=0,
                shrinkB=3
            ) if needs_leader else None,
            zorder=7 if is_highlight else 6
        )


def save_wb_figure(fig: mpl.figure.Figure, output_png_path: Path, dpi: int = 450) -> None:
    """Save figure strictly as a 450-DPI PNG (never PDF)."""
    out = Path(output_png_path).with_suffix(".png")
    fig.savefig(out, format="png", dpi=dpi)
    plt.close(fig)


if __name__ == "__main__":
    # Standalone visual smoke test to verify Inter typography & layout spacing
    test_out = BASE_DIR / "04_Outputs" / "ch3_eu_oecd" / "_style_smoke_test.png"
    test_out.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = create_wb_canvas(figsize=(10.5, 6.2))
    ax.plot([2000, 2010, 2023], [27.1, 31.4, 38.2], color=WB_PALETTE["ITA"], lw=2.6, label="Italy (Benchmark)")
    ax.plot([2000, 2010, 2023], [21.8, 24.9, 32.1], color=WB_PALETTE["EU27"], lw=2.0, ls=":", label="EU-27 Average")
    ax.set_xlabel("Calendar Observation Year (2000–2023)")
    ax.set_ylabel("Old-Age Dependency Ratio (%)")
    ax.grid(axis="y")
    place_wb_top_legend(fig, ax, ncol=2)
    add_wb_header_and_footer(
        fig, ax,
        title="Style Verification: Inter Typography & Non-Overlapping Layout Bands",
        subtitle="Checking crisp glyph rendering, legend spacing, x-axis clearance, and bottom source note",
        source_text="World Bank World Development Indicators (SP.POP.DPND.OL)."
    )
    save_wb_figure(fig, test_out)
    print(f"Style smoke test saved to: {test_out}")
