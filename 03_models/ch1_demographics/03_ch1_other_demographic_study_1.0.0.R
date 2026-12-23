# ==============================================================================
# Chapter 1 (Subchapter 1.1): Other Demographic & Structural Study (R/ragg 600 DPI)
# Script: 03_models/ch1_demographics/03_ch1_other_demographic_study_1.0.0.R
# Author: Marco Crapanzano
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
panel_path  <- file.path(DIR_WRANGLE, "ch1_demographic_significance_panel.csv")
stopifnot("Chapter 1 demographic significance panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

old_support_fig <- file.path(DIR_OUTPUTS, "fig_ch1_support_ratio_and_sex_imbalance.png")
if (file.exists(old_support_fig)) unlink(old_support_fig)

panel <- read_csv(panel_path, show_col_types = FALSE)
stopifnot("Chapter 1 demographic significance panel CSV is empty." = nrow(panel) > 0)

latest_df <- panel %>%
  drop_na(share_65plus_pct) %>%
  group_by(unit_level, unit_id) %>%
  dplyr::filter(year == max(year, na.rm = TRUE)) %>%
  ungroup()

# ==============================================================================
# FIGURE 1: AGEING LEVEL VS. 10-YEAR COHORT SHIFT ACROSS STUDY NATIONS
# ==============================================================================
nat_latest <- latest_df %>%
  dplyr::filter(unit_level == "NATION") %>%
  drop_na(share_65plus_pct, delta_share_65plus_10y_pp) %>%
  mutate(
    is_ita = (unit_id == "ITA"),
    label_group = ifelse(is_ita, "Italy (ITA)", "Study Nations")
  )

yr_span_nat <- wb_year_span(
  panel %>% dplyr::filter(unit_level == "NATION"),
  "delta_share_65plus_10y_pp"
)

if (nrow(nat_latest) > 0) {
  med_65_nat    <- median(nat_latest$share_65plus_pct, na.rm = TRUE)
  med_delta_nat <- median(nat_latest$delta_share_65plus_10y_pp, na.rm = TRUE)

  p1 <- ggplot(nat_latest, aes(x = share_65plus_pct, y = delta_share_65plus_10y_pp)) +
    geom_vline(xintercept = med_65_nat, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_hline(yintercept = med_delta_nat, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_point(
      aes(fill = label_group, size = ifelse(is_ita, 5.2, 3.6)),
      shape = 21, color = "white", stroke = 0.85, alpha = 0.92
    ) +
    ggrepel::geom_text_repel(
      aes(label = unit_id, color = label_group),
      family = FONT_FAMILY,
      fontface = "bold",
      size = 3.0,
      box.padding = 0.4,
      point.padding = 0.3,
      min.segment.length = 0.15,
      segment.color = WB_COLORS$axis_gray,
      segment.size = 0.35,
      seed = 42,
      max.overlaps = Inf,
      show.legend = FALSE
    ) +
    scale_size_identity() +
    scale_fill_manual(
      values = c(
        "Italy (ITA)"   = WB_COLORS$italy,
        "Study Nations" = WB_COLORS$eu_oecd
      )
    ) +
    scale_color_manual(
      values = c(
        "Italy (ITA)"   = WB_COLORS$italy,
        "Study Nations" = WB_COLORS$text_dark
      ),
      guide = "none"
    ) +
    labs(
      title    = "Demographic Ageing Level vs. 10-Year Cohort Shift Across Study Nations",
      subtitle = "Share of population aged 65+ (%) vs. 10-year change in 65+ share (percentage points, latest available year)",
      x        = "Population Aged 65+ (% of Total Population)",
      y        = "10-Year Change in 65+ Share (Percentage Points)",
      caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p1,
    file.path(DIR_OUTPUTS, "fig_ch1_ageing_pace_vs_level.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# FIGURE 2: AGEING LEVEL VS. 10-YEAR COHORT SHIFT ACROSS ITALIAN NUTS-2 REGIONS
# ==============================================================================
reg_pace <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_65plus_pct, delta_share_65plus_10y_pp)

yr_span_reg <- wb_year_span(
  panel %>% dplyr::filter(unit_level == "NUTS2_REGION"),
  "share_80plus_pct"
)

if (nrow(reg_pace) > 0) {
  med_65_reg    <- median(reg_pace$share_65plus_pct, na.rm = TRUE)
  med_delta_reg <- median(reg_pace$delta_share_65plus_10y_pp, na.rm = TRUE)

  p1_reg <- ggplot(reg_pace, aes(x = share_65plus_pct, y = delta_share_65plus_10y_pp)) +
    geom_vline(xintercept = med_65_reg, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_hline(yintercept = med_delta_reg, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_point(
      aes(fill = group_label),
      shape = 21, color = "white", size = 4.2, stroke = 0.85, alpha = 0.92
    ) +
    ggrepel::geom_text_repel(
      aes(label = unit_name),
      family = FONT_FAMILY,
      fontface = "bold",
      size = 3.0,
      color = WB_COLORS$text_dark,
      box.padding = 0.45,
      point.padding = 0.3,
      min.segment.length = 0.15,
      segment.color = WB_COLORS$axis_gray,
      segment.size = 0.35,
      seed = 42,
      max.overlaps = Inf,
      show.legend = FALSE
    ) +
    scale_fill_manual(
      values = c(
        "North-West"      = WB_COLORS$eu_oecd,
        "North-East"      = WB_COLORS$oecd_only,
        "Center"          = WB_COLORS$eu_only,
        "South & Islands" = WB_COLORS$italy
      )
    ) +
    labs(
      title    = "Regional Ageing Level vs. 10-Year Cohort Shift Across Italian NUTS-2 Regions",
      subtitle = "Share of regional population aged 65+ (%) vs. 10-year change in 65+ share (percentage points)",
      x        = "Population Aged 65+ (% of Total Regional Population)",
      y        = "10-Year Change in 65+ Share (Percentage Points)",
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p1_reg,
    file.path(DIR_OUTPUTS, "fig_ch1_italy_regions_ageing_pace_vs_level.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# FIGURE 3: OLDEST-OLD (80+) SHARE ACROSS ITALIAN NUTS-2 REGIONS (LATEST YEAR)
# ==============================================================================
reg_latest <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_80plus_pct, unit_name) %>%
  arrange(share_80plus_pct) %>%
  mutate(region_label = factor(unit_name, levels = unit_name))

if (nrow(reg_latest) > 0) {
  p2 <- ggplot(reg_latest, aes(x = share_80plus_pct, y = region_label)) +
    geom_segment(
      aes(x = 0, xend = share_80plus_pct, y = region_label, yend = region_label),
      color = WB_COLORS$ref_line, linewidth = 0.65
    ) +
    geom_point(
      aes(fill = group_label),
      shape = 21, color = "white", size = 3.8, stroke = 0.7
    ) +
    geom_text(
      aes(x = share_80plus_pct + 0.12, label = sprintf("%.1f%%", share_80plus_pct)),
      family = FONT_FAMILY,
      size = 2.8,
      color = WB_COLORS$text_muted,
      hjust = 0
    ) +
    scale_fill_manual(
      values = c(
        "North-West"      = WB_COLORS$eu_oecd,
        "North-East"      = WB_COLORS$oecd_only,
        "Center"          = WB_COLORS$eu_only,
        "South & Islands" = WB_COLORS$italy
      )
    ) +
    scale_x_continuous(
      limits = c(0, max(reg_latest$share_80plus_pct, na.rm = TRUE) + 1.2),
      breaks = seq(0, 15, by = 2),
      labels = function(x) sprintf("%.0f%%", x)
    ) +
    labs(
      title    = "Oldest-Old (80+) Population Share Across Italian NUTS-2 Regions",
      subtitle = "Share of total regional population aged 80 and older (%), colored by Italian macro-area",
      x        = "Population Aged 80+ (% of Total Regional Population)",
      y        = NULL,
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
    theme(axis.text.y = element_text(size = 8.8))

  save_wb_plot(
    p2,
    file.path(DIR_OUTPUTS, "fig_ch1_oldest_old_share_italy_regions.png"),
    width = 10.8,
    height = 8.4
  )
}

# ==============================================================================
# FIGURE 4: 65+ FEMALE-TO-MALE RATIO VS. PERCENTAGE OF 65+ OVER TOTAL POPULATION
# ==============================================================================
reg_sex65 <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_65plus_pct, female_to_male_ratio_65plus)

if (nrow(reg_sex65) > 0) {
  med_65_s  <- median(reg_sex65$share_65plus_pct, na.rm = TRUE)
  med_fm_s  <- median(reg_sex65$female_to_male_ratio_65plus, na.rm = TRUE)

  p3_reg <- ggplot(
    reg_sex65,
    aes(x = share_65plus_pct, y = female_to_male_ratio_65plus)
  ) +
    geom_vline(xintercept = med_65_s, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_hline(yintercept = med_fm_s, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_point(
      aes(fill = group_label),
      shape = 21, color = "white", size = 4.2, stroke = 0.85, alpha = 0.92
    ) +
    ggrepel::geom_text_repel(
      aes(label = unit_name),
      family = FONT_FAMILY,
      fontface = "bold",
      size = 3.0,
      color = WB_COLORS$text_dark,
      box.padding = 0.45,
      point.padding = 0.3,
      min.segment.length = 0.15,
      segment.color = WB_COLORS$axis_gray,
      segment.size = 0.35,
      seed = 42,
      max.overlaps = Inf,
      show.legend = FALSE
    ) +
    scale_fill_manual(
      values = c(
        "North-West"      = WB_COLORS$eu_oecd,
        "North-East"      = WB_COLORS$oecd_only,
        "Center"          = WB_COLORS$eu_only,
        "South & Islands" = WB_COLORS$italy
      )
    ) +
    scale_x_continuous(labels = function(x) sprintf("%.1f%%", x)) +
    scale_y_continuous(labels = function(y) sprintf("%.2f", y)) +
    labs(
      title    = "Older-Age Sex Ratio (65+ F/M) vs. Population Aged 65+ Share Across Italian Regions",
      subtitle = "Female-to-male ratio among adults aged 65+ against share of total regional population aged 65+ (%)",
      x        = "Population Aged 65+ (% of Total Regional Population)",
      y        = "Female-to-Male Ratio at Ages 65+ (F / M)",
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p3_reg,
    file.path(DIR_OUTPUTS, "fig_ch1_sex_ratio_65plus_vs_share_65plus.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# EXPORT CHAPTER 1.1 STRUCTURAL DIAGNOSTIC SUMMARY TABLE (CSV + MARKDOWN)
# ==============================================================================
summary_tbl <- latest_df %>%
  dplyr::select(
    unit_level, unit_id, unit_name, group_label, year,
    share_65plus_pct, share_80plus_pct, old_age_dependency_ratio,
    potential_support_ratio_15_64_per_65plus, female_to_male_ratio_65plus,
    delta_share_65plus_10y_pp
  ) %>%
  arrange(unit_level, desc(share_65plus_pct))

write_csv(summary_tbl, file.path(DIR_OUTPUTS, "table_ch1_demographic_significance.csv"))

md_lines <- c(
  "# Table 1.1: Structural Demographic Significance Across Study Units (Latest Available Year)",
  "",
  "| Level | Code | Name | Macro Group | Year | 65+ (%) | 80+ (%) | Old-Age Dep. (%) | Support Ratio (15–64 / 65+) | F:M 65+ | 10y Δ 65+ (pp) |",
  "| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
)

fmt_num <- function(x, digits = 1, signed = FALSE) {
  spec <- if (signed) sprintf("%%+.%df", digits) else sprintf("%%.%df", digits)
  ifelse(is.na(x), "NA", sprintf(spec, x))
}

for (i in seq_len(nrow(summary_tbl))) {
  r <- summary_tbl[i, ]
  md_lines <- c(
    md_lines,
    sprintf(
      "| %s | `%s` | %s | %s | %d | %s | %s | %s | %s | %s | %s |",
      r$unit_level, r$unit_id, r$unit_name, r$group_label, as.integer(r$year),
      fmt_num(r$share_65plus_pct, 1), fmt_num(r$share_80plus_pct, 1),
      fmt_num(r$old_age_dependency_ratio, 1),
      fmt_num(r$potential_support_ratio_15_64_per_65plus, 2),
      fmt_num(r$female_to_male_ratio_65plus, 2),
      fmt_num(r$delta_share_65plus_10y_pp, 1, signed = TRUE)
    )
  )
}

md_lines <- c(
  md_lines,
  "",
  "Source: Marco Crapanzano's elaboration on Eurostat (`demo_r_pjangroup`, `demo_pjan`) and World Bank WDI 5-year cohort series. Missing cells reflect unavailable waves or horizons and are not interpolated."
)

writeLines(md_lines, file.path(DIR_OUTPUTS, "table_ch1_demographic_significance.md"))

message("SUCCESS: Rendered updated Chapter 1 structural demographic study charts and summary table.")