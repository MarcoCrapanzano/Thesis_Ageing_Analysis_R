# ==============================================================================
# Chapter 5: Technological & Healthcare Workforce Ageing Econometrics
# Script: 03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Estimate two-way fixed effects panel regressions (country + year FE,
#          country-clustered SEs) examining older-adult digital skills (55–74),
#          older-worker employment (55–64), adult training, healthcare
#          workforce/bed capacity, and demographic fertility context.
# ==============================================================================

options(timeout = 300)
options("modelsummary_format_numeric_latex" = "plain")

required_packages <- c("readr", "dplyr", "fixest", "modelsummary")
missing_packages <- required_packages[
  !vapply(required_packages, requireNamespace, logical(1), quietly = TRUE)
]
if (length(missing_packages) > 0) {
  stop(
    "Missing required R packages (offline-safe check): ",
    paste(missing_packages, collapse = ", "),
    call. = FALSE
  )
}

library(readr)
library(dplyr)
library(fixest)
library(modelsummary)

panel_path <- "02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv"
out_dir    <- "04_outputs/ch5_tech_health_workforce"
stopifnot("Chapter 5 panel CSV not found." = file.exists(panel_path))
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

raw_df <- read_csv(panel_path, show_col_types = FALSE) %>%
  dplyr::filter(year >= 2010, year <= 2024)

# Exclude derived aggregates (e.g., EU27_AVG) from FE regressions to prevent
# mechanical double-counting in country/year fixed effects.
df <- raw_df %>%
  dplyr::filter(
    geo_code != "EU27_AVG",
    is.na(group_category) | group_category != "Benchmark Aggregate"
  )

# Log provenance breakdown for auditability
source_cols <- intersect(
  c(
    "nurses_per_100k_source",
    "doctors_per_100k_source",
    "fertility_rate_tfr_source",
    "hospital_beds_per_100k_source"
  ),
  names(df)
)
if (length(source_cols) > 0) {
  message("INFO: Estimation sample source provenance counts:")
  for (sc in source_cols) {
    tbl <- table(df[[sc]], useNA = "ifany")
    message("  ", sc, ": ", paste(names(tbl), as.integer(tbl), sep = "=", collapse = ", "))
  }
}

# Restrict digital-skills TWFE models to post-2021 DigComp 2.0 observations
# when the series-break flag is present to avoid conflating legacy series.
if ("dig_skills_series_break" %in% names(df)) {
  df_dig <- df %>% dplyr::filter(dig_skills_series_break == "post_2021_digcomp_2_0")
  dig_window_note <- "post-2021 DigComp 2.0 window (2021–2024)"
} else {
  df_dig <- df
  warning(
    "Column 'dig_skills_series_break' not found; Models (1)–(2) use full 2010–2024 panel.",
    call. = FALSE
  )
  dig_window_note <- "2010–2024 panel (series-break flag absent)"
}

# ------------------------------------------------------------------------------
# CORE TABLE 5.1 SPECIFICATIONS (COMPATIBLE WITH EXISTING CHAPTER 5 STRUCTURE)
# ------------------------------------------------------------------------------
# Model 1: Older-Adult Digital Skills (55–74) & Older-Worker Employment / Training
m1_dig_emp <- feols(
  dig_skills_55_74_pct ~ older_emp_rate_55_64_pct + training_rate_55_64_pct | geo_code + year,
  data = df_dig,
  cluster = ~geo_code
)

# Model 2: Older-Worker Employment (55–64) & Digital Skills / Training
m2_emp_dig <- feols(
  older_emp_rate_55_64_pct ~ dig_skills_55_74_pct + training_rate_55_64_pct | geo_code + year,
  data = df_dig,
  cluster = ~geo_code
)

# Model 3: Nurses per 100k & Older-Worker Employment / Bed Capacity
m3_nurs_emp <- feols(
  nurses_per_100k ~ older_emp_rate_55_64_pct + hospital_beds_per_100k | geo_code + year,
  data = df,
  cluster = ~geo_code
)

# Model 4: Hospital Beds per 100k & Older-Worker Employment / Nursing Density
m4_beds_emp <- feols(
  hospital_beds_per_100k ~ older_emp_rate_55_64_pct + nurses_per_100k | geo_code + year,
  data = df,
  cluster = ~geo_code
)

models_list <- list(
  "(1) Dig. Skills 55–74" = m1_dig_emp,
  "(2) Emp. Rate 55–64"  = m2_emp_dig,
  "(3) Nurses/100k"      = m3_nurs_emp,
  "(4) Beds/100k"        = m4_beds_emp
)

