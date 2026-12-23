# ==============================================================================
# Chapter 2: Publication-Grade Regional Visualizations (World Bank Standards)
# Script: 03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R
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

DIR_WRANGLE <- "02_data_processed/ch2_italy_regional"
DIR_OUTPUTS <- "04_outputs/ch2_italy_regional"
panel_path  <- file.path(DIR_WRANGLE, "ch2_italy_regional_panel.csv")
stopifnot("Chapter 2 regional panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)
stopifnot("Chapter 2 regional panel CSV is empty." = nrow(panel) > 0)

# Macro-area palette aligned with World Bank DECDG colorblind-safe colors
MACRO_COLORS <- c(
  "North-West"      = WB_COLORS$eu_oecd,   # #002244 Deep Navy
  "North-East"      = WB_COLORS$oecd_only, # #0071BC Cerulean Blue
  "Center"          = WB_COLORS$eu_only,   # #009CA6 Teal
  "South & Islands" = WB_COLORS$italy      # #C8102E High-Contrast Crimson
)

last_non_na <- function(x) {
  vals <- x[!is.na(x)]
  if (length(vals) == 0) return(x[NA_integer_])
  vals[length(vals)]
}

latest_reg <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024) %>%
  arrange(istat_code, year) %>%
  group_by(istat_code) %>%
  summarise(
    region_name            = last_non_na(region_name),
    macro_area             = last_non_na(macro_area),
    old_age_dependency_pct = last_non_na(old_age_dependency_pct),
    emp_rate_55_64_pct     = last_non_na(emp_rate_55_64_pct),
    regional_gdp_pc_pps    = last_non_na(regional_gdp_pc_pps),
    pop_65plus_share_pct   = last_non_na(pop_65plus_share_pct),
    hospital_beds_per_100k = last_non_na(hospital_beds_per_100k),
    .groups = "drop"
  )

# ==============================================================================
# FIGURE 2.1: RANKED OLD-AGE INDEX SHIFT ACROSS ITALY'S 20 REGIONS (2002 VS LATEST)
# ==============================================================================
yr_span_idx  <- wb_year_span(panel, "old_age_index", 2002, 2024)
valid_idx_yr <- panel$year[!is.na(panel$old_age_index)]
stopifnot("No non-missing old_age_index observations in Chapter 2 panel." = length(valid_idx_yr) > 0)
yr_start_idx <- min(valid_idx_yr)
yr_end_idx   <- max(valid_idx_yr)

idx_shift <- panel %>%
  dplyr::filter(year %in% c(yr_start_idx, yr_end_idx)) %>%
  dplyr::select(istat_code, region_name, macro_area, year, old_age_index) %>%
  pivot_wider(names_from = year, values_from = old_age_index, names_prefix = "yr_") %>%
  rename(val_start = all_of(paste0("yr_", yr_start_idx)), val_end = all_of(paste0("yr_", yr_end_idx))) %>%
  drop_na(val_start, val_end) %>%
  arrange(val_end) %>%
  mutate(
    region_label = factor(region_name, levels = region_name),
    delta_label  = sprintf("%+.0f", val_end - val_start)
  )

idx_points <- idx_shift %>%
  dplyr::select(region_label, val_start, val_end) %>%
  pivot_longer(cols = c(val_start, val_end), names_to = "period", values_to = "index_val") %>%
  mutate(
    period_label = ifelse(
      period == "val_start",
      sprintf("Baseline (%d)", yr_start_idx),
      sprintf("Latest (%d)", yr_end_idx)
    )
  )

