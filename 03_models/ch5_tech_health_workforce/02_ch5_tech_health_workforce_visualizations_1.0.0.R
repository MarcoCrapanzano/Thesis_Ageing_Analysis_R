# ==============================================================================
# Chapter 5: Technological & Healthcare Workforce Visualizations (600-DPI R/ragg)
# Script: 03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R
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

# Exact 3-tier benchmark palette matching reference figure + EU-27 Average reference
GROUP_COLORS <- c(
  "Italy (Benchmark)"  = WB_COLORS$italy,
  "EU & OECD"          = WB_COLORS$eu_oecd,
  "OECD Only (Non-EU)" = WB_COLORS$oecd_only,
  "EU-27 Average"      = "#64748B"
)

panel <- panel %>%
  mutate(
    bench_group = case_when(
      iso3_code == "ITA"  ~ "Italy (Benchmark)",
      iso3_code == "EU27" ~ "EU-27 Average",
      iso3_code %in% c("USA", "JPN", "NOR", "CHE", "GBR") ~ "OECD Only (Non-EU)",
      TRUE ~ "EU & OECD"
    ),
    bench_group = factor(
      bench_group,
      levels = c("Italy (Benchmark)", "EU & OECD", "OECD Only (Non-EU)", "EU-27 Average")
    )
  )

FOCUS_6_CODES <- c("ITA", "DEU", "USA", "JPN", "FRA", "EU27")

# Apply DigComp 2.0 break filter when present so pre-2021 legacy observations
# are not silently mixed into post-2021 digital-skills comparisons.
panel_dig <- if ("dig_skills_series_break" %in% names(panel)) {
  panel %>% dplyr::filter(dig_skills_series_break == "post_2021_digcomp_2_0")
} else {
  warning("Column 'dig_skills_series_break' not found; using 2021–2024 filter only.", call. = FALSE)
  panel %>% dplyr::filter(year >= 2021, year <= 2024)
}

# Log provenance counts for Focus-6 healthcare indicators
src_cols_present <- intersect(
  c("nurses_per_100k_source", "doctors_per_100k_source", "fertility_rate_tfr_source"),
  names(panel)
)
if (length(src_cols_present) > 0) {
  message("INFO: Focus-6 provenance counts:")
  for (sc in src_cols_present) {
    tbl <- table(panel[[sc]][panel$iso3_code %in% FOCUS_6_CODES], useNA = "ifany")
    message("  ", sc, ": ", paste(names(tbl), as.integer(tbl), sep = "=", collapse = ", "))
  }
}

latest_single <- function(df, col_name, min_yr = 2020, max_yr = 2024) {
  out <- df %>%
    dplyr::filter(year >= min_yr, year <= max_yr, !is.na(.data[[col_name]])) %>%
    arrange(iso3_code, year) %>%
    group_by(iso3_code) %>%
    slice_tail(n = 1) %>%
    ungroup() %>%
    dplyr::select(geo_code, iso3_code, country_name, bench_group, year, all_of(col_name))
  if (nrow(out) == 0) {
    stop(sprintf("No non-missing rows for '%s' in %d–%d.", col_name, min_yr, max_yr), call. = FALSE)
  }
  out
}

# Align Focus-6 cross-sections to a single common year (or explicit target_year)
# so bars compare identical vintages rather than mixed per-country latest years.
common_year_slice <- function(df, col_name, codes, min_yr = 2010, max_yr = 2024, target_year = NULL) {
  sub <- df %>%
    dplyr::filter(iso3_code %in% codes, year >= min_yr, year <= max_yr, !is.na(.data[[col_name]]))

  available_years <- sub %>%
    group_by(year) %>%
    summarise(n_units = n_distinct(iso3_code), .groups = "drop") %>%
    dplyr::filter(n_units == length(codes)) %>%
    arrange(desc(year))

  chosen_year <- if (!is.null(target_year)) {
    target_year
  } else if (nrow(available_years) > 0) {
    available_years$year[1]
  } else {
    NA_integer_
  }

  if (is.na(chosen_year)) {
    warning(
      sprintf("No common year covers all %d units for '%s'; falling back to per-unit latest.", length(codes), col_name),
      call. = FALSE
    )
    fallback_df <- latest_single(df, col_name, min_yr, max_yr) %>%
      dplyr::filter(iso3_code %in% codes)
    return(list(
      data = fallback_df,
      year_label = wb_year_span(sub, col_name, min_yr, max_yr),
      aligned = FALSE
    ))
  }

  out <- sub %>%
    dplyr::filter(year == chosen_year) %>%
    distinct(iso3_code, .keep_all = TRUE) %>%
    dplyr::select(geo_code, iso3_code, country_name, bench_group, year, all_of(col_name))

  if (nrow(out) == 0) {
    stop(sprintf("No rows for '%s' in target year %d.", col_name, chosen_year), call. = FALSE)
  }

  list(data = out, year_label = as.character(chosen_year), aligned = TRUE)
}

