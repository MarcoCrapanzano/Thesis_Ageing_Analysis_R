# ==============================================================================
# Chapter 2 & 4 Bridge: Deep Workforce Ageing Visualizations (600-DPI R/ragg)
# Script: 03_models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R
# Author: Marco Crapanzano
# ==============================================================================

for (pkg in c("dplyr", "readr", "tidyr")) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    install.packages(pkg, repos = "https://cloud.r-project.org")
  }
}

library(dplyr)
library(readr)
library(tidyr)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_WRANGLE <- "02_data_processed/ch2_italy_regional"
DIR_OUTPUTS <- "04_outputs/ch2_italy_regional"
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

panel <- read_csv(file.path(DIR_WRANGLE, "ch2_italy_regional_panel.csv"), show_col_types = FALSE)

MACRO_COLORS <- c(
  "North-West"      = WB_COLORS$eu_oecd,   # #002244 Deep Navy
  "North-East"      = WB_COLORS$oecd_only, # #0071BC Cerulean Blue
  "Center"          = WB_COLORS$eu_only,   # #009CA6 Teal
  "South & Islands" = WB_COLORS$italy      # #C8102E High-Contrast Crimson
)

latest_reg <- panel %>%
  filter(year >= 2021, year <= 2024) %>%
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
  filter(year == max(year)) %>%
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
  select(region_label, emp_rate_55_64_female_pct, emp_rate_55_64_male_pct) %>%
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