# ==============================================================================
# Chapter 2 & 4 Bridge: Deep Workforce Ageing Visualizations (600-DPI R/ragg)
# Script: 03_models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R
# Author: Marco Crapanzano
# ==============================================================================

required_pkgs <- c("dplyr", "readr", "tidyr")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(tidyr)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch2_italy_regional"
DIR_OUTPUTS <- "04_outputs/ch2_italy_regional"
panel_path  <- file.path(DIR_WRANGLE, "ch2_italy_regional_panel.csv")
stopifnot("Chapter 2 regional panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)

MACRO_COLORS <- c(
  "North-West"      = WB_COLORS$eu_oecd,   # #002244 Deep Navy
  "North-East"      = WB_COLORS$oecd_only, # #0071BC Cerulean Blue
  "Center"          = WB_COLORS$eu_only,   # #009CA6 Teal
  "South & Islands" = WB_COLORS$italy      # #C8102E High-Contrast Crimson
)

latest_reg <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024) %>%
  arrange(istat_code, year) %>%
  group_by(istat_code) %>%
  summarise(across(everything(), ~ dplyr::last(na.omit(.x))), .groups = "drop")

# ==============================================================================
# FIGURE W1: MATURE WORKFORCE SHARE (55+) TRAJECTORY BY MACRO-AREA
# ==============================================================================
yr_span_mw <- wb_year_span(panel, "mature_workforce_share_55plus_pct", 2002, 2024)