# ==============================================================================
# FIGURE 5.1: OLDER-ADULT DIGITAL SKILLS (55–74) ACROSS COUNTRIES
# ==============================================================================
dig_55 <- latest_single(panel_dig, "dig_skills_55_74_pct", 2021, 2024) %>%
  arrange(dig_skills_55_74_pct) %>%
  mutate(
    country_label = factor(country_name, levels = country_name),
    val_label     = sprintf("%.1f%%", dig_skills_55_74_pct)
  )

yr_s51 <- wb_year_span(panel_dig, "dig_skills_55_74_pct", 2021, 2024)

p5_1 <- ggplot(dig_55, aes(x = dig_skills_55_74_pct, y = country_label, fill = bench_group)) +
  geom_col(width = 0.68, alpha = 0.92) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 2.9, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.18
  ) +
  scale_fill_manual(values = GROUP_COLORS, drop = TRUE) +
  scale_x_continuous(
    limits = c(0, max(82, max(dig_55$dig_skills_55_74_pct, na.rm = TRUE) + 10)),
    breaks = seq(0, 80, 15)
  ) +
  labs(
    title    = "Older-Adult Digital Skills Across Italy, EU & OECD Peers (Ages 55–74)",
    subtitle = sprintf("Basic or above basic digital skills (DigComp 2.0, Y55_74), latest available (%s)", yr_s51),
    x        = "Share of Individuals Aged 55–74 (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Digital Society Statistics (isoc_sk_dskl_i21, post-2021 break)", yr_s51)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x")

save_wb_plot(p5_1, file.path(DIR_OUTPUTS, "fig_ch5_older_worker_digital_skills.png"), width = 10.8, height = 7.6)

# ==============================================================================
# FIGURE 5.2: DIGITAL SKILLS AGE GAP (25–54 VS. 55–74)
# ==============================================================================
dig_paired <- panel_dig %>%
  dplyr::filter(year >= 2021, year <= 2024, !is.na(dig_skills_55_74_pct), !is.na(dig_skills_25_54_pct)) %>%
  arrange(iso3_code, year) %>%
  group_by(iso3_code) %>%
  slice_tail(n = 1) %>%
  ungroup() %>%
  mutate(
    gap_pp    = dig_skills_25_54_pct - dig_skills_55_74_pct,
    gap_label = sprintf("%+.1f pp", gap_pp)
  ) %>%
  arrange(dig_skills_55_74_pct) %>%
  mutate(country_label = factor(country_name, levels = country_name))

if (nrow(dig_paired) == 0) {
  stop("No non-missing paired digital-skills rows in 2021–2024.", call. = FALSE)
}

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
    subtitle = sprintf("Basic or above basic digital skills by age cohort (DigComp 2.0), latest available (%s)", yr_s51),
    x        = "Share of Age Cohort (%)",
    y        = NULL,
    caption  = wb_source_caption("Eurostat Digital Society Statistics (isoc_sk_dskl_i21, post-2021 break)", yr_s51)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x")

save_wb_plot(p5_2, file.path(DIR_OUTPUTS, "fig_ch5_digital_skills_age_gap.png"), width = 10.8, height = 7.6)

# ==============================================================================
# FIGURE 5.3 (FOCUS 6): PRACTICING NURSES PER 100,000 INHABITANTS
# ==============================================================================
nurs_res   <- common_year_slice(panel, "nurses_per_100k", FOCUS_6_CODES, 2010, 2024)
nurs_focus <- nurs_res$data %>%
  arrange(nurses_per_100k) %>%
  mutate(
    country_label = factor(country_name, levels = country_name),
    val_label     = if (nurs_res$aligned) sprintf("%.0f", nurses_per_100k) else sprintf("%.0f (%d)", nurses_per_100k, year)
  )

