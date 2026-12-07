# ==============================================================================
# Chapter 5: Technological & Healthcare Workforce Ageing Econometrics
# Script: 03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Estimate two-way fixed effects panel regressions (country + year FE,
#          country-clustered SEs) examining older-adult digital skills (55–74),
#          older-worker employment (55–64), adult training, and healthcare
#          workforce/bed capacity.
# ==============================================================================

options(timeout = 300)
options("modelsummary_format_numeric_latex" = "plain")

required_packages <- c("tidyverse", "fixest", "modelsummary")
missing_packages <- required_packages[!(required_packages %in% installed.packages()[, "Package"])]
if (length(missing_packages) > 0) {
  install.packages(missing_packages, repos = "https://cloud.r-project.org", dependencies = NA)
}
invisible(lapply(required_packages, library, character.only = TRUE))

panel_path <- "02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv"
out_dir    <- "04_outputs/ch5_tech_health_workforce"
stopifnot("Chapter 5 panel CSV not found." = file.exists(panel_path))
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

df <- read_csv(panel_path, show_col_types = FALSE) %>%
  dplyr::filter(year >= 2010, year <= 2024)

# Model 1: Older-Adult Digital Skills (55–74) & Older-Worker Employment / Training
# Note: isoc_sk_dskl_i21 is observed biennially (2021, 2023), yielding N = 34.
m1_dig_emp <- feols(
  dig_skills_55_74_pct ~ older_emp_rate_55_64_pct + training_rate_55_64_pct | geo_code + year,
  data = df,
  cluster = ~geo_code
)

# Model 2: Older-Worker Employment (55–64) & Digital Skills / Training
m2_emp_dig <- feols(
  older_emp_rate_55_64_pct ~ dig_skills_55_74_pct + training_rate_55_64_pct | geo_code + year,
  data = df,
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

table_notes <- list(
  "Standard errors clustered by country in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Panel window 2010–2024; effective estimation N varies by indicator availability (N = 34 across biennial 2021–2023 digital-skills waves; N = 181 for healthcare capacity models), with country and year fixed effects.",
  "Estimates capture within-country conditional associations, not structural causality.",
  "Sources: Marco Crapanzano's elaboration on Eurostat Digital Society, Health Care Resources, and LFS datasets."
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

message("SUCCESS: Chapter 5 econometric tables exported to 04_outputs/ch5_tech_health_workforce/.")