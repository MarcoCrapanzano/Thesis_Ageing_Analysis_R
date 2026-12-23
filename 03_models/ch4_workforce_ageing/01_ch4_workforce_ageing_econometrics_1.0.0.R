# ==============================================================================
# Chapter 4: Sectoral & Cross-National Workforce Ageing Econometrics
# Script: 03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Estimate two-way / country-sector fixed effects panel regressions
#          examining sectoral mature workforce share (55+), older-worker
#          employment rates (55–64), and adult training participation across
#          Italy, EU-27/EEA, and OECD economies (2005–2024).
# ==============================================================================

options(timeout = 300)
options("modelsummary_format_numeric_latex" = "plain")

required_pkgs <- c("dplyr", "readr", "fixest", "modelsummary")
missing_pkgs <- required_pkgs[
  !vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)
]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(readr)
library(fixest)
library(modelsummary)

panel_path <- "02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv"
out_dir    <- "04_outputs/ch4_workforce_ageing"
stopifnot("Chapter 4 panel CSV not found." = file.exists(panel_path))
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

df <- read_csv(panel_path, show_col_types = FALSE) %>%
  dplyr::filter(year >= 2005, year <= 2024) %>%
  dplyr::mutate(
    log_emp_total = ifelse(!is.na(emp_total_ths) & emp_total_ths > 0, log(emp_total_ths), NA_real_),
    cohort_55_64_share_pct = ifelse(
      !is.na(emp_55_64_ths) & !is.na(emp_total_ths) & emp_total_ths > 0,
      (emp_55_64_ths / emp_total_ths) * 100,
      NA_real_
    )
  )

stopifnot("Chapter 4 panel CSV is empty after filtering (2005–2024)." = nrow(df) > 0)

sector_df <- df %>% dplyr::filter(nace_r2 != "TOTAL")
tot_df    <- df %>% dplyr::filter(nace_r2 == "TOTAL")

stopifnot("Chapter 4 sector sub-sample is empty." = nrow(sector_df) > 0)
stopifnot("Chapter 4 national TOTAL sub-sample is empty." = nrow(tot_df) > 0)

# Model 1: Sectoral Mature Workforce Share & Employment Scale (Country-Sector + Year FE)
m1_sec_mature <- feols(
  mature_workforce_share_pct ~ log_emp_total + older_emp_rate_55_64_pct | geo_code^nace_r2 + year,
  data = sector_df,
  cluster = ~geo_code
)

# Model 2: Sectoral Mature Workforce Share & Adult Training (55–64)
m2_sec_trng <- feols(
  mature_workforce_share_pct ~ training_rate_55_64_pct + older_emp_rate_55_64_pct | geo_code^nace_r2 + year,
  data = sector_df,
  cluster = ~geo_code
)

# Model 3: Older-Worker Employment Rate (55–64) & Adult Training (Country + Year FE)
m3_emp_trng <- feols(
  older_emp_rate_55_64_pct ~ training_rate_55_64_pct + mature_workforce_share_pct | geo_code + year,
  data = tot_df,
  cluster = ~geo_code
)

# Model 4: Senior (65+) Employment Share Across Sectors
m4_senior_65 <- feols(
  senior_65plus_share_pct ~ cohort_55_64_share_pct + training_rate_55_64_pct | geo_code^nace_r2 + year,
  data = sector_df,
  cluster = ~geo_code
)

models_list <- list(
  "(1) Mature Share (%)"  = m1_sec_mature,
  "(2) Mature & Training" = m2_sec_trng,
  "(3) Emp. Rate 55–64"   = m3_emp_trng,
  "(4) Senior 65+ Share"  = m4_senior_65
)

coef_labels <- c(
  "log_emp_total"              = "Log Sectoral Employment (Thousands)",
  "older_emp_rate_55_64_pct"   = "Older-Worker Employment Rate 55–64 (%)",
  "cohort_55_64_share_pct"     = "Pre-Retirement Cohort Share 55–64 (%)",
  "training_rate_55_64_pct"    = "Adult Training Participation 55–64 (%)",
  "mature_workforce_share_pct" = "Mature Workforce Share 55+ (%)"
)

table_title <- "Table 4.1: Sectoral Workforce Ageing, Older-Worker Employment, and Adult Training Across European & OECD Economies (2005–2024)"

table_notes <- list(
  "Standard errors clustered by country in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Models (1), (2), and (4) estimate on NACE Rev. 2 sector panels (C, F, G, J, O, P, Q) with country-sector and year FE; Model (3) estimates on the national TOTAL panel with country and year FE (2005–2024).",
  "Estimates reflect within-unit conditional associations; in Model (3), mature workforce share (55+) overlaps compositionally with older-worker employment (55–64).",
  "Sources: Marco Crapanzano's elaboration on Eurostat LFS and Adult Learning statistics (lfsa_egan2, lfsi_emp_a, trng_lfse_01)."
)

for (ext in c("md", "tex")) {
  modelsummary(
    models_list,
    coef_map = coef_labels,
    stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
    gof_omit = "IC|Log|Adj|RMSE",
    title = table_title,
    notes = table_notes,
    output = file.path(out_dir, paste0("table_ch4_workforce_regressions.", ext))
  )
}

message("SUCCESS: Chapter 4 econometric tables exported to 04_outputs/ch4_workforce_ageing/.")