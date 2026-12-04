"""
Shared Visualization Style Module (World Bank Data Visualization Standards)
Script: 05_Scripts/wb_style_viz.py
Purpose: Enshrine colorblind-safe World Bank palettes, typography, spine rules,
         top-aligned human-readable legends, and standardized Marco Crapanzano
         source attribution across all thesis figures.
"""

import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns

# World Bank Official & Colorblind-Safe Categorical Palette
WB_PALETTE = {
    "EU & OECD": "#002244",          # World Bank Deep Navy
    "OECD Only (Non-EU)": "#0071BC", # World Bank Cerulean Blue
    "EU Only (Non-OECD)": "#009CA6", # World Bank Teal
    "Italy Benchmark": "#C8102E",    # High-contrast Crimson Highlight
    "Neutral Gray": "#7A869A",
    "Grid Gray": "#E2E8F0",
    "Text Dark": "#1A202C",
    "Text Muted": "#4A5568"
}

# Curated list of major G7, EU-core, and demographic benchmark nations
MAJOR_NATIONS = {
    "ITA", "JPN", "DEU", "FRA", "GBR", "USA", "CAN",
    "ESP", "GRC", "PRT", "NLD", "BEL", "POL", "SWE",
    "FIN", "DNK", "KOR", "AUS", "CHE", "ISR"
}


def apply_wb_theme():
    """Apply World Bank publication typography and clean axis defaults globally."""
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
        "font.size": 10,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 10.5,
        "axes.labelweight": "bold",
        "axes.labelcolor": WB_PALETTE["Text Dark"],
        "axes.edgecolor": "#CBD5E0",
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": WB_PALETTE["Text Muted"],
        "ytick.color": WB_PALETTE["Text Muted"],
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 300
    })


def add_wb_header_and_footer(fig, ax, title: str, subtitle: str, source_text: str):
    """Add left-aligned World Bank title/subtitle above axes and source citation below."""
    ax.set_title("")  # Clear standard centered title
    fig.text(
        0.06, 0.945, title,
        fontsize=13.5, fontweight="bold", color=WB_PALETTE["Text Dark"], ha="left"
    )
    fig.text(
        0.06, 0.912, subtitle,
        fontsize=10, color=WB_PALETTE["Text Muted"], ha="left"
    )
    fig.text(
        0.06, 0.015, f"Source: Marco Crapanzano's elaboration on {source_text}",
        fontsize=8.2, color=WB_PALETTE["Text Muted"], ha="left"
    )