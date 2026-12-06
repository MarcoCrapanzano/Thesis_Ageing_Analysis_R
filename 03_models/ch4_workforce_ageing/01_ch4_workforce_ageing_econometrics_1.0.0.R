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

required_packages <- c("tidyverse", "fixest", "modelsummary")
missing_packages <- required_packages[!(required_packages %in% installed.packages()[, "Package"])]
if (length(missing_packages) > 0) {
  install.packages(missing_packages, repos = "https://cloud.r-project.org", dependencies = NA)
}
invisible(lapply(required_packages, library, character.only = TRUE))

df <- read_csv("02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv", show_col_types = FALSE) %>%
  filter(year >= 2005, year <= 2024) %>%
  mutate(
    log_emp_total = ifelse(!is.na(emp_total_ths) & emp_total_ths > 0, log(emp_total_ths), NA_real_),
    cohort_55_64_share_pct = ifelse(!is.na(emp_55_64_ths) & !is.na(emp_total_ths) & emp_total_ths > 0,
                                    (emp_55_64_ths / emp_total_ths) * 100, NA_real_),
    is_italy = as.integer(geo_code == "IT")
  )

sector_df <- df %>% filter(nace_r2 != "TOTAL")

# Model 1: Sectoral Mature Workforce Share & Employment Scale (Country-Sector + Year FE)
m1_sec_mature <- feols(
  mature_workforce_share_pct ~ log_emp_total + older_emp_rate_55_64_pct | geo_code^nace_r2 + year,
  data = sector_df,
  cluster = ~geo_code
)

# Model 2: Sectoral Mature Workforce Share & Adult Training (55-64)
m2_sec_trng <- feols(
  mature_workforce_share_pct ~ training_rate_55_64_pct + older_emp_rate_55_64_pct | geo_code^nace_r2 + year,
  data = sector_df,
  cluster = ~geo_code
)

# Model 3: Older-Worker Employment Rate (55-64) & Adult Training (Country + Year FE)
tot_df <- df %>% filter(nace_r2 == "TOTAL")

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

dir.create("04_outputs/ch4_workforce_ageing", recursive = TRUE, showWarnings = FALSE)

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

table_notes <- list(
  "Standard errors clustered by country in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Sample: Italy, EU-27/EEA, and OECD comparators across NACE Rev. 2 sectors (C, F, G, J, O, P, Q), 2005–2024.",
  "Sources: Marco Crapanzano's elaboration on Eurostat LFS and Adult Learning statistics (lfsa_egan2, lfsi_emp_a, trng_lfse_01)."
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 4.1: Sectoral Workforce Ageing, Older-Worker Employment, and Adult Training Across European & OECD Economies (2005–2024)",
  notes = table_notes,
  output = "04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.md"
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 4.1: Sectoral Workforce Ageing, Older-Worker Employment, and Adult Training Across European & OECD Economies (2005–2024)",
  notes = table_notes,
  output = "04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.tex"
)

message("SUCCESS: Chapter 4 econometric tables exported to 04_outputs/ch4_workforce_ageing/.")