yr_s53   <- nurs_res$year_label
max_nurs <- max(nurs_focus$nurses_per_100k, na.rm = TRUE)

p5_3 <- ggplot(nurs_focus, aes(x = nurses_per_100k, y = country_label, fill = bench_group)) +
  geom_col(width = 0.65, alpha = 0.94) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 3.1, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.12
  ) +
  scale_fill_manual(values = GROUP_COLORS, drop = TRUE) +
  scale_x_continuous(limits = c(0, max_nurs * 1.24), expand = c(0, 0)) +
  labs(
    title    = "Practicing Nurse Density: Italy vs. G7 Benchmark Peers & EU-27 Average",
    subtitle = sprintf("Nurses per 100,000 inhabitants, %s observation; EU-27 = unweighted member mean", yr_s53),
    x        = "Nurses per 100,000 Inhabitants",
    y        = NULL,
    caption  = wb_source_caption("Eurostat (hlth_rs_prsns / hlth_res) harmonized with World Bank WDI (SH.MED.NUMW.P3)", yr_s53)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x")

save_wb_plot(p5_3, file.path(DIR_OUTPUTS, "fig_ch5_practicing_nurses_per_100k.png"), width = 11.0, height = 6.6)

# ==============================================================================
# FIGURE 5.3B (FOCUS 6): DOCTORS / PHYSICIANS PER 100,000 INHABITANTS
# ==============================================================================
docs_res   <- common_year_slice(panel, "doctors_per_100k", FOCUS_6_CODES, 2010, 2024)
docs_focus <- docs_res$data %>%
  arrange(doctors_per_100k) %>%
  mutate(
    country_label = factor(country_name, levels = country_name),
    val_label     = if (docs_res$aligned) sprintf("%.0f", doctors_per_100k) else sprintf("%.0f (%d)", doctors_per_100k, year)
  )

yr_s53b  <- docs_res$year_label
max_docs <- max(docs_focus$doctors_per_100k, na.rm = TRUE)

p5_3b <- ggplot(docs_focus, aes(x = doctors_per_100k, y = country_label, fill = bench_group)) +
  geom_col(width = 0.65, alpha = 0.94) +
  geom_text(
    aes(label = val_label),
    family = FONT_FAMILY, size = 3.1, fontface = "bold", color = WB_COLORS$text_dark, hjust = -0.12
  ) +
  scale_fill_manual(values = GROUP_COLORS, drop = TRUE) +
  scale_x_continuous(limits = c(0, max_docs * 1.24), expand = c(0, 0)) +
  labs(
    title    = "Physician Density: Italy vs. G7 Benchmark Peers & EU-27 Average",
    subtitle = sprintf("Doctors per 100,000 inhabitants, %s observation; EU-27 = unweighted member mean", yr_s53b),
    x        = "Doctors per 100,000 Inhabitants",
    y        = NULL,
    caption  = wb_source_caption("Eurostat (hlth_rs_prsrg / hlth_res) harmonized with World Bank WDI (SH.MED.PHYS.ZS)", yr_s53b)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "x")

save_wb_plot(p5_3b, file.path(DIR_OUTPUTS, "fig_ch5_doctors_per_100k.png"), width = 11.0, height = 6.6)

# ==============================================================================
# FIGURE 5.3C (FOCUS 6): TOTAL FERTILITY RATE TIME SERIES (2010–2024)
# ==============================================================================
tfr_focus <- panel %>%
  dplyr::filter(iso3_code %in% FOCUS_6_CODES, !is.na(fertility_rate_tfr)) %>%
  mutate(
    line_w = case_when(
      iso3_code == "ITA"  ~ 1.55,
      iso3_code == "EU27" ~ 1.15,
      TRUE                ~ 0.90
    )
  )

tfr_end <- tfr_focus %>%
  group_by(iso3_code, country_name, bench_group) %>%
  dplyr::filter(year == max(year)) %>%
  ungroup()

yr_s53c <- wb_year_span(tfr_focus, "fertility_rate_tfr", 2010, 2024)

p5_3c <- ggplot(tfr_focus, aes(x = year, y = fertility_rate_tfr, group = iso3_code, color = bench_group, linetype = iso3_code)) +
  geom_hline(yintercept = 2.1, linetype = "dotted", color = WB_COLORS$ref_line, linewidth = 0.7) +
  annotate(
    "text", x = 2010.2, y = 2.14,
    label = "Replacement Level (2.1)",
    family = FONT_FAMILY, size = 2.8, color = WB_COLORS$text_muted, hjust = 0
  ) +
  geom_line(aes(linewidth = line_w)) +
  geom_point(
    data = tfr_end,
    aes(fill = bench_group),
    shape = 21, color = "white", size = 3.2, stroke = 0.65, show.legend = FALSE
  ) +
  ggrepel::geom_text_repel(
    data = tfr_end,
    aes(label = sprintf("%s (%.2f)", iso3_code, fertility_rate_tfr)),
    family = FONT_FAMILY, fontface = "bold", size = 3.0,
    nudge_x = 0.55, direction = "y", hjust = 0,
    segment.size = 0.3, segment.color = WB_COLORS$axis_gray,
    seed = 42, show.legend = FALSE
  ) +
  scale_linewidth_identity() +
  scale_color_manual(values = GROUP_COLORS, drop = TRUE) +
  scale_fill_manual(values = GROUP_COLORS, guide = "none") +
  scale_linetype_manual(
    values = c("ITA" = "solid", "DEU" = "solid", "USA" = "solid", "JPN" = "solid", "FRA" = "solid", "EU27" = "dashed"),
    guide = "none"
  ) +
  scale_x_continuous(limits = c(2010, 2027.2), breaks = seq(2010, 2024, 2)) +
  labs(
    title    = "Total Fertility Rate Trajectory: Italy vs. G7 Peers & EU-27 Average",
    subtitle = sprintf("Births per woman (%s); EU-27 = unweighted member mean", yr_s53c),
    x        = "Calendar Year",
    y        = "Total Fertility Rate (Births per Woman)",
    caption  = wb_source_caption("World Bank WDI (SP.DYN.TFRT.IN) with Eurostat (demo_frate) fallback", yr_s53c)
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p5_3c, file.path(DIR_OUTPUTS, "fig_ch5_fertility_rate_trajectory.png"), width = 11.4, height = 7.0)

# ==============================================================================
# FIGURE 5.4: OLDER-WORKER EMPLOYMENT (55–64) VS. DIGITAL SKILLS (55–74)
# ==============================================================================
emp_55_latest <- panel %>%
  dplyr::filter(year >= 2021, year <= 2024, !is.na(older_emp_rate_55_64_pct)) %>%
  arrange(iso3_code, year) %>%
  group_by(iso3_code) %>%
  slice_tail(n = 1) %>%
  ungroup() %>%
  dplyr::select(iso3_code, emp_55_val = older_emp_rate_55_64_pct)

sub_54 <- dig_paired %>%
  inner_join(emp_55_latest, by = "iso3_code") %>%
  dplyr::filter(!is.na(emp_55_val), !is.na(dig_skills_55_74_pct))

yr_s54 <- wb_year_span(panel, "older_emp_rate_55_64_pct", 2010, 2024)

p5_4 <- ggplot(sub_54, aes(x = emp_55_val, y = dig_skills_55_74_pct)) +
  geom_point(
    aes(fill = bench_group),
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
  scale_fill_manual(values = GROUP_COLORS, drop = TRUE) +
  labs(
    title    = "Older-Worker Employment (55–64) vs. Older-Adult Digital Skills (55–74)",
    subtitle = sprintf("Older-worker employment rate (%s) vs. DigComp 2.0 digital skills (%s)", yr_s54, yr_s51),
    x        = "Older-Worker Employment Rate, Ages 55–64 (%)",
    y        = "Older-Adult Digital Skills, Ages 55–74 (%)",
    caption  = wb_source_caption(sprintf("Eurostat LFS & Digital Society (lfsi_emp_a [%s], isoc_sk_dskl_i21 [%s])", yr_s54, yr_s51))
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "y")

save_wb_plot(p5_4, file.path(DIR_OUTPUTS, "fig_ch5_older_workforce_vs_digital_skills.png"), width = 11.2, height = 7.0)

message("SUCCESS: Rendered all 6 Chapter 5 figures via R/ragg.")