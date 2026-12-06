# ==============================================================================
# Chapter 2: Ageing Population in Italy – A Micro Perspective (20 Regions)
# Script: 03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R
# Author: Marco Crapanzano
# Purpose: Estimate two-way fixed effects (Region + Year FE) panel regressions
#          across Italy's 20 regions (NUTS-2 / ISTAT 01–20), evaluating how
#          regional demographic ageing (Old-Age Index & Old-Age Dependency)
#          affects older-worker labor market participation (55–64), regional
#          economic output (GDP per capita PPS), and healthcare infrastructure
#          capacity, with explicit Mezzogiorno structural heterogeneity tests.
# ==============================================================================

options(timeout = 300)
options("modelsummary_format_numeric_latex" = "plain")

required_packages <- c("tidyverse", "fixest", "modelsummary")
missing_packages <- required_packages[!(required_packages %in% installed.packages()[, "Package"])]
if (length(missing_packages) > 0) {
  install.packages(missing_packages, repos = "https://cloud.r-project.org", dependencies = NA)
}
invisible(lapply(required_packages, library, character.only = TRUE))

# 1. Load Harmonized Regional Panel
df <- read_csv("02_data_processed/ch2_italy_regional/ch2_italy_regional_panel.csv", show_col_types = FALSE) %>%
  filter(year >= 2002, year <= 2023) %>%
  mutate(
    log_reg_gdp_pc = ifelse(!is.na(regional_gdp_pc_pps) & regional_gdp_pc_pps > 0, log(regional_gdp_pc_pps), NA_real_),
    mezzogiorno_num = as.integer(is_mezzogiorno)
  )

# ------------------------------------------------------------------------------
# 2. REGIONAL PANEL SPECIFICATIONS (REGION + YEAR TWO-WAY FIXED EFFECTS)
# ------------------------------------------------------------------------------
# Model 1: Older-Worker Employment (55-64) & Demographic Ageing
m1_emp_base <- feols(
  emp_rate_55_64_pct ~ old_age_dependency_pct + log_reg_gdp_pc | istat_code + year,
  data = df,
  cluster = ~istat_code
)

# Model 2: Older-Worker Employment with Mezzogiorno Interaction (North-South Dualism)
m2_emp_mezz <- feols(
  emp_rate_55_64_pct ~ old_age_dependency_pct * mezzogiorno_num + log_reg_gdp_pc | istat_code + year,
  data = df,
  cluster = ~istat_code
)

# Model 3: Regional Output per Capita (PPS) & Demographic/Health Structure
m3_gdp_reg <- feols(
  log_reg_gdp_pc ~ old_age_dependency_pct + emp_rate_55_64_pct + life_expectancy_birth | istat_code + year,
  data = df,
  cluster = ~istat_code
)

# Model 4: Regional Hospital Bed Capacity & Demographic Pressure
m4_beds_reg <- feols(
  hospital_beds_per_100k ~ old_age_dependency_pct + log_reg_gdp_pc | istat_code + year,
  data = df,
  cluster = ~istat_code
)

# ------------------------------------------------------------------------------
# 3. EXPORT PUBLICATION-READY REGRESSION TABLES WITH SOURCE PROVENANCE
# ------------------------------------------------------------------------------
dir.create("04_outputs/ch2_italy_regional", recursive = TRUE, showWarnings = FALSE)

models_list <- list(
  "(1) Emp. 55–64 (%)"          = m1_emp_base,
  "(2) Emp. 55–64 (North/South)" = m2_emp_mezz,
  "(3) Log Reg. GDP pc"          = m3_gdp_reg,
  "(4) Hospital Beds / 100k"     = m4_beds_reg
)

coef_labels <- c(
  "old_age_dependency_pct"                 = "Old-Age Dependency Ratio (% 65+ / 15–64)",
  "old_age_dependency_pct:mezzogiorno_num" = "Old-Age Dependency x Mezzogiorno (South & Islands)",
  "log_reg_gdp_pc"                         = "Log Regional GDP per Capita (PPS)",
  "emp_rate_55_64_pct"                     = "Older-Worker Employment Rate 55–64 (%)",
  "life_expectancy_birth"                  = "Regional Life Expectancy at Birth (Years)"
)

table_notes <- list(
  "Standard errors clustered by Italian region (20 NUTS-2 / ISTAT units) in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Sample: All 20 Italian regions (ISTAT 01–20; Trentino-Alto Adige aggregated across Bolzano and Trento), annual panel 2002–2023. All models include Region and Year fixed effects.",
  "Sources: Marco Crapanzano's elaboration on ISTAT and Eurostat Regional Statistics (demo_r_pjanind2, demo_r_mlifexp, lfst_r_lfe2emprt, nama_10r_2gdp, hlth_rs_bdsrg)."
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 2.1: Regional Demographic Ageing, Older-Worker Employment, Economic Output, and Hospital Capacity Across Italy's 20 Regions (2002–2023)",
  notes = table_notes,
  output = "04_outputs/ch2_italy_regional/table_ch2_regional_regressions.md"
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 2.1: Regional Demographic Ageing, Older-Worker Employment, Economic Output, and Hospital Capacity Across Italy's 20 Regions (2002–2023)",
  notes = table_notes,
  output = "04_outputs/ch2_italy_regional/table_ch2_regional_regressions.tex"
)

message("SUCCESS: Chapter 2 regional econometric tables exported to 04_outputs/ch2_italy_regional/.")