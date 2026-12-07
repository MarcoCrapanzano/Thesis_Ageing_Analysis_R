# ==============================================================================
# Chapter 5: Technological & Healthcare Workforce Visualizations (600-DPI R/ragg)
# Script: 03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0_2.R
# Author: Marco Crapanzano
# ==============================================================================

required_pkgs <- c("dplyr", "readr", "tidyr", "ggplot2", "ggrepel")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(tidyr)
library(ggplot2)
library(ggrepel)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch5_tech_health_workforce"
DIR_OUTPUTS <- "04_outputs/ch5_tech_health_workforce"
panel_path  <- file.path(DIR_WRANGLE, "ch5_tech_health_panel.csv")
stopifnot("Chapter 5 panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)

GROUP_COLORS <- c(
  "Italy"     = WB_COLORS$italy,
  "EU & OECD" = WB_COLORS$eu_oecd,
  "OECD Only" = WB_COLORS$oecd_only
)

latest_single <- function(df, col_name) {
  df %>%
    dplyr::filter(year >= 2021, year <= 2024, !is.na(.data[[col_name]])) %>%
    arrange(geo_code, year) %>%
    group_by(geo_code) %>%
    slice_tail(n = 1) %>%
    ungroup() %>%
    dplyr::select(geo_code, country_name, group_category, all_of(col_name))
}

# ==============================================================================
# FIGURE 5.1: OLDER-ADULT DIGITAL SKILLS (55–74) ACROSS COUNTRIES
# ==============================================================================
dig_55 <- latest_single(panel, "dig_skills_55_74_pct") %>%
  arrange(dig_skills_55_74_pct) %>%
  mutate(
    country_label  = factor(country_name, levels = country_name),
    group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")),
    val_label      = sprintf("%.1f%%", dig_skills_55_74_pct)
  )

yr_s51 <- wb_year_span(panel, "dig_skills_55_74_pct", 2021, 2024)

p5_1 <- ggplot(dig_55, aes(x = dig_skills_55_74_pct, y = country_label, fill = group_category)) +
  geom_col(width = 0.68, alpha = 0.92) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 2.9, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.18
  ) +
  scale_fill_manual(values = GROUP_COLORS) +
  scale_x_continuous(limits = c(0, 82), breaks = seq(0, 70, 15)) +
  labs(
    title    = "Older-Adult Digital Skills Across Italy, EU & OECD Peers (Ages 55–74)",
    subtitle = sprintf("Basic or above basic digital skills, ages 55–74 (ind_type Y55_74), latest available (%s)", yr_s51),
    x        = "Share of Individuals Aged 55–74 (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Digital Society Statistics (isoc_sk_dskl_i21)", yr_s51)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p5_1, file.path(DIR_OUTPUTS, "fig_ch5_older_worker_digital_skills.png"), width = 10.8, height = 7.6)

# ==============================================================================
# FIGURE 5.2: DIGITAL SKILLS AGE GAP (25–54 VS. 55–74)
# ==============================================================================
dig_paired <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024, !is.na(dig_skills_55_74_pct), !is.na(dig_skills_25_54_pct)) %>%
  arrange(geo_code, year) %>%
  group_by(geo_code) %>%
  slice_tail(n = 1) %>%
  ungroup() %>%
  mutate(
    gap_pp    = dig_skills_25_54_pct - dig_skills_55_74_pct,
    gap_label = sprintf("%+.1f pp", gap_pp)
  ) %>%
  arrange(dig_skills_55_74_pct) %>%
  mutate(country_label = factor(country_name, levels = country_name))

dig_pts <- dig_paired %>%
  dplyr::select(country_label, dig_skills_55_74_pct, dig_skills_25_54_pct) %>%
  pivot_longer(cols = c(dig_skills_55_74_pct, dig_skills_25_54_pct), names_to = "cohort", values_to = "pct") %>%
  mutate(
    cohort_label = ifelse(cohort == "dig_skills_55_74_pct", "Ages 55–74", "Ages 25–54")
  )

max_x52 <- max(c(dig_paired$dig_skills_25_54_pct, dig_paired$dig_skills_55_74_pct), na.rm = TRUE) + 12

