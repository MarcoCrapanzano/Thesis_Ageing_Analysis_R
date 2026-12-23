# ==============================================================================
# Chapter 6: Conclusions & Draghi Parallel Visualizations (600-DPI R/ragg)
# Script: 03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R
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

DIR_WRANGLE <- "02_data_processed/ch6_conclusions"
DIR_OUTPUTS <- "04_outputs/ch6_conclusions"
synth_path  <- file.path(DIR_WRANGLE, "ch6_draghi_thesis_panel.csv")
stopifnot("Chapter 6 synthesis CSV not found." = file.exists(synth_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

synth <- read_csv(synth_path, show_col_types = FALSE)
stopifnot("Chapter 6 synthesis CSV is empty." = nrow(synth) > 0)

if (!"older_emp_rate_55_64_pct" %in% names(synth) && "emp_55_64_pct" %in% names(synth)) {
  synth <- synth %>% dplyr::mutate(older_emp_rate_55_64_pct = emp_55_64_pct)
}
if (!"training_rate_55_64_pct" %in% names(synth) && "trng_55_64_pct" %in% names(synth)) {
  synth <- synth %>% dplyr::mutate(training_rate_55_64_pct = trng_55_64_pct)
}

GROUP_COLORS <- c(
  "Italy"     = WB_COLORS$italy,
  "EU & OECD" = WB_COLORS$eu_oecd,
  "OECD Only" = WB_COLORS$oecd_only
)

# ==============================================================================
# FIGURE 6.1: RETENTION (55–64) VS. DIGITAL READINESS (55–74) QUADRANT
# ==============================================================================
quad_df <- synth %>%
  drop_na(older_emp_rate_55_64_pct, dig_skills_55_74_pct) %>%
  dplyr::mutate(group_category = factor(group_category, levels = c("Italy", "EU & OECD", "OECD Only")))

stopifnot("Figure 6.1 quadrant dataset is empty." = nrow(quad_df) > 0)

med_x <- median(quad_df$older_emp_rate_55_64_pct, na.rm = TRUE)
med_y <- median(quad_df$dig_skills_55_74_pct, na.rm = TRUE)

p6_1 <- ggplot(quad_df, aes(x = older_emp_rate_55_64_pct, y = dig_skills_55_74_pct)) +
  geom_vline(xintercept = med_x, linetype = "dashed", color = WB_COLORS$ref_line, linewidth = 0.75) +
  geom_hline(yintercept = med_y, linetype = "dashed", color = WB_COLORS$ref_line, linewidth = 0.75) +
  geom_point(
    aes(fill = group_category),
    shape = 21, color = "white", size = 4.8, stroke = 0.9, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(label = country_name),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.0,
    color = WB_COLORS$text_dark,
    box.padding = 0.42,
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
    title    = "Labor Retention (55–64) vs. Older-Adult Digital Readiness (55–74)",
    subtitle = "Cross-country positioning against sample medians (dashed lines), latest available (2021–2024)",
    x        = "Older-Worker Employment Rate, Ages 55–64 (%)",
    y        = "Older-Adult Digital Skills, Ages 55–74 (%)",
    caption  = wb_source_caption("Eurostat LFS (lfsi_emp_a) & Digital Society (isoc_sk_dskl_i21); Draghi (2024) synthesis", "2021–2024")
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p6_1, file.path(DIR_OUTPUTS, "fig_ch6_policy_quadrant_retention_digital.png"), width = 11.2, height = 7.0)

# ==============================================================================
# FIGURE 6.2: ITALY VS. EU & OECD PEER MEAN ACROSS CORE POLICY INDICATORS
# ==============================================================================
comp_cols <- c(
  "older_emp_rate_55_64_pct" = "Older Emp. 55–64 (%)",
  "training_rate_55_64_pct"  = "Adult Training 55–64 (%)",
  "dig_skills_55_74_pct"     = "Digital Skills 55–74 (%)",
  "dig_skills_25_54_pct"     = "Digital Skills 25–54 (%)"
)

comp_df <- synth %>%
  dplyr::select(geo_code, group_category, all_of(names(comp_cols))) %>%
  pivot_longer(cols = all_of(names(comp_cols)), names_to = "metric", values_to = "val") %>%
  drop_na(val) %>%
  group_by(metric) %>%
  summarise(
    italy_val = {
      v <- val[geo_code == "IT"]
      if (length(v) == 0) NA_real_ else v[1]
    },
    peer_mean = mean(val[group_category == "EU & OECD"], na.rm = TRUE),
    .groups = "drop"
  ) %>%
  drop_na(italy_val, peer_mean) %>%
  dplyr::mutate(
    metric_label = factor(comp_cols[metric], levels = rev(unname(comp_cols))),
    gap_pp       = italy_val - peer_mean
  )

comp_pts <- comp_df %>%
  dplyr::select(metric_label, italy_val, peer_mean) %>%
  pivot_longer(cols = c(italy_val, peer_mean), names_to = "series", values_to = "pct") %>%
  dplyr::mutate(series_label = ifelse(series == "italy_val", "Italy", "EU & OECD Mean"))

p6_2 <- ggplot(comp_df) +
  geom_segment(
    aes(x = peer_mean, xend = italy_val, y = metric_label, yend = metric_label),
    color = WB_COLORS$ref_line, linewidth = 1.0
  ) +
  geom_point(
    data = comp_pts,
    aes(x = pct, y = metric_label, fill = series_label),
    shape = 21, color = "white", size = 4.2, stroke = 0.75
  ) +
  geom_text(
    aes(x = pmax(italy_val, peer_mean) + 1.5, y = metric_label, label = sprintf("%+.1f pp", gap_pp)),
    family = FONT_FAMILY, size = 3.0, fontface = "bold", color = WB_COLORS$text_dark, hjust = 0
  ) +
  scale_fill_manual(values = c("Italy" = WB_COLORS$italy, "EU & OECD Mean" = WB_COLORS$eu_oecd)) +
  scale_x_continuous(limits = c(0, 96), breaks = seq(0, 80, 20)) +
  labs(
    title    = "Italy vs. EU & OECD Benchmark: Retention, Training & Digital Skills",
    subtitle = "Percentage-point gaps between Italy and EU & OECD peer averages, latest available (2021–2024)",
    x        = "Share / Rate (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat LFS, Adult Learning & Digital Society (isoc_sk_dskl_i21)", "2021–2024")
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(p6_2, file.path(DIR_OUTPUTS, "fig_ch6_italy_benchmark_gaps.png"), width = 10.8, height = 6.2)

message("SUCCESS: Rendered both Chapter 6 synthesis 600-DPI figures via R/ragg.")