# ==============================================================================
# Chapter 4: Publication-Grade Workforce Ageing Visualizations (600-DPI R/ragg)
# Script: 03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R
# Author: Marco Crapanzano
# ==============================================================================

required_pkgs <- c("dplyr", "readr", "tidyr", "ggplot2")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(tidyr)
library(ggplot2)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch4_workforce_ageing"
DIR_OUTPUTS <- "04_outputs/ch4_workforce_ageing"
panel_path  <- file.path(DIR_WRANGLE, "ch4_workforce_panel.csv")
stopifnot("Chapter 4 panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)
stopifnot("Chapter 4 workforce panel CSV is empty." = nrow(panel) > 0)

GROUP_COLORS <- c(
  "Italy"     = WB_COLORS$italy,
  "EU & OECD" = WB_COLORS$eu_oecd,
  "OECD Only" = WB_COLORS$oecd_only
)

last_non_na <- function(x) {
  vals <- x[!is.na(x)]
  if (length(vals) == 0) return(x[NA_integer_])
  vals[length(vals)]
}

latest_df <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024) %>%
  arrange(geo_code, nace_r2, year) %>%
  group_by(geo_code, nace_r2) %>%
  summarise(
    country_name             = last_non_na(country_name),
    group_category           = last_non_na(group_category),
    sector_name              = last_non_na(sector_name),
    mature_workforce_share_pct = last_non_na(mature_workforce_share_pct),
    senior_65plus_share_pct  = last_non_na(senior_65plus_share_pct),
    older_emp_rate_55_64_pct = last_non_na(older_emp_rate_55_64_pct),
    training_rate_55_64_pct  = last_non_na(training_rate_55_64_pct),
    .groups = "drop"
  )

# ==============================================================================
# FIGURE 4.1: ITALY SECTORAL MATURE WORKFORCE SHARE (55+) — BASELINE VS LATEST
# ==============================================================================
it_sec <- panel %>%
  dplyr::filter(geo_code == "IT", nace_r2 != "TOTAL") %>%
  drop_na(mature_workforce_share_pct)

stopifnot("Italy sectoral mature workforce series is empty." = nrow(it_sec) > 0)

yr_s41 <- wb_year_span(it_sec, "mature_workforce_share_pct", 2005, 2024)
yr_a41 <- min(it_sec$year)
yr_b41 <- max(it_sec$year)

it_comp <- it_sec %>%
  dplyr::filter(year %in% c(yr_a41, yr_b41)) %>%
  dplyr::select(sector_name, year, mature_workforce_share_pct) %>%
  pivot_wider(names_from = year, values_from = mature_workforce_share_pct, names_prefix = "yr_") %>%
  rename(v_start = paste0("yr_", yr_a41), v_end = paste0("yr_", yr_b41)) %>%
  drop_na(v_start, v_end) %>%
  arrange(v_end) %>%
  mutate(
    sector_label = factor(sector_name, levels = sector_name),
    delta_label  = sprintf("%+.1f pp", v_end - v_start)
  )

it_pts <- it_comp %>%
  dplyr::select(sector_label, v_start, v_end) %>%
  pivot_longer(cols = c(v_start, v_end), names_to = "period", values_to = "share_val") %>%
  mutate(
    period_label = ifelse(
      period == "v_start",
      sprintf("Baseline (%d)", yr_a41),
      sprintf("Latest (%d)", yr_b41)
    )
  )

p4_1 <- ggplot(it_comp) +
  geom_segment(
    aes(x = v_start, xend = v_end, y = sector_label, yend = sector_label),
    color = WB_COLORS$ref_line, linewidth = 0.9
  ) +
  geom_point(
    data = it_pts,
    aes(x = share_val, y = sector_label, fill = period_label),
    shape = 21, color = "white", size = 3.8, stroke = 0.7
  ) +
  geom_text(
    aes(x = v_end + 0.6, y = sector_label, label = delta_label),
    family = FONT_FAMILY, size = 3.0, fontface = "bold", color = WB_COLORS$text_muted, hjust = 0
  ) +
  scale_fill_manual(values = setNames(
    c(WB_COLORS$oecd_only, WB_COLORS$italy),
    c(sprintf("Baseline (%d)", yr_a41), sprintf("Latest (%d)", yr_b41))
  )) +
  scale_x_continuous(limits = c(5, 42), breaks = seq(10, 35, 5)) +
  labs(
    title    = "Sectoral Workforce Ageing Across Italy's Economy (Ages 55+ Share)",
    subtitle = sprintf("Share of sectoral employment aged 55 and older in Italy, %d vs. %d", yr_a41, yr_b41),
    x        = "Mature Workforce Share (% of Sectoral Employment, Ages 55+)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Labour Force Survey by NACE Rev. 2 (lfsa_egan2)", yr_s41)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p4_1, file.path(DIR_OUTPUTS, "fig_ch4_sectoral_mature_share_italy.png"), width = 10.8, height = 6.8)

# ==============================================================================
# FIGURE 4.2: CROSS-COUNTRY OLDER-WORKER EMPLOYMENT RATE (55–64)
# ==============================================================================
cc_55_64 <- latest_df %>%
  dplyr::filter(nace_r2 == "TOTAL") %>%
  drop_na(older_emp_rate_55_64_pct) %>%
  arrange(older_emp_rate_55_64_pct) %>%
  mutate(
    country_label  = factor(country_name, levels = country_name),
    group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")),
    val_label      = sprintf("%.1f%%", older_emp_rate_55_64_pct)
  )

yr_s42 <- wb_year_span(panel %>% dplyr::filter(nace_r2 == "TOTAL"), "older_emp_rate_55_64_pct", 2021, 2024)

