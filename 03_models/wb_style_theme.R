# ==============================================================================
# Shared Visualization Style Module — World Bank DECDG & macOS CoreText Standards
# Script: 03_models/wb_style_theme.R
# Author: Marco Crapanzano
# Purpose: Register project-bundled static fonts (`assets/fonts/`), enforce
#          World Bank colorblind-safe palettes, 600-DPI Ultra-HD CoreText
#          rendering via ragg, and standardized institutional source captions
#          with mandatory observation/source year spans.
# ==============================================================================

required_viz_pkgs <- c("ggplot2", "ggrepel", "ragg", "systemfonts", "scales")
missing_viz_pkgs <- required_viz_pkgs[
  !vapply(required_viz_pkgs, requireNamespace, logical(1), quietly = TRUE)
]
if (length(missing_viz_pkgs) > 0) {
  stop(
    "Missing required visualization packages: ",
    paste(missing_viz_pkgs, collapse = ", "),
    ". Please install them before running visualization scripts.",
    call. = FALSE
  )
}

library(ggplot2)
library(ggrepel)
library(ragg)
library(systemfonts)
library(scales)

# ------------------------------------------------------------------------------
# 1. REGISTER PROJECT-BUNDLED STATIC FONTS (`assets/fonts/`)
# ------------------------------------------------------------------------------
register_project_fonts_r <- function(base_dir = getwd()) {
  fonts_dir  <- file.path(base_dir, "assets", "fonts")
  inter_reg  <- file.path(fonts_dir, "Inter-Regular.ttf")
  inter_semi <- file.path(fonts_dir, "Inter-SemiBold.ttf")
  inter_bold <- file.path(fonts_dir, "Inter-Bold.ttf")
  jb_bold    <- file.path(fonts_dir, "JetBrainsMono-Bold.ttf")

  if (file.exists(inter_reg) && file.exists(inter_bold)) {
    systemfonts::register_font(
      name = "ThesisInter",
      plain = inter_reg,
      bold = inter_bold,
      italic = inter_reg,
      bolditalic = inter_bold
    )
    if (file.exists(inter_semi)) {
      systemfonts::register_font(
        name = "ThesisInterSemi",
        plain = inter_semi,
        bold = inter_bold
      )
    }
    if (file.exists(jb_bold)) {
      systemfonts::register_font(
        name = "ThesisMono",
        plain = jb_bold,
        bold = jb_bold
      )
    }
    return("ThesisInter")
  }
  return("Helvetica")
}

# ------------------------------------------------------------------------------
# 2. LOCKED WORLD BANK DECDG COLORBLIND-SAFE PALETTE
# ------------------------------------------------------------------------------
WB_COLORS <- list(
  eu_oecd    = "#002244", # World Bank Deep Navy
  oecd_only  = "#0071BC", # World Bank Cerulean Blue
  eu_only    = "#009CA6", # World Bank Teal
  italy      = "#C8102E", # High-Contrast Crimson Highlight

  ITA        = "#C8102E",
  JPN        = "#0071BC",
  DEU        = "#009CA6",
  FRA        = "#6A3D9A",
  USA        = "#D97706",
  EU27       = "#1F2937",

  ref_line   = "#94A3B8",
  grid_gray  = "#E2E8F0",
  axis_gray  = "#64748B",
  text_dark  = "#0F172A",
  text_muted = "#475569"
)

MAJOR_NATIONS <- c(
  "ITA", "JPN", "DEU", "FRA", "GBR", "USA", "CAN",
  "ESP", "GRC", "PRT", "NLD", "BEL", "POL", "SWE",
  "FIN", "DNK", "KOR", "AUS", "CHE", "ISR"
)