p2_1 <- ggplot(idx_shift) +
  geom_segment(
    aes(x = val_start, xend = val_end, y = region_label, yend = region_label),
    color = WB_COLORS$ref_line, linewidth = 0.85
  ) +
  geom_point(
    data = idx_points,
    aes(x = index_val, y = region_label, fill = period_label),
    shape = 21, color = "white", size = 3.4, stroke = 0.6
  ) +
  geom_text(
    aes(x = val_end + 4.5, y = region_label, label = delta_label),
    family = FONT_FAMILY, size = 2.9, fontface = "bold", color = WB_COLORS$text_muted, hjust = 0
  ) +
  scale_fill_manual(values = setNames(
    c(WB_COLORS$oecd_only, WB_COLORS$italy),
    c(sprintf("Baseline (%d)", yr_start_idx), sprintf("Latest (%d)", yr_end_idx))
  )) +
  scale_x_continuous(limits = c(65, 305), breaks = seq(75, 275, 25)) +
  labs(
    title    = "Demographic Ageing Acceleration Across Italy's 20 Regions",
    subtitle = sprintf("Regional Old-Age Index (population aged 65+ per 100 youth aged 0–14), %d vs. %d", yr_start_idx, yr_end_idx),
    x        = "Old-Age Index (Pop. 65+ / Pop. 0–14 × 100)",
    y        = NULL,
    caption  = wb_source_caption("ISTAT and Eurostat Regional Demographic Statistics (demo_r_pjanind2)", yr_span_idx)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x")

save_wb_plot(p2_1, file.path(DIR_OUTPUTS, "fig_ch2_italy_regional_old_age_index.png"), width = 10.8, height = 8.4)

# ==============================================================================
# FIGURE 2.2: OLD-AGE DEPENDENCY VS. OLDER-WORKER EMPLOYMENT (55–64)
# ==============================================================================
yr_span_emp <- wb_year_span(panel, "emp_rate_55_64_pct", 2021, 2024)
yr_span_gdp <- wb_year_span(panel, "regional_gdp_pc_pps", 2020, 2024)

sub_emp <- latest_reg %>%
  drop_na(old_age_dependency_pct, emp_rate_55_64_pct, regional_gdp_pc_pps) %>%
  mutate(macro_area = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")))

med_reg_dep <- median(sub_emp$old_age_dependency_pct, na.rm = TRUE)
med_reg_emp <- median(sub_emp$emp_rate_55_64_pct, na.rm = TRUE)

p2_2 <- ggplot(sub_emp, aes(x = old_age_dependency_pct, y = emp_rate_55_64_pct)) +
  geom_vline(xintercept = med_reg_dep, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  geom_hline(yintercept = med_reg_emp, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  geom_point(
    aes(fill = macro_area, size = regional_gdp_pc_pps / 1000),
    shape = 21, color = "white", stroke = 0.9, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(label = region_name),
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
  scale_fill_manual(values = MACRO_COLORS) +
  scale_size_continuous(
    range = c(4.5, 11.0),
    breaks = c(22, 30, 38),
    labels = c("22k PPS", "30k PPS", "38k PPS")
  ) +
  guides(
    fill = guide_legend(override.aes = list(size = 4.5, color = "white"), order = 1),
    size = guide_legend(override.aes = list(fill = "#CBD5E1", color = WB_COLORS$axis_gray), order = 2)
  ) +
  labs(
    title    = "Regional Ageing Pressure and Older-Worker Employment Across Italy (55–64)",
    subtitle = sprintf("Old-age dependency ratio vs. employment rate aged 55–64 (%s); bubble size = regional GDP per capita (PPS, %s)", yr_span_emp, yr_span_gdp),
    x        = "Regional Old-Age Dependency Ratio (% Pop. 65+ / Working-Age 15–64)",
    y        = "Older-Worker Employment Rate, Ages 55–64 (%)",
    caption  = wb_source_caption(sprintf("ISTAT and Eurostat Regional Statistics (demo_r_pjanind2, lfst_r_lfe2emprt [%s], nama_10r_2gdp [%s])", yr_span_emp, yr_span_gdp))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p2_2, file.path(DIR_OUTPUTS, "fig_ch2_italy_regional_emp_vs_dependency.png"), width = 11.4, height = 7.4)

# ==============================================================================
# FIGURE 2.3: MACRO-AREA OLD-AGE DEPENDENCY TRAJECTORY (2002–2024)
# ==============================================================================
macro_ts <- panel %>%
  drop_na(old_age_dependency_pct) %>%
  group_by(macro_area, year) %>%
  summarise(mean_dep = mean(old_age_dependency_pct, na.rm = TRUE), .groups = "drop") %>%
  mutate(macro_area = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")))

yr_span_macro <- wb_year_span(panel, "old_age_dependency_pct", 2002, 2024)

end_macro <- macro_ts %>%
  group_by(macro_area) %>%
  dplyr::filter(year == max(year)) %>%
  ungroup()

p2_3 <- ggplot(macro_ts, aes(x = year, y = mean_dep, color = macro_area, linetype = macro_area)) +
  geom_line(linewidth = 1.15) +
  ggrepel::geom_text_repel(
    data = end_macro,
    aes(label = macro_area),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.1,
    nudge_x = 0.55,
    direction = "y",
    hjust = 0,
    segment.size = 0.3,
    segment.color = WB_COLORS$axis_gray,
    seed = 42,
    show.legend = FALSE
  ) +
  scale_color_manual(values = MACRO_COLORS) +
  scale_linetype_manual(values = c(
    "North-West"      = "solid",
    "North-East"      = "dashed",
    "Center"          = "solid",
    "South & Islands" = "solid"
  )) +
  scale_x_continuous(limits = c(2002, 2026.5), breaks = seq(2002, 2022, 4)) +
  labs(
    title    = sprintf("North–South Demographic Convergence: Old-Age Dependency by Macro-Area (%s)", yr_span_macro),
    subtitle = "Unweighted regional mean of population aged 65+ relative to working-age population 15–64 (%)",
    x        = "Calendar Year",
    y        = "Old-Age Dependency Ratio (% Pop. 65+ / Working-Age 15–64)",
    caption  = wb_source_caption("ISTAT and Eurostat Regional Demographic Statistics (demo_r_pjanind2)", yr_span_macro)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p2_3, file.path(DIR_OUTPUTS, "fig_ch2_italy_macro_area_trajectories.png"), width = 11.2, height = 6.8)

# ==============================================================================
# FIGURE 2.4: HOSPITAL BED CAPACITY VS. POPULATION 65+ SHARE (20 REGIONS)
# ==============================================================================
yr_span_beds <- wb_year_span(panel, "hospital_beds_per_100k", 2019, 2024)
yr_span_p65  <- wb_year_span(panel, "pop_65plus_share_pct", 2020, 2024)

latest_beds <- panel %>%
  dplyr::filter(year >= 2019, year <= 2024) %>%
  arrange(istat_code, year) %>%
  group_by(istat_code) %>%
  summarise(
    region_name            = last_non_na(region_name),
    macro_area             = last_non_na(macro_area),
    pop_65plus_share_pct   = last_non_na(pop_65plus_share_pct),
    hospital_beds_per_100k = last_non_na(hospital_beds_per_100k),
    .groups = "drop"
  ) %>%
  drop_na(pop_65plus_share_pct, hospital_beds_per_100k) %>%
  mutate(macro_area = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")))

p2_4 <- ggplot(latest_beds, aes(x = pop_65plus_share_pct, y = hospital_beds_per_100k)) +
  geom_smooth(method = "lm", se = FALSE, color = WB_COLORS$ref_line, linetype = "dashed", linewidth = 0.7) +
  geom_point(
    aes(fill = macro_area),
    shape = 21, color = "white", size = 4.6, stroke = 0.9, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(label = region_name),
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
  scale_fill_manual(values = MACRO_COLORS) +
  labs(
    title    = "Regional Healthcare Infrastructure Capacity vs. Elderly Population Share",
    subtitle = sprintf("Available hospital beds per 100,000 inhabitants (%s) vs. population share aged 65+ (%s)", yr_span_beds, yr_span_p65),
    x        = "Regional Population Aged 65 and Over (% of Total Population)",
    y        = "Available Hospital Beds per 100,000 Inhabitants",
    caption  = wb_source_caption(sprintf("ISTAT, Ministry of Health, and Eurostat Regional Health Statistics (hlth_rs_bdsrg [%s], demo_r_pjanind2 [%s])", yr_span_beds, yr_span_p65))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p2_4, file.path(DIR_OUTPUTS, "fig_ch2_italy_hospital_beds_vs_ageing.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 4 Chapter 2 regional figures at 600 DPI via R/ragg.")