coef_labels <- c(
  "older_emp_rate_55_64_pct" = "Older-Worker Employment Rate 55–64 (%)",
  "dig_skills_55_74_pct"     = "Older-Adult Digital Skills 55–74 (%)",
  "training_rate_55_64_pct"  = "Adult Training Participation 55–64 (%)",
  "nurses_per_100k"          = "Practicing Nurses per 100,000 Inhabitants",
  "hospital_beds_per_100k"   = "Hospital Beds per 100,000 Inhabitants"
)

table_title <- "Table 5.1: Older-Adult Digital Skills, Workforce Ageing, and Healthcare Capacity Across European & OECD Economies (2010–2024)"

n_obs_vec <- vapply(models_list, function(m) as.character(nobs(m)), character(1))
table_notes <- list(
  "Standard errors clustered by country in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  sprintf(
    "Panel window 2010–2024 (Models 1–2 restricted to %s) excluding derived EU27_AVG aggregate rows; effective N by model: (1) %s, (2) %s, (3) %s, (4) %s, with country and year fixed effects.",
    dig_window_note, n_obs_vec[1], n_obs_vec[2], n_obs_vec[3], n_obs_vec[4]
  ),
  "Estimates capture within-country conditional associations, not structural causality.",
  "Sources: Marco Crapanzano's elaboration on Eurostat (isoc_sk_dskl_i21, hlth_rs_prsns / hlth_res, hlth_rs_bdsrg / hlth_res, lfsi_emp_a, trng_lfse_01) harmonized with World Bank WDI fallbacks (SH.MED.NUMW.P3)."
)

for (ext in c("md", "tex")) {
  modelsummary(
    models_list,
    coef_map = coef_labels,
    stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
    gof_omit = "IC|Log|Adj|RMSE",
    title = table_title,
    notes = table_notes,
    output = file.path(out_dir, paste0("table_ch5_tech_health_regressions.", ext))
  )
}

# ------------------------------------------------------------------------------
# SUPPLEMENTARY BLOCK: DOCTORS PER 100K & FERTILITY (TFR) WITHIN-COUNTRY FE
# ------------------------------------------------------------------------------
has_docs <- ("doctors_per_100k" %in% names(df)) && any(!is.na(df$doctors_per_100k))
has_tfr  <- ("fertility_rate_tfr" %in% names(df)) && any(!is.na(df$fertility_rate_tfr))

if (has_docs && has_tfr) {
  m5_docs_fe <- feols(
    doctors_per_100k ~ older_emp_rate_55_64_pct + fertility_rate_tfr | geo_code + year,
    data = df,
    cluster = ~geo_code
  )
  m6_tfr_fe <- feols(
    fertility_rate_tfr ~ older_emp_rate_55_64_pct + training_rate_55_64_pct | geo_code + year,
    data = df,
    cluster = ~geo_code
  )
  supp_models <- list(
    "(1) Doctors/100k"    = m5_docs_fe,
    "(2) Fertility (TFR)" = m6_tfr_fe
  )
  supp_n <- vapply(supp_models, function(m) as.character(nobs(m)), character(1))
  supp_labels <- c(
    "older_emp_rate_55_64_pct" = "Older-Worker Employment Rate 55–64 (%)",
    "fertility_rate_tfr"       = "Total Fertility Rate (births per woman)",
    "training_rate_55_64_pct"  = "Adult Training Participation 55–64 (%)"
  )
  for (ext in c("md", "tex")) {
    modelsummary(
      supp_models,
      coef_map = supp_labels,
      stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
      gof_omit = "IC|Log|Adj|RMSE",
      title = "Table 5.2 (Supplementary): Physician Density and Fertility Rate Panel Regressions (2010–2024)",
      notes = list(
        "Standard errors clustered by country in parentheses; EU27_AVG aggregate rows excluded.",
        sprintf("Effective N by model: (1) %s, (2) %s; within-country conditional associations only.", supp_n[1], supp_n[2]),
        "Sources: Eurostat health workforce series (hlth_rs_prsrg / hlth_res, demo_frate) harmonized with World Bank WDI (SH.MED.PHYS.ZS, SP.DYN.TFRT.IN)."
      ),
      output = file.path(out_dir, paste0("table_ch5_doctors_fertility_regressions.", ext))
    )
  }
}

message("SUCCESS: Chapter 5 econometric tables exported to 04_outputs/ch5_tech_health_workforce/.")