# ------------------------------------------------------------------------------
# 3. WORLD BANK GGPLOT2 THEME (CORE-TEXT SUBPIXEL SHAPING, TOP LEGEND)
# ------------------------------------------------------------------------------
theme_wb <- function(base_family = "ThesisInter", base_size = 10.5, grid_axis = "y") {
  theme_minimal(base_family = base_family, base_size = base_size) +
    theme(
      plot.background   = element_rect(fill = "white", color = NA),
      panel.background  = element_rect(fill = "white", color = NA),
      panel.border      = element_blank(),

      plot.title.position   = "plot",
      plot.caption.position = "plot",
      plot.title = element_text(
        size = 14, face = "bold", color = WB_COLORS$text_dark,
        hjust = 0, margin = margin(b = 4)
      ),
      plot.subtitle = element_text(
        size = 10.2, face = "plain", color = WB_COLORS$text_muted,
        hjust = 0, margin = margin(b = 12)
      ),
      plot.caption = element_text(
        size = 8.3, face = "plain", color = WB_COLORS$text_muted,
        hjust = 0, margin = margin(t = 12)
      ),

      axis.line.x       = element_line(color = WB_COLORS$axis_gray, linewidth = 0.45),
      axis.line.y       = element_line(color = WB_COLORS$axis_gray, linewidth = 0.45),
      axis.ticks        = element_line(color = WB_COLORS$axis_gray, linewidth = 0.45),
      axis.ticks.length = unit(3.5, "pt"),
      axis.title.x      = element_text(size = 10.5, face = "bold", color = WB_COLORS$text_dark, margin = margin(t = 9)),
      axis.title.y      = element_text(size = 10.5, face = "bold", color = WB_COLORS$text_dark, margin = margin(r = 9)),
      axis.text         = element_text(size = 9.5, color = WB_COLORS$text_muted),

      panel.grid.minor   = element_blank(),
      panel.grid.major.y = if (grepl("y", grid_axis)) element_line(color = WB_COLORS$grid_gray, linewidth = 0.45) else element_blank(),
      panel.grid.major.x = if (grepl("x", grid_axis)) element_line(color = WB_COLORS$grid_gray, linewidth = 0.45) else element_blank(),

      legend.position      = "top",
      legend.justification = "left",
      legend.direction     = "horizontal",
      legend.box           = "horizontal",
      legend.title         = element_blank(),
      legend.text          = element_text(size = 9.5, color = WB_COLORS$text_dark),
      legend.key           = element_blank(),
      legend.margin        = margin(t = 0, r = 0, b = 8, l = -4),
      legend.spacing.x     = unit(10, "pt"),

      plot.margin = margin(t = 16, r = 20, b = 14, l = 16)
    )
}

# ------------------------------------------------------------------------------
# 4. STANDARDIZED SOURCE PROVENANCE & YEAR-SPAN HELPERS
# ------------------------------------------------------------------------------
wb_year_span <- function(df, col_name, yr_min = NULL, yr_max = NULL, time_col = "year") {
  sub_df <- df
  if (!is.null(yr_min)) sub_df <- sub_df[sub_df[[time_col]] >= yr_min, , drop = FALSE]
  if (!is.null(yr_max)) sub_df <- sub_df[sub_df[[time_col]] <= yr_max, , drop = FALSE]

  yrs <- sub_df[[time_col]][!is.na(sub_df[[col_name]])]
  if (length(yrs) == 0) {
    if (!is.null(yr_min) && !is.null(yr_max)) return(sprintf("%d–%d", yr_min, yr_max))
    return("N/A")
  }
  if (min(yrs) == max(yrs)) return(as.character(min(yrs)))
  sprintf("%d–%d", min(yrs), max(yrs))
}

wb_source_caption <- function(source_detail, year_span = NULL) {
  clean_detail <- sub("\\.$", "", trimws(source_detail))
  if (!is.null(year_span) && nzchar(trimws(year_span))) {
    return(sprintf("Source: Marco Crapanzano's elaboration on %s (%s).", clean_detail, trimws(year_span)))
  }
  sprintf("Source: Marco Crapanzano's elaboration on %s.", clean_detail)
}

# ------------------------------------------------------------------------------
# 5. ULTRA-HD 600-DPI RAGG / CORETEXT PNG-ONLY EXPORT HELPER
# ------------------------------------------------------------------------------
save_wb_plot <- function(plot_obj, output_png_path, width = 11.2, height = 7.2, dpi = 600) {
  dir.create(dirname(output_png_path), recursive = TRUE, showWarnings = FALSE)
  ragg::agg_png(
    filename   = output_png_path,
    width      = width,
    height     = height,
    units      = "in",
    res        = dpi,
    scaling    = 1.0,
    background = "white"
  )
  tryCatch(
    print(plot_obj),
    finally = {
      if (grDevices::dev.cur() > 1) grDevices::dev.off()
    }
  )
}