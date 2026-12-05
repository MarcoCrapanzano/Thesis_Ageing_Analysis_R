# ==============================================================================
# Chapter 3: Publication-Grade Visualizations (World Bank Standards via R/ragg)
# Script: 03_Models/03_ch3_eu_oecd_visualizations_1.0.0.R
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

source("03_Models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())
message("Using font family: ", FONT_FAMILY)

DIR_WRANGLE <- "02_Data_Wrangle"
DIR_OUTPUTS <- "04_Outputs/ch3_eu_oecd"
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

smoke_file <- file.path(DIR_OUTPUTS, "_style_smoke_test.png")
if (file.exists(smoke_file)) file.remove(smoke_file)

panel <- read_csv(file.path(DIR_WRANGLE, "ch3_eu_oecd_macro_panel.csv"), show_col_types = FALSE)

# Helper to extract exact observed year span for a given column within a window
get_year_span <- function(df, col_name, yr_min = 2000, yr_max = 2024) {
  yrs <- df %>%
    filter(year >= yr_min, year <= yr_max, !is.na(.data[[col_name]])) %>%
    pull(year)
  if (length(yrs) == 0) return(sprintf("%d–%d", yr_min, yr_max))
  if (min(yrs) == max(yrs)) return(as.character(min(yrs)))
  sprintf("%d–%d", min(yrs), max(yrs))
}

latest_df <- panel %>%
  filter(year >= 2020, year <= 2023) %>%
  arrange(iso3, year) %>%
  group_by(iso3) %>%
  summarise(across(everything(), ~ dplyr::last(na.omit(.x))), .groups = "drop")

# ==============================================================================
# FIGURE 1: DEMOGRAPHIC DEPENDENCY VS. SOVEREIGN DEBT (MAJOR NATIONS ONLY)
# ==============================================================================
sub_debt <- latest_df %>%
  filter(iso3 %in% MAJOR_NATIONS) %>%
  drop_na(dependency_ratio_total, debt_to_gdp_harmonized, pop_retired_65plus_pct) %>%
  mutate(
    display_group = ifelse(iso3 == "ITA", "Italy (Benchmark)", bloc_group),
    display_group = factor(
      display_group,
      levels = c("Italy (Benchmark)", "EU & OECD", "OECD Only (Non-EU)", "EU Only (Non-OECD)")
    )
  )

yr_span_p1 <- get_year_span(panel %>% filter(iso3 %in% MAJOR_NATIONS), "debt_to_gdp_harmonized", 2020, 2023)
med_dep <- median(sub_debt$dependency_ratio_total, na.rm = TRUE)
med_debt <- median(sub_debt$debt_to_gdp_harmonized, na.rm = TRUE)

p1 <- ggplot(sub_debt, aes(x = dependency_ratio_total, y = debt_to_gdp_harmonized)) +
  geom_vline(xintercept = med_dep, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  geom_hline(yintercept = med_debt, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.6) +
  annotate("text", x = med_dep + 0.35, y = 226,
           label = sprintf("Major-Nations Median Dependency (%.1f%%)", med_dep),
           family = FONT_FAMILY, size = 3.0, color = WB_COLORS$text_muted, hjust = 0) +
  annotate("text", x = 40.3, y = med_debt + 3.5,
           label = sprintf("Median Debt (%.1f%% GDP)", med_debt),
           family = FONT_FAMILY, size = 3.0, color = WB_COLORS$text_muted, hjust = 0) +
  geom_point(
    aes(fill = display_group, size = pop_retired_65plus_pct, color = display_group),
    shape = 21, stroke = 1.0, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(
      label = iso3,
      color = ifelse(iso3 == "ITA", "Italy (Benchmark)", "Other")
    ),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.2,
    box.padding = 0.45,
    point.padding = 0.35,
    min.segment.length = 0.15,
    segment.color = WB_COLORS$axis_gray,
    segment.size = 0.35,
    seed = 42,
    max.overlaps = Inf,
    show.legend = FALSE
  ) +
  scale_fill_manual(
    values = c(
      "Italy (Benchmark)"   = WB_COLORS$italy,
      "EU & OECD"           = WB_COLORS$eu_oecd,
      "OECD Only (Non-EU)"  = WB_COLORS$oecd_only,
      "EU Only (Non-OECD)"  = WB_COLORS$eu_only
    ),
    drop = TRUE
  ) +
  scale_color_manual(
    values = c(
      "Italy (Benchmark)"   = WB_COLORS$italy,
      "EU & OECD"           = "white",
      "OECD Only (Non-EU)"  = "white",
      "EU Only (Non-OECD)"  = "white",
      "Other"               = WB_COLORS$text_dark
    ),
    guide = "none"
  ) +
  scale_size_continuous(
    range = c(4.5, 11.5),
    breaks = c(12, 18, 24),
    labels = c("12% Pop. 65+", "18% Pop. 65+", "24% Pop. 65+")
  ) +
  guides(
    fill = guide_legend(override.aes = list(size = 4.5, color = "white"), order = 1),
    size = guide_legend(override.aes = list(fill = "#CBD5E1", color = WB_COLORS$axis_gray), order = 2)
  ) +
  scale_x_continuous(limits = c(40, 72.5), breaks = seq(40, 70, 5)) +
  scale_y_continuous(limits = c(20, 236), breaks = seq(25, 225, 25)) +
  labs(
    title    = "Demographic Dependency and Sovereign Debt Burden (Major EU & OECD Economies)",
    subtitle = sprintf("Total age dependency ratio vs. general government gross debt (%% GDP), latest available %s; bubble size = share aged 65+", yr_span_p1),
    x        = "Total Age Dependency Ratio (% of Working-Age Population 15–64)",
    y        = "General Government Gross Debt (% of GDP)",
    caption  = wb_source_caption(sprintf("World Bank WDI (SP.POP.DPND, SP.POP.65UP.TO.ZS, GC.DOD.TOTL.GD.ZS) and IMF WEO (GGXWDG_NGDP), %s.", yr_span_p1))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p1, file.path(DIR_OUTPUTS, "fig_ch3_dependency_vs_debt.png"), width = 11.4, height = 7.5)

# ==============================================================================
# FIGURE 2A (STANDALONE): OLD-AGE DEPENDENCY TRAJECTORY (2000–2023)
# ==============================================================================
ts_df <- panel %>% filter(year >= 2000, year <= 2023)

eu_mean_ts <- ts_df %>%
  filter(is_eu27 == TRUE) %>%
  group_by(year) %>%
  summarise(
    dependency_ratio_old_age = mean(dependency_ratio_old_age, na.rm = TRUE),
    debt_to_gdp_harmonized   = mean(debt_to_gdp_harmonized, na.rm = TRUE),
    .groups = "drop"
  ) %>%
  mutate(iso3 = "EU27", series_label = "EU-27 Average")

peer_map <- c(
  "ITA"  = "Italy",
  "JPN"  = "Japan",
  "DEU"  = "Germany",
  "FRA"  = "France",
  "USA"  = "United States",
  "EU27" = "EU-27 Average"
)

traj_df <- ts_df %>%
  filter(iso3 %in% c("ITA", "JPN", "DEU", "FRA", "USA")) %>%
  select(iso3, year, dependency_ratio_old_age, debt_to_gdp_harmonized) %>%
  mutate(series_label = peer_map[iso3]) %>%
  bind_rows(eu_mean_ts) %>%
  mutate(
    series_label = factor(series_label, levels = c("Italy", "Japan", "Germany", "France", "United States", "EU-27 Average")),
    line_size    = ifelse(iso3 == "ITA", 1.35, ifelse(iso3 == "EU27", 0.95, 0.85))
  )

end_labels_dep <- traj_df %>%
  drop_na(dependency_ratio_old_age) %>%
  group_by(iso3) %>%
  filter(year == max(year)) %>%
  ungroup()

p2a <- ggplot(traj_df, aes(x = year, y = dependency_ratio_old_age, color = series_label, linetype = series_label)) +
  geom_line(aes(linewidth = line_size)) +
  ggrepel::geom_text_repel(
    data = end_labels_dep,
    aes(label = iso3),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.1,
    nudge_x = 0.65,
    direction = "y",
    hjust = 0,
    segment.size = 0.3,
    segment.color = WB_COLORS$axis_gray,
    seed = 42,
    show.legend = FALSE
  ) +
  scale_linewidth_identity() +
  scale_color_manual(values = c(
    "Italy"         = WB_COLORS$ITA,
    "Japan"         = WB_COLORS$JPN,
    "Germany"       = WB_COLORS$DEU,
    "France"        = WB_COLORS$FRA,
    "United States" = WB_COLORS$USA,
    "EU-27 Average" = WB_COLORS$EU27
  )) +
  scale_linetype_manual(values = c(
    "Italy"         = "solid",
    "Japan"         = "solid",
    "Germany"       = "solid",
    "France"        = "dashed",
    "United States" = "dashed",
    "EU-27 Average" = "dotted"
  )) +
  scale_x_continuous(limits = c(2000, 2024.8), breaks = seq(2000, 2020, 5)) +
  labs(
    title    = "Old-Age Dependency Trajectory: Italy vs. G7 Peers & EU-27 Average (2000–2023)",
    subtitle = "Ratio of population aged 65 and older to working-age population aged 15–64 (%)",
    x        = "Calendar Year",
    y        = "Old-Age Dependency Ratio (% Pop. 65+ / Working-Age 15–64)",
    caption  = wb_source_caption("World Bank World Development Indicators (SP.POP.DPND.OL), 2000–2023.")
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p2a, file.path(DIR_OUTPUTS, "fig_ch3_old_age_dependency_trajectory.png"), width = 11.2, height = 6.8)

# ==============================================================================
# FIGURE 2B (STANDALONE): SOVEREIGN DEBT-TO-GDP TRAJECTORY (2000–2023)
# ==============================================================================
end_labels_debt <- traj_df %>%
  drop_na(debt_to_gdp_harmonized) %>%
  group_by(iso3) %>%
  filter(year == max(year)) %>%
  ungroup()

p2b <- ggplot(traj_df, aes(x = year, y = debt_to_gdp_harmonized, color = series_label, linetype = series_label)) +
  geom_line(aes(linewidth = line_size)) +
  ggrepel::geom_text_repel(
    data = end_labels_debt,
    aes(label = iso3),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.1,
    nudge_x = 0.65,
    direction = "y",
    hjust = 0,
    segment.size = 0.3,
    segment.color = WB_COLORS$axis_gray,
    seed = 42,
    show.legend = FALSE
  ) +
  scale_linewidth_identity() +
  scale_color_manual(values = c(
    "Italy"         = WB_COLORS$ITA,
    "Japan"         = WB_COLORS$JPN,
    "Germany"       = WB_COLORS$DEU,
    "France"        = WB_COLORS$FRA,
    "United States" = WB_COLORS$USA,
    "EU-27 Average" = WB_COLORS$EU27
  )) +
  scale_linetype_manual(values = c(
    "Italy"         = "solid",
    "Japan"         = "solid",
    "Germany"       = "solid",
    "France"        = "dashed",
    "United States" = "dashed",
    "EU-27 Average" = "dotted"
  )) +
  scale_x_continuous(limits = c(2000, 2024.8), breaks = seq(2000, 2020, 5)) +
  labs(
    title    = "Sovereign Debt-to-GDP Trajectory: Italy vs. G7 Peers & EU-27 Average (2000–2023)",
    subtitle = "General government gross debt as a percentage of Gross Domestic Product (%)",
    x        = "Calendar Year",
    y        = "General Government Gross Debt (% of GDP)",
    caption  = wb_source_caption("IMF World Economic Outlook (GGXWDG_NGDP) and World Bank WDI (GC.DOD.TOTL.GD.ZS), 2000–2023.")
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p2b, file.path(DIR_OUTPUTS, "fig_ch3_sovereign_debt_trajectory.png"), width = 11.2, height = 6.8)

# ==============================================================================
# FIGURE 3: DUMBBELL CHART (LONGEVITY VS. HALE MORBIDITY GAP — ALL 43 NATIONS)
# ==============================================================================
yr_span_hale <- get_year_span(panel, "healthy_life_expectancy_hale", 2020, 2023)
yr_span_le   <- get_year_span(panel, "life_expectancy_birth", 2020, 2023)

hale_df <- latest_df %>%
  drop_na(life_expectancy_birth, healthy_life_expectancy_hale) %>%
  arrange(life_expectancy_birth) %>%
  mutate(
    row_label = paste0(country_name, " (", iso3, ")"),
    row_label = factor(row_label, levels = row_label),
    is_ita    = (iso3 == "ITA"),
    gap_label = sprintf("+%.1fy", years_lived_with_morbidity_proxy)
  )

hale_points <- hale_df %>%
  select(row_label, is_ita, healthy_life_expectancy_hale, life_expectancy_birth) %>%
  pivot_longer(
    cols = c(healthy_life_expectancy_hale, life_expectancy_birth),
    names_to = "metric",
    values_to = "years"
  ) %>%
  mutate(
    metric_label = ifelse(
      metric == "healthy_life_expectancy_hale",
      "Healthy Life Expectancy at Birth (HALE)",
      "Total Life Expectancy at Birth (LE)"
    )
  )

p3 <- ggplot(hale_df) +
  geom_segment(
    aes(
      x = healthy_life_expectancy_hale, xend = life_expectancy_birth,
      y = row_label, yend = row_label,
      color = is_ita, linewidth = is_ita
    ),
    show.legend = FALSE
  ) +
  scale_color_manual(values = c("FALSE" = WB_COLORS$ref_line, "TRUE" = WB_COLORS$italy)) +
  scale_linewidth_manual(values = c("FALSE" = 0.65, "TRUE" = 1.45)) +
  geom_point(
    data = hale_points,
    aes(x = years, y = row_label, fill = metric_label),
    shape = 21, color = "white", size = 3.1, stroke = 0.5
  ) +
  geom_text(
    aes(
      x = life_expectancy_birth + 0.35,
      y = row_label,
      label = gap_label,
      fontface = ifelse(is_ita, "bold", "plain")
    ),
    family = FONT_FAMILY,
    size = 2.75,
    color = ifelse(hale_df$is_ita, WB_COLORS$italy, WB_COLORS$text_muted),
    hjust = 0
  ) +
  scale_fill_manual(values = c(
    "Healthy Life Expectancy at Birth (HALE)" = WB_COLORS$oecd_only,
    "Total Life Expectancy at Birth (LE)"     = WB_COLORS$eu_oecd
  )) +
  scale_x_continuous(limits = c(61, 87.5), breaks = seq(65, 85, 5)) +
  labs(
    title    = "Longevity vs. Years Lived in Suboptimal Health Across EU-27 & OECD",
    subtitle = sprintf("Gap between Total Life Expectancy (LE, %s) and Healthy Life Expectancy (HALE, %s) at birth; all 43 economies annotated", yr_span_le, yr_span_hale),
    x        = "Years at Birth",
    y        = NULL,
    caption  = wb_source_caption(sprintf("WHO Global Health Observatory (WHOSIS_000002, %s) and World Bank WDI (SP.DYN.LE00.IN, %s).", yr_span_hale, yr_span_le))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x") +
  theme(
    axis.text.y = element_text(
      size = 8.4,
      face = ifelse(levels(hale_df$row_label) == "Italy (ITA)", "bold", "plain"),
      color = ifelse(levels(hale_df$row_label) == "Italy (ITA)", WB_COLORS$italy, WB_COLORS$text_dark)
    )
  )

save_wb_plot(p3, file.path(DIR_OUTPUTS, "fig_ch3_le_vs_hale_gap.png"), width = 10.6, height = 13.2)

# ==============================================================================
# FIGURE 4: HEALTHY LIFE SHARE VS. PREMATURE NCD MORTALITY (MAJOR NATIONS)
# ==============================================================================
yr_span_ncd <- get_year_span(panel %>% filter(iso3 %in% MAJOR_NATIONS), "chronic_ncd_mortality_30_70_pct", 2020, 2023)

sub_health <- latest_df %>%
  filter(iso3 %in% MAJOR_NATIONS) %>%
  drop_na(healthy_life_share_pct, chronic_ncd_mortality_30_70_pct) %>%
  mutate(
    display_group = ifelse(iso3 == "ITA", "Italy (Benchmark)", bloc_group),
    display_group = factor(
      display_group,
      levels = c("Italy (Benchmark)", "EU & OECD", "OECD Only (Non-EU)", "EU Only (Non-OECD)")
    )
  )

p4 <- ggplot(sub_health, aes(x = chronic_ncd_mortality_30_70_pct, y = healthy_life_share_pct)) +
  geom_point(
    aes(fill = display_group, size = ifelse(iso3 == "ITA", 5.2, 3.8)),
    shape = 21, color = "white", stroke = 0.8, alpha = 0.92
  ) +
  ggrepel::geom_text_repel(
    aes(
      label = iso3,
      color = ifelse(iso3 == "ITA", "Italy (Benchmark)", "Other")
    ),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.1,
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
      "Italy (Benchmark)"   = WB_COLORS$italy,
      "EU & OECD"           = WB_COLORS$eu_oecd,
      "OECD Only (Non-EU)"  = WB_COLORS$oecd_only,
      "EU Only (Non-OECD)"  = WB_COLORS$eu_only
    ),
    drop = TRUE
  ) +
  scale_color_manual(
    values = c(
      "Italy (Benchmark)" = WB_COLORS$italy,
      "Other"             = WB_COLORS$text_dark
    ),
    guide = "none"
  ) +
  labs(
    title    = "Working-Age Chronic Disease Burden and Healthy Longevity Share (Major Economies)",
    subtitle = sprintf("Premature mortality from cardiovascular, cancer, diabetes, or CRD (ages 30–70, %s) vs. HALE share of LE (%s)", yr_span_ncd, yr_span_hale),
    x        = "Premature Chronic NCD Mortality Rate, Ages 30–70 (%)",
    y        = "Healthy Life Expectancy Share (% of Total Life Expectancy)",
    caption  = wb_source_caption(sprintf("World Bank WDI (SH.DYN.NCOM.ZS, %s; SP.DYN.LE00.IN, %s) and WHO GHO (WHOSIS_000002, %s).", yr_span_ncd, yr_span_le, yr_span_hale))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p4, file.path(DIR_OUTPUTS, "fig_ch3_ncd_vs_healthy_share.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 5 Chapter 3 figures via R/ragg with explicit source years.")