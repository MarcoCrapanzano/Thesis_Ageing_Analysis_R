# ==============================================================================
# Chapter 1 (Subchapter 1.1): Italy NUTS-2 Demographic Pyramids (R/ragg 600 DPI)
# Script: 03_models/ch1_demographics/01_ch1_italy_pyramids_viz_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Render all 21 Italian NUTS-2 age-sex pyramids across 4 readable,
#          publication-grade 600-DPI PNG grids ordered by 65+ population share.
# ==============================================================================

required_pkgs <- c("dplyr", "readr", "tidyr", "forcats", "scales", "ggplot2")
missing_pkgs <- required_pkgs[
  !vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)
]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(tidyr)
library(forcats)
library(scales)
library(ggplot2)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch1_demographics"
DIR_OUTPUTS <- "04_outputs/ch1_demographics"
panel_path  <- file.path(DIR_WRANGLE, "ch1_italy_pyramid_panel.csv")
stopifnot("Chapter 1 Italy pyramid panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

# Remove retired non-useful regional pyramid PNGs if present from prior runs
retired_files <- file.path(
  DIR_OUTPUTS,
  c(
    "fig_ch1_italy_all_regions_pyramids.png",
    "fig_ch1_italy_macro_area_pyramids.png",
    "fig_ch1_italy_regional_pyramid_extremes.png",
    "fig_ch1_italy_north_south_pyramid_overlay.png"
  )
)
for (f in retired_files) {
  if (file.exists(f)) unlink(f)
}

AGE_LEVELS_BOTTOM_UP <- c(
  "0–4", "5–9", "10–14", "15–19", "20–24", "25–29",
  "30–34", "35–39", "40–44", "45–49", "50–54", "55–59",
  "60–64", "65–69", "70–74", "75–79", "80–84", "85+"
)

panel <- read_csv(panel_path, show_col_types = FALSE) %>%
  mutate(
    age_label = factor(age_label, levels = AGE_LEVELS_BOTTOM_UP),
    sex_label = factor(sex_label, levels = c("Male", "Female"))
  )

stopifnot("Chapter 1 Italy pyramid panel CSV is empty." = nrow(panel) > 0)
latest_year <- max(panel$year, na.rm = TRUE)

ranked_units <- panel %>%
  dplyr::filter(year == latest_year) %>%
  group_by(nuts2_code, region_name, macro_area) %>%
  summarise(share_65plus_pct = dplyr::first(share_65plus_pct), .groups = "drop") %>%
  drop_na(share_65plus_pct) %>%
  arrange(desc(share_65plus_pct)) %>%
  mutate(
    rank_idx = row_number(),
    facet_title = sprintf("#%d %s (%.1f%% 65+)", rank_idx, region_name, share_65plus_pct)
  )

max_abs_all <- ceiling(
  max(
    abs(
      panel %>%
        dplyr::filter(year == latest_year) %>%
        pull(pyramid_share_pct)
    ),
    na.rm = TRUE
  ) * 2
) / 2
max_abs_all <- max(max_abs_all, 4.5)
x_breaks <- unique(c(
  -rev(seq(2, floor(max_abs_all), by = 2)),
  0,
  seq(2, floor(max_abs_all), by = 2)
))

render_italy_pyramid_slice <- function(
  unit_slice_df,
  out_filename,
  slice_label,
  ncols = 3,
  fig_w = 12.6,
  fig_h = 8.4
) {
  slice_plot_df <- panel %>%
    dplyr::filter(year == latest_year, nuts2_code %in% unit_slice_df$nuts2_code) %>%
    drop_na(age_label, sex_label, pyramid_share_pct) %>%
    left_join(unit_slice_df %>% dplyr::select(nuts2_code, facet_title), by = "nuts2_code") %>%
    mutate(facet_title = factor(facet_title, levels = unit_slice_df$facet_title))

  p <- ggplot(slice_plot_df, aes(x = pyramid_share_pct, y = age_label, fill = sex_label)) +
    geom_col(color = "white", linewidth = 0.22, width = 0.80, alpha = 0.92) +
    geom_vline(xintercept = 0, color = WB_COLORS$text_dark, linewidth = 0.50) +
    facet_wrap(~ facet_title, ncol = ncols) +
    scale_fill_manual(
      values = c(
        "Male"   = WB_COLORS$oecd_only,
        "Female" = WB_COLORS$italy
      )
    ) +
    scale_x_continuous(
      limits = c(-max_abs_all, max_abs_all),
      breaks = x_breaks,
      labels = function(x) sprintf("%.0f%%", abs(x))
    ) +
    labs(
      title    = sprintf("Italian NUTS-2 Demographic Pyramids — %s (%d)", slice_label, latest_year),
      subtitle = "Cohort share of regional population (%); ranked #1 (highest 65+ share) to #21 (lowest 65+ share)",
      x        = "Share of Regional Population (Male Left / Female Right, %)",
      y        = "5-Year Age Cohort",
      caption  = wb_source_caption(
        "Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)",
        as.character(latest_year)
      )
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
    theme(
      strip.text    = element_text(family = FONT_FAMILY, face = "bold", size = 9.8, color = WB_COLORS$text_dark, hjust = 0),
      axis.text.y   = element_text(size = 7.8),
      panel.spacing = unit(0.85, "lines")
    )

  save_wb_plot(
    p,
    file.path(DIR_OUTPUTS, out_filename),
    width = fig_w,
    height = fig_h
  )
}

# Part 1: Ranks 1–6 (3x2)
render_italy_pyramid_slice(
  ranked_units %>% dplyr::filter(rank_idx >= 1, rank_idx <= 6),
  "fig_ch1_italy_pyramids_part1_oldest.png",
  "Part 1 of 4 (Ranks #1–#6 Oldest Regions)",
  ncols = 3, fig_w = 12.6, fig_h = 8.4
)

# Part 2: Ranks 7–12 (3x2)
render_italy_pyramid_slice(
  ranked_units %>% dplyr::filter(rank_idx >= 7, rank_idx <= 12),
  "fig_ch1_italy_pyramids_part2_upper_mid.png",
  "Part 2 of 4 (Ranks #7–#12 Upper-Middle Ageing)",
  ncols = 3, fig_w = 12.6, fig_h = 8.4
)

# Part 3: Ranks 13–17 (3x2)
render_italy_pyramid_slice(
  ranked_units %>% dplyr::filter(rank_idx >= 13, rank_idx <= 17),
  "fig_ch1_italy_pyramids_part3_lower_mid.png",
  "Part 3 of 4 (Ranks #13–#17 Lower-Middle Ageing)",
  ncols = 3, fig_w = 12.6, fig_h = 8.4
)

# Part 4: Ranks 18–21 (2x2)
render_italy_pyramid_slice(
  ranked_units %>% dplyr::filter(rank_idx >= 18, rank_idx <= 21),
  "fig_ch1_italy_pyramids_part4_youngest.png",
  "Part 4 of 4 (Ranks #18–#21 Youngest Age Structure)",
  ncols = 2, fig_w = 11.2, fig_h = 8.2
)

message("SUCCESS: Rendered 4 readable Italian NUTS-2 demographic pyramid figures via R/ragg.")