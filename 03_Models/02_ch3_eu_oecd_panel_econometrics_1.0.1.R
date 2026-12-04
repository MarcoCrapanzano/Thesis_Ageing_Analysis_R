# ==============================================================================
# Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
# Script: 03_Models/02_ch3_eu_oecd_panel_econometrics.R
# Purpose: Estimate two-way fixed effects (Country + Year FE) panel regressions
#          examining the impact of demographic ageing and chronic morbidity on
#          economic growth (GDP per capita) and sovereign debt ratios.
# ==============================================================================

# 0. Environment & Package Management (Install missing packages automatically)
required_packages <- c("tidyverse", "fixest", "modelsummary")

missing_packages <- required_packages[!(required_packages %in% installed.packages()[, "Package"])]
if (length(missing_packages) > 0) {
  message("Installing missing R packages: ", paste(missing_packages, collapse = ", "))
  install.packages(missing_packages, repos = "https://cloud.r-project.org", dependencies = TRUE)
}

invisible(lapply(required_packages, library, character.only = TRUE))

# 1. Load Harmonized Panel Data from Python Ingestion Pipeline
panel_path <- "02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv"
df <- read_csv(panel_path, show_col_types = FALSE) %>%
  filter(year >= 2000, year <= 2023) %>%
  mutate(
    log_gdp_pc = log(gdp_per_capita_ppp_const),
    log_pop = log(pop_total)
  )

# Sub-samples for comparative robustness (EU-27 vs. Full EU/OECD Sample)
df_eu <- df %>% filter(is_eu27 == TRUE)
df_oecd <- df %>% filter(is_oecd == TRUE)

# ------------------------------------------------------------------------------
# 2. MODEL BLOCK A: DEMOGRAPHIC AGEING & ECONOMIC GROWTH (GDP PER CAPITA)
# ------------------------------------------------------------------------------
# Model 1: Baseline Old-Age Dependency on Log GDP per Capita (Two-Way FE)
m1_gdp_base <- feols(
  log_gdp_pc ~ dependency_ratio_old_age + log_pop | iso3 + year,
  data = df,
  cluster = ~iso3
)

# Model 2: Adding Chronic Morbidity Burden (NCD Mortality 30-70) & Infant Mortality
m2_gdp_health <- feols(
  log_gdp_pc ~ dependency_ratio_old_age + chronic_ncd_mortality_30_70_pct +
    infant_mortality_rate + log_pop | iso3 + year,
  data = df,
  cluster = ~iso3
)

# Model 3: EU-27 Sub-sample with EU-SILC Self-Reported Chronic Morbidity (%)
m3_gdp_eu_silc <- feols(
  log_gdp_pc ~ dependency_ratio_old_age + eu_chronic_morbidity_pct +
    log_pop | iso3 + year,
  data = df_eu,
  cluster = ~iso3
)

# ------------------------------------------------------------------------------
# 3. MODEL BLOCK B: FISCAL SUSTAINABILITY (HARMONIZED DEBT-TO-GDP RATIO)
# ------------------------------------------------------------------------------
# Model 4: Old-Age Dependency & Working-Age Share on General Gov Debt (% GDP)
m4_debt_base <- feols(
  debt_to_gdp_harmonized ~ dependency_ratio_old_age + gdp_pc_growth_pct | iso3 + year,
  data = df,
  cluster = ~iso3
)

# Model 5: Interaction between Old-Age Dependency and Chronic NCD Burden on Debt
m5_debt_interact <- feols(
  debt_to_gdp_harmonized ~ dependency_ratio_old_age * chronic_ncd_mortality_30_70_pct +
    gdp_pc_growth_pct | iso3 + year,
  data = df,
  cluster = ~iso3
)

# ------------------------------------------------------------------------------
# 4. EXPORT PUBLICATION-READY REGRESSION TABLES TO 04_Outputs/
# ------------------------------------------------------------------------------
dir.create("04_Outputs/ch3_eu_oecd", recursive = TRUE, showWarnings = FALSE)

models_list <- list(
  "(1) Log GDP pc (All)" = m1_gdp_base,
  "(2) Log GDP pc + Health" = m2_gdp_health,
  "(3) Log GDP pc (EU-SILC)" = m3_gdp_eu_silc,
  "(4) Debt/GDP (All)" = m4_debt_base,
  "(5) Debt/GDP Interaction" = m5_debt_interact
)

modelsummary(
  models_list,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  output = "04_Outputs/ch3_eu_oecd/table_ch3_panel_regressions.md"
)

modelsummary(
  models_list,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  output = "04_Outputs/ch3_eu_oecd/table_ch3_panel_regressions.tex"
)

print("Chapter 3 Econometric Models successfully estimated and exported.")