mw_ts <- panel %>%
  drop_na(mature_workforce_share_55plus_pct) %>%
  group_by(macro_area, year) %>%
  summarise(mean_mw = mean(mature_workforce_share_55plus_pct, na.rm = TRUE), .groups = "drop") %>%
  mutate(macro_area = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")))

end_mw <- mw_ts %>%
  group_by(macro_area) %>%
  dplyr::filter(year == max(year)) %>%
  ungroup()

pw1 <- ggplot(mw_ts, aes(x = year, y = mean_mw, color = macro_area, linetype = macro_area)) +
  geom_line(linewidth = 1.15) +
  ggrepel::geom_text_repel(
    data = end_mw,
    aes(label = sprintf("%s (%.1f%%)", macro_area, mean_mw)),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.0,
    nudge_x = 0.45,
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
  scale_x_continuous(limits = c(2002, 2028.5), breaks = seq(2002, 2022, 4)) +
  labs(
    title    = sprintf("The Greying of Italy's Labor Force: Workers Aged 55+ Share (%s)", yr_span_mw),
    subtitle = "Active labor force aged 55 and older as a percentage of total regional labor force (15+)",
    x        = "Calendar Year",
    y        = "Mature Workforce Share (% of Total Labor Force 15+)",
    caption  = wb_source_caption("ISTAT and Eurostat Regional Labour Force Survey (lfst_r_lfp2act)", yr_span_mw)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(pw1, file.path(DIR_OUTPUTS, "fig_ch2_italy_mature_workforce_trajectory.png"), width = 11.4, height = 6.8)

# ==============================================================================
# FIGURE W2: REGIONAL WORKFORCE REPLACEMENT RATIO (15–24 PER 100 AGED 55–64)
# ==============================================================================
yr_span_rep <- wb_year_span(panel, "workforce_replacement_ratio", 2021, 2024)

rep_df <- latest_reg %>%
  drop_na(workforce_replacement_ratio) %>%
  arrange(workforce_replacement_ratio) %>%
  mutate(
    region_label = factor(region_name, levels = region_name),
    macro_area   = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")),
    val_label    = sprintf("%.1f", workforce_replacement_ratio)
  )

pw2 <- ggplot(rep_df, aes(x = workforce_replacement_ratio, y = region_label, fill = macro_area)) +
  geom_vline(xintercept = 100, linetype = "dashed", color = WB_COLORS$italy, linewidth = 0.7) +
  annotate(
    "text",
    x = 98,
    y = 2.2,
    label = "1:1 Generational Parity (100)",
    family = FONT_FAMILY,
    fontface = "bold",
    size = 2.9,
    color = WB_COLORS$italy,
    hjust = 1
  ) +
  geom_col(width = 0.68, alpha = 0.92) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY,
    size = 2.9,
    fontface = "bold",
    color = WB_COLORS$text_dark,
    hjust = -0.2
  ) +
  scale_fill_manual(values = MACRO_COLORS) +
  scale_x_continuous(limits = c(0, 112), breaks = seq(0, 100, 20)) +
  labs(
    title    = "Generational Workforce Replacement Deficit Across Italy's 20 Regions",
    subtitle = sprintf("Youth labor-force entrants (15–24) per 100 pre-retirement workers (55–64), latest available (%s)", yr_span_rep),
    x        = "Workforce Replacement Ratio (Active Labor Force 15–24 per 100 Aged 55–64)",
    y        = NULL,
    caption  = wb_source_caption("ISTAT and Eurostat Regional Labour Force Survey (lfst_r_lfp2act)", yr_span_rep)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(pw2, file.path(DIR_OUTPUTS, "fig_ch2_italy_workforce_replacement_ratio.png"), width = 10.8, height = 8.4)

# ==============================================================================
# FIGURE W3: GENDER GAP IN OLDER-WORKER EMPLOYMENT (55–64) ACROSS 20 REGIONS
# ==============================================================================
yr_span_gen <- wb_year_span(panel, "emp_rate_55_64_female_pct", 2021, 2024)

gen_df <- latest_reg %>%
  drop_na(emp_rate_55_64_male_pct, emp_rate_55_64_female_pct) %>%
  arrange(emp_rate_55_64_female_pct) %>%
  mutate(
    region_label = factor(region_name, levels = region_name),
    gap_label    = sprintf("+%.1f pp", older_worker_gender_gap_pct)
  )

gen_points <- gen_df %>%
  dplyr::select(region_label, emp_rate_55_64_female_pct, emp_rate_55_64_male_pct) %>%
  pivot_longer(
    cols = c(emp_rate_55_64_female_pct, emp_rate_55_64_male_pct),
    names_to = "sex",
    values_to = "emp_rate"
  ) %>%
  mutate(
    sex_label = ifelse(
      sex == "emp_rate_55_64_female_pct",
      "Female Employment Rate (55–64)",
      "Male Employment Rate (55–64)"
    )
  )

pw3 <- ggplot(gen_df) +
  geom_segment(
    aes(x = emp_rate_55_64_female_pct, xend = emp_rate_55_64_male_pct, y = region_label, yend = region_label),
    color = WB_COLORS$ref_line,
    linewidth = 0.8
  ) +
  geom_point(
    data = gen_points,
    aes(x = emp_rate, y = region_label, fill = sex_label),
    shape = 21,
    color = "white",
    size = 3.3,
    stroke = 0.55
  ) +
  geom_text(
    aes(x = emp_rate_55_64_male_pct + 0.8, y = region_label, label = gap_label),
    family = FONT_FAMILY,
    size = 2.8,
    fontface = "bold",
    color = WB_COLORS$text_muted,
    hjust = 0
  ) +
  scale_fill_manual(values = c(
    "Female Employment Rate (55–64)" = WB_COLORS$italy,
    "Male Employment Rate (55–64)"   = WB_COLORS$eu_oecd
  )) +
  scale_x_continuous(limits = c(25, 82), breaks = seq(30, 75, 10)) +
  labs(
    title    = "The Senior Female Employment Reservoir Across Italian Regions (Ages 55–64)",
    subtitle = sprintf("Female vs. Male employment rate among older workers aged 55–64 (%s), ranked by female employment", yr_span_gen),
    x        = "Employment Rate, Ages 55–64 (%)",
    y        = NULL,
    caption  = wb_source_caption("ISTAT and Eurostat Regional Labour Force Survey (lfst_r_lfe2emprt)", yr_span_gen)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  scale_y_discrete()

save_wb_plot(pw3, file.path(DIR_OUTPUTS, "fig_ch2_italy_older_worker_gender_gap.png"), width = 10.8, height = 8.4)

# ==============================================================================
# FIGURE W4: MATURE WORKFORCE SHARE VS. ADULT LIFELONG LEARNING (25–64)
# ==============================================================================
yr_span_trng <- wb_year_span(panel, "lifelong_learning_25_64_pct", 2021, 2024)

sub_trng <- latest_reg %>%
  drop_na(mature_workforce_share_55plus_pct, lifelong_learning_25_64_pct) %>%
  mutate(macro_area = factor(macro_area, levels = c("North-West", "North-East", "Center", "South & Islands")))

med_mw   <- median(sub_trng$mature_workforce_share_55plus_pct, na.rm = TRUE)
med_trng <- median(sub_trng$lifelong_learning_25_64_pct, na.rm = TRUE)

pw4 <- ggplot(sub_trng, aes(x = mature_workforce_share_55plus_pct, y = lifelong_learning_25_64_pct)) +
  geom_vline(xintercept = med_mw, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  geom_hline(yintercept = med_trng, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  geom_point(
    aes(fill = macro_area),
    shape = 21,
    color = "white",
    size = 4.6,
    stroke = 0.9,
    alpha = 0.92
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
    title    = "Workforce Ageing vs. Adult Upskilling Capacity Across Italian Regions",
    subtitle = sprintf("Mature workforce share aged 55+ (%s) vs. adult education & training participation aged 25–64 (%s)", yr_span_mw, yr_span_trng),
    x        = "Mature Workforce Share (% of Active Labor Force Aged 55+)",
    y        = "Adult Participation in Education & Training, Ages 25–64 (%)",
    caption  = wb_source_caption(sprintf("ISTAT and Eurostat Regional LFS & Education Statistics (lfst_r_lfp2act [%s], trng_lfse_04 [%s])", yr_span_mw, yr_span_trng))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(pw4, file.path(DIR_OUTPUTS, "fig_ch2_italy_upskilling_vs_mature_workforce.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 4 deep workforce-ageing 600-DPI figures via R/ragg.")
```[cite: 26]

#### 2. `03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R`

```r
# ==============================================================================
# Chapter 2: Publication-Grade Regional Visualizations (World Bank Standards)
# Script: 03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R
# Author: Marco Crapanzano
# ==============================================================================

required_pkgs <- c("dplyr", "readr", "tidyr")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(tidyr)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch2_italy_regional"
DIR_OUTPUTS <- "04_outputs/ch2_italy_regional"
panel_path  <- file.path(DIR_WRANGLE, "ch2_italy_regional_panel.csv")
stopifnot("Chapter 2 regional panel CSV not found." = file.exists(panel_path))
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(panel_path, show_col_types = FALSE)

# Macro-area palette aligned with World Bank DECDG colorblind-safe colors
MACRO_COLORS <- c(
  "North-West"      = WB_COLORS$eu_oecd,   # #002244 Deep Navy
  "North-East"      = WB_COLORS$oecd_only, # #0071BC Cerulean Blue
  "Center"          = WB_COLORS$eu_only,   # #009CA6 Teal
  "South & Islands" = WB_COLORS$italy      # #C8102E High-Contrast Crimson
)

latest_reg <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024) %>%
  arrange(istat_code, year) %>%
  group_by(istat_code) %>%
  summarise(across(everything(), ~ dplyr::last(na.omit(.x))), .groups = "drop")

# ==============================================================================
# FIGURE 2.1: RANKED OLD-AGE INDEX SHIFT ACROSS ITALY'S 20 REGIONS (2002 VS LATEST)
# ==============================================================================
yr_span_idx  <- wb_year_span(panel, "old_age_index", 2002, 2024)
yr_start_idx <- min(panel$year[!is.na(panel$old_age_index)])
yr_end_idx   <- max(panel$year[!is.na(panel$old_age_index)])

idx_shift <- panel %>%
  dplyr::filter(year %in% c(yr_start_idx, yr_end_idx)) %>%
  dplyr::select(istat_code, region_name, macro_area, year, old_age_index) %>%
  pivot_wider(names_from = year, values_from = old_age_index, names_prefix = "yr_") %>%
  rename(val_start = paste0("yr_", yr_start_idx), val_end = paste0("yr_", yr_end_idx)) %>%
  drop_na(val_start, val_end) %>%
  arrange(val_end) %>%
  mutate(
    region_label = factor(region_name, levels = region_name),
    delta_label  = sprintf("+%.0f", val_end - val_start)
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
  summarise(across(everything(), ~ dplyr::last(na.omit(.x))), .groups = "drop") %>%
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
```[cite: 27]

Are there any other scripts or files you'd like to review before compiling your thesis?