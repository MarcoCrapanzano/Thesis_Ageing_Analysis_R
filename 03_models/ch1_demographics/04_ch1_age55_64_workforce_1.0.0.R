# ==============================================================================
# Chapter 1 (Subchapter 1.1): Age 55-64 Ageing Workforce Study (R/ragg 600 DPI)
# Script: 03_models/ch1_demographics/04_ch1_age55_64_workforce_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Render 600-DPI late-career (55-64) demographic charts across all
#          Chapter 1 study nations and Italian NUTS-2 regions, and export a
#          summary diagnostic table without duplicating full-pyramid plots.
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
panel_path  <- file.path(DIR_WRANGLE, "ch1_age55_64_workforce_panel.csv")
stopifnot("Chapter 1 age 55-64 workforce panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)
stopifnot("Chapter 1 age 55-64 workforce panel CSV is empty." = nrow(panel) > 0)

latest_df <- panel %>%
  drop_na(share_55_64_total_pct) %>%
  group_by(unit_level, unit_id) %>%
  dplyr::filter(year == max(year, na.rm = TRUE)) %>%
  ungroup()

nat_panel <- panel %>% dplyr::filter(unit_level == "NATION")
reg_panel <- panel %>% dplyr::filter(unit_level == "NUTS2_REGION")

yr_span_nat <- wb_year_span(nat_panel, "share_55_64_total_pct")
yr_span_reg <- wb_year_span(reg_panel, "share_55_64_total_pct")

# ==============================================================================
# FIGURE 1: AGE 55-64 SHARE VS. 10-YEAR COHORT SHIFT ACROSS STUDY NATIONS
# ==============================================================================
nat_latest <- latest_df %>%
  dplyr::filter(unit_level == "NATION") %>%
  drop_na(share_55_64_total_pct, delta_share_55_64_10y_pp) %>%
  mutate(
    is_ita = (unit_id == "ITA"),
    label_group = ifelse(is_ita, "Italy (ITA)", "Study Nations")
  )

if (nrow(nat_latest) > 0) {
  med_55_nat    <- median(nat_latest$share_55_64_total_pct, na.rm = TRUE)
  med_delta_nat <- median(nat_latest$delta_share_55_64_10y_pp, na.rm = TRUE)

  p1 <- ggplot(nat_latest, aes(x = share_55_64_total_pct, y = delta_share_55_64_10y_pp)) +
    geom_vline(xintercept = med_55_nat, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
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
    scale_x_continuous(labels = function(x) sprintf("%.1f%%", x)) +
    labs(
      title    = "Late-Career Workforce Cohort (55–64): Level vs. 10-Year Shift Across Study Nations",
      subtitle = "Share of total population aged 55–64 (%) vs. 10-year change in 55–64 share (percentage points, latest year)",
      x        = "Population Aged 55–64 (% of Total Population)",
      y        = "10-Year Change in 55–64 Share (Percentage Points)",
      caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p1,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_nations_pace_vs_level.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# FIGURE 2: SHARE OF AGE 55-64 WITHIN WORKING-AGE (15-64) ACROSS STUDY NATIONS
# ==============================================================================
nat_work55 <- latest_df %>%
  dplyr::filter(unit_level == "NATION") %>%
  drop_na(share_55_64_working_pct, unit_name) %>%
  arrange(share_55_64_working_pct) %>%
  mutate(
    nation_label = factor(
      sprintf("%s (%s)", unit_name, unit_id),
      levels = sprintf("%s (%s)", unit_name, unit_id)
    ),
    is_ita = (unit_id == "ITA")
  )

if (nrow(nat_work55) > 0) {
  p2_nat <- ggplot(nat_work55, aes(x = share_55_64_working_pct, y = nation_label)) +
    geom_segment(
      aes(x = 0, xend = share_55_64_working_pct, y = nation_label, yend = nation_label),
      color = WB_COLORS$ref_line, linewidth = 0.65
    ) +
    geom_point(
      aes(fill = ifelse(is_ita, "Italy (ITA)", "Study Nations"), size = ifelse(is_ita, 4.4, 3.2)),
      shape = 21, color = "white", stroke = 0.75, alpha = 0.94
    ) +
    geom_text(
      aes(x = share_55_64_working_pct + 0.35, label = sprintf("%.1f%%", share_55_64_working_pct)),
      family = FONT_FAMILY,
      size = 2.6,
      color = WB_COLORS$text_muted,
      hjust = 0
    ) +
    scale_size_identity() +
    scale_fill_manual(
      name   = NULL,
      values = c(
        "Italy (ITA)"   = WB_COLORS$italy,
        "Study Nations" = WB_COLORS$eu_oecd
      )
    ) +
    scale_x_continuous(
      limits = c(0, max(nat_work55$share_55_64_working_pct, na.rm = TRUE) + 3.0),
      breaks = seq(0, 40, by = 5),
      labels = function(x) sprintf("%.0f%%", x)
    ) +
    labs(
      title    = "Late-Career Share Within Working-Age Population (55–64 / 15–64) Across Study Nations",
      subtitle = "Percentage of the 15–64 working-age cohort aged 55–64 in latest available year",
      x        = "Share of Working-Age Population (15–64) Aged 55–64 (%)",
      y        = NULL,
      caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
    theme(axis.text.y = element_text(size = 7.6))

  save_wb_plot(
    p2_nat,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_nations_working_age_share.png"),
    width = 11.4,
    height = 11.6
  )
}

# ==============================================================================
# FIGURE 3: AGE 55-64 F/M RATIO VS. 55-64 SHARE ACROSS ALL STUDY NATIONS
# ==============================================================================
nat_sex55 <- latest_df %>%
  dplyr::filter(unit_level == "NATION") %>%
  drop_na(share_55_64_total_pct, female_to_male_ratio_55_64) %>%
  mutate(
    is_ita = (unit_id == "ITA"),
    label_group = ifelse(is_ita, "Italy (ITA)", "Study Nations")
  )

if (nrow(nat_sex55) > 0) {
  med_55_ns <- median(nat_sex55$share_55_64_total_pct, na.rm = TRUE)
  med_fm_ns <- median(nat_sex55$female_to_male_ratio_55_64, na.rm = TRUE)

  p3_nat <- ggplot(
    nat_sex55,
    aes(x = share_55_64_total_pct, y = female_to_male_ratio_55_64)
  ) +
    geom_vline(xintercept = med_55_ns, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
    geom_hline(yintercept = med_fm_ns, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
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
    scale_x_continuous(labels = function(x) sprintf("%.1f%%", x)) +
    scale_y_continuous(labels = function(y) sprintf("%.2f", y)) +
    labs(
      title    = "Late-Career Sex Ratio (55–64 F/M) vs. Population Aged 55–64 Share Across Study Nations",
      subtitle = "Female-to-male ratio at ages 55–64 against share of total population aged 55–64 (%, latest year)",
      x        = "Population Aged 55–64 (% of Total Population)",
      y        = "Female-to-Male Ratio at Ages 55–64 (F / M)",
      caption  = wb_source_caption("Eurostat (demo_pjan) and World Bank WDI 5-Year Cohort Series", yr_span_nat)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p3_nat,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_nations_sex_ratio_vs_share.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# FIGURE 4: AGE 55-64 SHARE VS. 10-YEAR COHORT SHIFT ACROSS ITALIAN REGIONS
# ==============================================================================
reg_pace <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_55_64_total_pct, delta_share_55_64_10y_pp)

if (nrow(reg_pace) > 0) {
  med_55_reg    <- median(reg_pace$share_55_64_total_pct, na.rm = TRUE)
  med_delta_reg <- median(reg_pace$delta_share_55_64_10y_pp, na.rm = TRUE)

  p2 <- ggplot(reg_pace, aes(x = share_55_64_total_pct, y = delta_share_55_64_10y_pp)) +
    geom_vline(xintercept = med_55_reg, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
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
    scale_x_continuous(labels = function(x) sprintf("%.1f%%", x)) +
    labs(
      title    = "Late-Career Cohort (55–64): Level vs. 10-Year Shift Across Italian NUTS-2 Regions",
      subtitle = "Share of regional population aged 55–64 (%) vs. 10-year change in 55–64 share (percentage points)",
      x        = "Population Aged 55–64 (% of Total Regional Population)",
      y        = "10-Year Change in 55–64 Share (Percentage Points)",
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p2,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_italy_regions_pace_vs_level.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# FIGURE 5: SHARE OF AGE 55-64 WITHIN WORKING-AGE (15-64) IN ITALIAN REGIONS
# ==============================================================================
reg_work55 <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_55_64_working_pct, unit_name) %>%
  arrange(share_55_64_working_pct) %>%
  mutate(region_label = factor(unit_name, levels = unit_name))

if (nrow(reg_work55) > 0) {
  p3 <- ggplot(reg_work55, aes(x = share_55_64_working_pct, y = region_label)) +
    geom_segment(
      aes(x = 0, xend = share_55_64_working_pct, y = region_label, yend = region_label),
      color = WB_COLORS$ref_line, linewidth = 0.65
    ) +
    geom_point(
      aes(fill = group_label),
      shape = 21, color = "white", size = 3.8, stroke = 0.7
    ) +
    geom_text(
      aes(x = share_55_64_working_pct + 0.25, label = sprintf("%.1f%%", share_55_64_working_pct)),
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
      limits = c(0, max(reg_work55$share_55_64_working_pct, na.rm = TRUE) + 2.5),
      breaks = seq(0, 40, by = 5),
      labels = function(x) sprintf("%.0f%%", x)
    ) +
    labs(
      title    = "Late-Career Share Within Working-Age Population (55–64 / 15–64) Across Italian Regions",
      subtitle = "Percentage of the 15–64 working-age cohort aged 55–64 in latest available year, by macro-area",
      x        = "Share of Working-Age Population (15–64) Aged 55–64 (%)",
      y        = NULL,
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
    theme(axis.text.y = element_text(size = 8.8))

  save_wb_plot(
    p3,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_italy_working_age_share.png"),
    width = 10.8,
    height = 8.4
  )
}

# ==============================================================================
# FIGURE 6: AGE 55-64 FEMALE-TO-MALE RATIO VS. 55-64 SHARE OF TOTAL POPULATION
# ==============================================================================
reg_sex55 <- latest_df %>%
  dplyr::filter(unit_level == "NUTS2_REGION") %>%
  drop_na(share_55_64_total_pct, female_to_male_ratio_55_64)

if (nrow(reg_sex55) > 0) {
  med_55_s <- median(reg_sex55$share_55_64_total_pct, na.rm = TRUE)
  med_fm_s <- median(reg_sex55$female_to_male_ratio_55_64, na.rm = TRUE)

  p4 <- ggplot(
    reg_sex55,
    aes(x = share_55_64_total_pct, y = female_to_male_ratio_55_64)
  ) +
    geom_vline(xintercept = med_55_s, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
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
      title    = "Late-Career Sex Ratio (55–64 F/M) vs. Population Aged 55–64 Share Across Italian Regions",
      subtitle = "Female-to-male ratio at ages 55–64 against share of total regional population aged 55–64 (%)",
      x        = "Population Aged 55–64 (% of Total Regional Population)",
      y        = "Female-to-Male Ratio at Ages 55–64 (F / M)",
      caption  = wb_source_caption("Eurostat / ISTAT NUTS-2 Population by Age and Sex (demo_r_pjangroup)", yr_span_reg)
    ) +
    theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

  save_wb_plot(
    p4,
    file.path(DIR_OUTPUTS, "fig_ch1_55_64_sex_ratio_vs_share.png"),
    width = 11.4,
    height = 7.4
  )
}

# ==============================================================================
# EXPORT AGE 55-64 SUMMARY TABLE (CSV + MARKDOWN)
# ==============================================================================
summary_55_64 <- latest_df %>%
  dplyr::select(
    unit_level, unit_id, unit_name, group_label, year,
    share_55_64_total_pct, share_55_64_working_pct,
    female_to_male_ratio_55_64, delta_share_55_64_10y_pp,
    delta_share_55_64_working_10y_pp
  ) %>%
  arrange(unit_level, desc(share_55_64_total_pct))

write_csv(summary_55_64, file.path(DIR_OUTPUTS, "table_ch1_age55_64_workforce.csv"))

md_lines <- c(
  "# Table 1.2: Late-Career Workforce Cohort (Ages 55–64) Across Study Units (Latest Available Year)",
  "",
  "| Level | Code | Name | Macro Group | Year | 55–64 / Total (%) | 55–64 / 15–64 (%) | F:M 55–64 | 10y Δ Total (pp) | 10y Δ Working (pp) |",
  "| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |"
)

fmt_num <- function(x, digits = 1, signed = FALSE) {
  spec <- if (signed) sprintf("%%+.%df", digits) else sprintf("%%.%df", digits)
  ifelse(is.na(x), "NA", sprintf(spec, x))
}

for (i in seq_len(nrow(summary_55_64))) {
  r <- summary_55_64[i, ]
  md_lines <- c(
    md_lines,
    sprintf(
      "| %s | `%s` | %s | %s | %d | %s | %s | %s | %s | %s |",
      r$unit_level, r$unit_id, r$unit_name, r$group_label, as.integer(r$year),
      fmt_num(r$share_55_64_total_pct, 1),
      fmt_num(r$share_55_64_working_pct, 1),
      fmt_num(r$female_to_male_ratio_55_64, 2),
      fmt_num(r$delta_share_55_64_10y_pp, 1, signed = TRUE),
      fmt_num(r$delta_share_55_64_working_10y_pp, 1, signed = TRUE)
    )
  )
}

md_lines <- c(
  md_lines,
  "",
  "Source: Marco Crapanzano's elaboration on Eurostat (`demo_r_pjangroup`, `demo_pjan`) and World Bank WDI 5-year cohort series. Missing cells reflect unavailable waves or horizons and are not interpolated."
)

writeLines(md_lines, file.path(DIR_OUTPUTS, "table_ch1_age55_64_workforce.md"))

message("SUCCESS: Rendered Chapter 1 age 55-64 ageing workforce study charts across nations and regions.")