p5_2 <- ggplot(dig_paired) +
  geom_segment(
    aes(x = dig_skills_55_74_pct, xend = dig_skills_25_54_pct, y = country_label, yend = country_label),
    color = WB_COLORS$ref_line, linewidth = 0.9
  ) +
  geom_point(
    data = dig_pts,
    aes(x = pct, y = country_label, fill = cohort_label),
    shape = 21, color = "white", size = 3.5, stroke = 0.65
  ) +
  geom_text(
    aes(x = pmax(dig_skills_55_74_pct, dig_skills_25_54_pct) + 1.0, y = country_label, label = gap_label),
    family = FONT_FAMILY, size = 2.8, fontface = "bold", color = WB_COLORS$text_muted, hjust = 0
  ) +
  scale_fill_manual(values = c("Ages 55–74" = WB_COLORS$italy, "Ages 25–54" = WB_COLORS$eu_oecd)) +
  scale_x_continuous(limits = c(10, max(100, max_x52)), breaks = seq(20, 90, 20)) +
  labs(
    title    = "Generational Digital Skills Gap: Older Adults (55–74) vs. Prime Age (25–54)",
    subtitle = sprintf("Basic or above basic digital skills by age cohort, latest available (%s)", yr_s51),
    x        = "Share of Age Cohort (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Digital Society Statistics (isoc_sk_dskl_i21)", yr_s51)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p5_2, file.path(DIR_OUTPUTS, "fig_ch5_digital_skills_age_gap.png"), width = 10.8, height = 7.6)

# ==============================================================================
# FIGURE 5.3: PRACTICING NURSES PER 100,000 INHABITANTS
# ==============================================================================
nurs_df <- latest_single(panel, "nurses_per_100k") %>%
  arrange(nurses_per_100k) %>%
  mutate(
    country_label  = factor(country_name, levels = country_name),
    group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")),
    val_label      = sprintf("%.0f", nurses_per_100k)
  )

yr_s53 <- wb_year_span(panel, "nurses_per_100k", 2010, 2024)

p5_3 <- ggplot(nurs_df, aes(x = nurses_per_100k, y = country_label, fill = group_category)) +
  geom_col(width = 0.68, alpha = 0.92) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 2.9, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.2
  ) +
  scale_fill_manual(values = GROUP_COLORS) +
  scale_x_continuous(limits = c(0, 2200), breaks = seq(0, 1800, 400)) +
  labs(
    title    = "Practicing Nurse Density Across Italy, EU & OECD Peers",
    subtitle = sprintf("Practicing nurses per 100,000 inhabitants, latest available (%s)", yr_s53),
    x        = "Practicing Nurses per 100,000 Inhabitants",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Health Care Resources (hlth_rs_prsns)", yr_s53)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p5_3, file.path(DIR_OUTPUTS, "fig_ch5_practicing_nurses_per_100k.png"), width = 10.8, height = 7.6)

# ==============================================================================
# FIGURE 5.4: OLDER-WORKER EMPLOYMENT (55–64) VS. DIGITAL SKILLS (55–74)
# ==============================================================================
emp_55_latest <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024, !is.na(older_emp_rate_55_64_pct)) %>%
  arrange(geo_code, year) %>%
  group_by(geo_code) %>%
  slice_tail(n = 1) %>%
  ungroup() %>%
  dplyr::select(geo_code, emp_55_val = older_emp_rate_55_64_pct)

sub_54 <- dig_paired %>%
  inner_join(emp_55_latest, by = "geo_code") %>%
  dplyr::filter(!is.na(emp_55_val), !is.na(dig_skills_55_74_pct)) %>%
  mutate(group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")))

yr_s54 <- wb_year_span(panel, "older_emp_rate_55_64_pct", 2010, 2024)

p5_4 <- ggplot(sub_54, aes(x = emp_55_val, y = dig_skills_55_74_pct)) +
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
    title    = "Older-Worker Employment (55–64) vs. Older-Adult Digital Skills (55–74)",
    subtitle = sprintf("Older-worker employment rate (%s) vs. basic/above-basic digital skills (%s)", yr_s54, yr_s51),
    x        = "Older-Worker Employment Rate, Ages 55–64 (%)",
    y        = "Older-Adult Digital Skills, Ages 55–74 (%)",
    caption  = wb_source_caption(sprintf("Eurostat LFS & Digital Society (lfsi_emp_a [%s], isoc_sk_dskl_i21 [%s])", yr_s54, yr_s51))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p5_4, file.path(DIR_OUTPUTS, "fig_ch5_older_workforce_vs_digital_skills.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 4 Chapter 5 tech & health workforce 600-DPI figures via R/ragg.")