# ==============================================================================
# Chapter 1 (Subchapter 1.1): Study Nations Demographic Pyramids (R/ragg 600 DPI)
# Script: 03_models/ch1_demographics/02_ch1_nations_pyramids_viz_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Render 600-DPI demographic pyramids for study nations: oldest vs.
#          youngest demographic profiles alongside the 18-nation transition grid.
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
panel_path  <- file.path(DIR_WRANGLE, "ch1_nations_pyramid_panel.csv")
stopifnot("Chapter 1 nations pyramid panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

# Remove retired non-useful national PNGs if present from prior runs
retired_nat_files <- file.path(
  DIR_OUTPUTS,
  c(
    "fig_ch1_nations_key_comparators_pyramids.png",
    "fig_ch1_italy_vs_peers_pyramid_overlay.png"
  )
)
for (f in retired_nat_files) {
  if (file.exists(f)) unlink(f)
}

AGE_LEVELS_BOTTOM_UP <- c(
  "0–4", "5–9", "10–14", "15–19", "20–24", "25–29",
  "30–34", "35–39", "40–44", "45–49", "50–54", "55–59",
  "60–64", "65–69", "70–74", "75–79", "80–84", "85+", "80+"
)

EXTENDED_NATIONS <- c(
  "JPN", "ITA", "PRT", "GRC", "FIN", "DEU",
  "FRA", "ESP", "POL", "SWE", "NLD", "GBR",
  "USA", "CAN", "KOR", "CHN", "BRA", "IND"
)

panel <- read_csv(panel_path, show_col_types = FALSE) %>%
  mutate(
    age_label = factor(age_label, levels = AGE_LEVELS_BOTTOM_UP),
    sex_label = factor(sex_label, levels = c("Male", "Female"))
  )
stopifnot("Chapter 1 nations pyramid panel CSV is empty." = nrow(panel) > 0)

latest_nat <- panel %>%
  drop_na(age_label, sex_label, pyramid_share_pct, share_65plus_pct) %>%
  group_by(iso3) %>%
  dplyr::filter(year == max(year, na.rm = TRUE)) %>%
  ungroup()
stopifnot("No valid latest-year rows in Chapter 1 nations pyramid panel." = nrow(latest_nat) > 0)

yr_span_nat <- wb_year_span(latest_nat, "pyramid_share_pct")

ranked_nations <- latest_nat %>%
  group_by(iso3, country_name, year, share_65plus_pct) %>%
  summarise(.groups = "drop") %>%
  arrange(desc(share_65plus_pct)) %>%
  mutate(
    rank_oldest   = row_number(),
    rank_youngest = row_number(),
    facet_label   = sprintf("%s (%s) — %.1f%% 65+ [%d]", country_name, iso3, share_65plus_pct, year)
  )

max_abs_all <- ceiling(max(abs(latest_nat$pyramid_share_pct), na.rm = TRUE) * 2) / 2
max_abs_all <- max(max_abs_all, 4.5)
x_breaks <- unique(c(
  -rev(seq(2, floor(max_abs_all), by = 2)),
  0,
  seq(2, floor(max_abs_all), by = 2)
))

render_nation_pyramid_group <- function(order_sub_df, out_filename, title_txt, subtitle_txt) {
  plot_df <- latest_nat %>%
    dplyr::filter(iso3 %in% order_sub_df$iso3) %>%
    left_join(order_sub_df %>% dplyr::select(iso3, facet_label), by = "iso3") %>%
    mutate(facet_label = factor(facet_label, levels = order_sub_df$facet_label))

  p <- ggplot(plot_df, aes(x = pyramid_share_pct, y = age_label, fill = sex_label)) +
    geom_col(color = "white", linewidth = 0.20, width = 0.80, alpha = 0.92) +
    geom_vline(xintercept = 0, color = WB_COLORS$text_dark, linewidth = 0.50) +
    facet_wrap(~ facet_label, ncol = 3) +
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
      title    = title_txt,
      subtitle = subtitle_txt,
      x        = "Share of Total National Population (Male Left / Female Right, %)",
      y        = "Age Cohort",
      caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
    theme(
      strip.text    = element_text(family = FONT_FAMILY, face = "bold", size = 9.4, color = WB_COLORS$text_dark, hjust = 0),
      axis.text.y   = element_text(size = 7.4),
      panel.spacing = unit(0.75, "lines")
    )

  save_wb_plot(
    p,
    file.path(DIR_OUTPUTS, out_filename),
    width = 12.6,
    height = 8.8
  )
}

# FIGURE 1: 6 MOST-AGED / OLDEST DEMOGRAPHIC PROFILES
render_nation_pyramid_group(
  ranked_nations %>% slice_head(n = 6),
  "fig_ch1_nations_oldest_profiles_pyramids.png",
  "Oldest Demographic Profiles Across Study Nations (Highest 65+ Share)",
  "Cohort share of total national population (%) for the 6 highest-65+ share nations in latest available year"
)

# FIGURE 2: 6 YOUNGEST / LEAST-AGED DEMOGRAPHIC PROFILES
render_nation_pyramid_group(
  ranked_nations %>% arrange(share_65plus_pct) %>% slice_head(n = 6),
  "fig_ch1_nations_youngest_profiles_pyramids.png",
  "Youngest Demographic Profiles Across Study Nations (Lowest 65+ Share)",
  "Cohort share of total national population (%) for the 6 lowest-65+ share nations in latest available year"
)

# FIGURE 3: EXTENDED 18-NATION SMALL-MULTIPLES PYRAMID GRID (RANKED BY 65+)
sub_ext <- latest_nat %>% dplyr::filter(iso3 %in% EXTENDED_NATIONS)
ext_order_df <- ranked_nations %>% dplyr::filter(iso3 %in% EXTENDED_NATIONS)
plot_ext_df <- sub_ext %>%
  left_join(ext_order_df %>% dplyr::select(iso3, facet_label), by = "iso3") %>%
  mutate(facet_label = factor(facet_label, levels = ext_order_df$facet_label))

p_ext <- ggplot(plot_ext_df, aes(x = pyramid_share_pct, y = age_label, fill = sex_label)) +
  geom_col(color = "white", linewidth = 0.15, width = 0.82, alpha = 0.92) +
  geom_vline(xintercept = 0, color = WB_COLORS$text_dark, linewidth = 0.45) +
  facet_wrap(~ facet_label, ncol = 3) +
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
    title    = "Demographic Transition Spectrum Across 18 Major EU, OECD & Global Economies",
    subtitle = "Cohort share of total national population (%), ordered from oldest (Japan, Italy) to youngest (India)",
    x        = "Share of Total National Population (Male Left / Female Right, %)",
    y        = "Age Cohort",
    caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  theme(
    strip.text    = element_text(family = FONT_FAMILY, face = "bold", size = 8.8, color = WB_COLORS$text_dark, hjust = 0),
    axis.text.y   = element_text(size = 6.8),
    panel.spacing = unit(0.65, "lines")
  )

save_wb_plot(
  p_ext,
  file.path(DIR_OUTPUTS, "fig_ch1_nations_extended_18_pyramids.png"),
  width = 13.0,
  height = 15.8
)

message("SUCCESS: Rendered study nations demographic pyramid figures via R/ragg.")