p4_2 <- ggplot(cc_55_64, aes(x = older_emp_rate_55_64_pct, y = country_label, fill = group_category)) +
  geom_col(width = 0.68, alpha = 0.92) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 2.9, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.18
  ) +
  scale_fill_manual(values = GROUP_COLORS) +
  scale_x_continuous(limits = c(0, 92), breaks = seq(0, 80, 20)) +
  labs(
    title    = "Older-Worker Employment Rates Across Italy, EU & OECD Peers (Ages 55–64)",
    subtitle = sprintf("Employment rate as a percentage of population aged 55–64, latest available (%s)", yr_s42),
    x        = "Employment Rate, Ages 55–64 (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Labour Force Survey (lfsi_emp_a)", yr_s42)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p4_2, file.path(DIR_OUTPUTS, "fig_ch4_cross_country_older_emp_55_64.png"), width = 10.8, height = 8.0)

# ==============================================================================
# FIGURE 4.3: PRE-RETIREMENT (55–64) VS. SENIOR (65+) SHARE ACROSS COUNTRIES
# ==============================================================================
cc_mat <- latest_df %>%
  dplyr::filter(nace_r2 == "TOTAL") %>%
  drop_na(mature_workforce_share_pct, senior_65plus_share_pct) %>%
  mutate(share_55_64 = pmax(mature_workforce_share_pct - senior_65plus_share_pct, 0)) %>%
  arrange(mature_workforce_share_pct) %>%
  mutate(
    country_label = factor(country_name, levels = country_name),
    tot_label     = sprintf("%.1f%%", mature_workforce_share_pct)
  )

mat_pts <- cc_mat %>%
  dplyr::select(country_label, senior_65plus_share_pct, mature_workforce_share_pct) %>%
  pivot_longer(
    cols = c(senior_65plus_share_pct, mature_workforce_share_pct),
    names_to = "tier",
    values_to = "share_pct"
  ) %>%
  mutate(
    tier_label = ifelse(tier == "senior_65plus_share_pct", "Ages 65+ Share", "All Ages 55+ Share")
  )

yr_s43 <- wb_year_span(panel %>% dplyr::filter(nace_r2 == "TOTAL"), "mature_workforce_share_pct", 2021, 2024)

p4_3 <- ggplot(cc_mat) +
  geom_segment(
    aes(x = senior_65plus_share_pct, xend = mature_workforce_share_pct, y = country_label, yend = country_label),
    color = WB_COLORS$ref_line, linewidth = 0.85
  ) +
  geom_point(
    data = mat_pts,
    aes(x = share_pct, y = country_label, fill = tier_label),
    shape = 21, color = "white", size = 3.4, stroke = 0.6
  ) +
  geom_text(
    aes(x = mature_workforce_share_pct + 0.6, y = country_label, label = tot_label),
    family = FONT_FAMILY, size = 2.8, fontface = "bold", color = WB_COLORS$text_muted, hjust = 0
  ) +
  scale_fill_manual(values = c("Ages 65+ Share" = WB_COLORS$italy, "All Ages 55+ Share" = WB_COLORS$eu_oecd)) +
  scale_x_continuous(limits = c(0, 34), breaks = seq(0, 30, 5)) +
  labs(
    title    = "Senior (65+) vs. Total Mature (55+) Employment Share Across Countries",
    subtitle = sprintf("Share of total employment aged 65+ vs. all workers aged 55+, latest available (%s)", yr_s43),
    x        = "Share of Total National Employment (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Labour Force Survey by NACE Rev. 2 (lfsa_egan2)", yr_s43)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p4_3, file.path(DIR_OUTPUTS, "fig_ch4_cohort_exit_stepdown_60_64.png"), width = 10.8, height = 8.0)

# ==============================================================================
# FIGURE 4.4: OLDER-WORKER TRAINING PARTICIPATION VS. EMPLOYMENT RATE (55–64)
# ==============================================================================
sub_tr <- latest_df %>%
  dplyr::filter(nace_r2 == "TOTAL") %>%
  drop_na(older_emp_rate_55_64_pct, training_rate_55_64_pct) %>%
  mutate(group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")))

yr_s44 <- wb_year_span(panel %>% dplyr::filter(nace_r2 == "TOTAL"), "training_rate_55_64_pct", 2021, 2024)

p4_4 <- ggplot(sub_tr, aes(x = older_emp_rate_55_64_pct, y = training_rate_55_64_pct)) +
  geom_point(
    aes(fill = group_category),
    shape = 21, color = "white", size = 4.6, stroke = 0.9, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(label = country_name),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.0,
    color = WB_COLORS$text_dark,
    box.padding = 0.4,
    point.padding = 0.3,
    min.segment.length = 0.15,
    segment.color = WB_COLORS$axis_gray,
    segment.size = 0.35,
    seed = 42,
    max.overlaps = Inf,
    show.legend = FALSE
  ) +
  scale_fill_manual(values = GROUP_COLORS) +
  labs(
    title    = "Older-Worker Employment vs. Continuous Adult Training (Ages 55–64)",
    subtitle = sprintf("Older-worker employment rate (%s) vs. education & training participation aged 55–64 (%s)", yr_s42, yr_s44),
    x        = "Older-Worker Employment Rate, Ages 55–64 (%)",
    y        = "Adult Education & Training Participation, Ages 55–64 (%)",
    caption  = wb_source_caption(sprintf("Eurostat LFS & Adult Learning Statistics (lfsi_emp_a [%s], trng_lfse_01 [%s])", yr_s42, yr_s44))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p4_4, file.path(DIR_OUTPUTS, "fig_ch4_older_worker_training_gap.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 4 Chapter 4 workforce-ageing 600-DPI figures via R/ragg.")