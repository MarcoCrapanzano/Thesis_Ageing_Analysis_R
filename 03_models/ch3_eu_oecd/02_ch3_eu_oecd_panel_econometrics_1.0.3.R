# ==============================================================================
# Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
# Script: 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R
# Purpose: Estimate two-way fixed effects (Country + Year FE) panel regressions
#          examining the impact of demographic ageing and chronic morbidity on
#          economic growth (GDP per capita) and sovereign debt ratios, with
#          explicit institutional source provenance embedded in all outputs.
# ==============================================================================

# 0. Environment & Package Management (Core dependencies only, 300s timeout)
options(timeout = 300)
options("modelsummary_format_numeric_latex" = "plain")

required_packages <- c("tidyverse", "fixest", "modelsummary")

missing_packages <- required_packages[!(required_packages %in% installed.packages()[, "Package"])]
if (length(missing_packages) > 0) {
  message("Installing missing R packages: ", paste(missing_packages, collapse = ", "))
  install.packages(missing_packages, repos = "https://cloud.r-project.org", dependencies = NA)
}

invisible(lapply(required_packages, library, character.only = TRUE))

# 1. Load Harmonized Panel Data from Python Ingestion Pipeline
df <- read_csv("02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv", show_col_types = FALSE) %>%
  filter(year >= 2000, year <= 2023) %>%
  mutate(
    log_gdp_pc = log(gdp_per_capita_ppp_const),
    log_pop = log(pop_total)
  )

# Ensure derived columns exist even if using baseline ingestion panel
if (!"gdp_pc_growth_pct" %in% names(df)) {
  df <- df %>%
    arrange(iso3, year) %>%
    group_by(iso3) %>%
    mutate(gdp_pc_growth_pct = (gdp_per_capita_ppp_const / lag(gdp_per_capita_ppp_const) - 1) * 100) %>%
    ungroup()
}

if (!"debt_to_gdp_harmonized" %in% names(df)) {
  df <- df %>% mutate(debt_to_gdp_harmonized = central_gov_debt_pct_gdp)
}

# Sub-samples for comparative robustness (EU-27 vs. Full EU/OECD Sample)
df_eu <- df %>% filter(is_eu27 == TRUE)
df_oecd <- df %>% filter(is_oecd == TRUE)

# ------------------------------------------------------------------------------
# 2. MODEL BLOCK A: DEMOGRAPHIC AGEING & ECONOMIC GROWTH (GDP PER CAPITA)
# ------------------------------------------------------------------------------
m1_gdp_base <- feols(
  log_gdp_pc ~ dependency_ratio_old_age + log_pop | iso3 + year,
  data = df,
  cluster = ~iso3
)

m2_gdp_health <- feols(
  log_gdp_pc ~ dependency_ratio_old_age + chronic_ncd_mortality_30_70_pct +
    infant_mortality_rate + log_pop | iso3 + year,
  data = df,
  cluster = ~iso3
)

# Model 3: Use EU-SILC Chronic Morbidity if available, else WHO LE-HALE Morbidity Gap
has_eu_silc <- ("eu_chronic_morbidity_pct" %in% names(df_eu)) && any(!is.na(df_eu$eu_chronic_morbidity_pct))

if (has_eu_silc) {
  m3_gdp_eu_health <- feols(
    log_gdp_pc ~ dependency_ratio_old_age + eu_chronic_morbidity_pct +
      log_pop | iso3 + year,
    data = df_eu,
    cluster = ~iso3
  )
} else {
  message("Note: 'eu_chronic_morbidity_pct' not found; estimating Model 3 with 'years_lived_with_morbidity_proxy'.")
  m3_gdp_eu_health <- feols(
    log_gdp_pc ~ dependency_ratio_old_age + years_lived_with_morbidity_proxy +
      log_pop | iso3 + year,
    data = df_eu,
    cluster = ~iso3
  )
}

# ------------------------------------------------------------------------------
# 3. MODEL BLOCK B: FISCAL SUSTAINABILITY (DEBT-TO-GDP RATIO)
# ------------------------------------------------------------------------------
m4_debt_base <- feols(
  debt_to_gdp_harmonized ~ dependency_ratio_old_age + gdp_pc_growth_pct | iso3 + year,
  data = df,
  cluster = ~iso3
)

m5_debt_interact <- feols(
  debt_to_gdp_harmonized ~ dependency_ratio_old_age * chronic_ncd_mortality_30_70_pct +
    gdp_pc_growth_pct | iso3 + year,
  data = df,
  cluster = ~iso3
)

# ------------------------------------------------------------------------------
# 4. EXPORT PUBLICATION-READY REGRESSION TABLES WITH SOURCE PROVENANCE
# ------------------------------------------------------------------------------
dir.create("04_outputs/ch3_eu_oecd", recursive = TRUE, showWarnings = FALSE)

models_list <- list(
  "(1) Log GDP pc (All)" = m1_gdp_base,
  "(2) Log GDP pc + Health" = m2_gdp_health,
  "(3) Log GDP pc (EU Health)" = m3_gdp_eu_health,
  "(4) Debt/GDP (All)" = m4_debt_base,
  "(5) Debt/GDP Interaction" = m5_debt_interact
)

# Publication-ready variable labels mapped to institutional indicator codes
coef_labels <- c(
  "dependency_ratio_old_age" = "Old-Age Dependency Ratio (% 65+ / 15-64)",
  "log_pop" = "Log Total Population",
  "chronic_ncd_mortality_30_70_pct" = "Premature NCD Mortality 30-70 (%)",
  "infant_mortality_rate" = "Infant Mortality Rate (per 1,000 live births)",
  "eu_chronic_morbidity_pct" = "Self-Reported Chronic Morbidity, EU-SILC (%)",
  "years_lived_with_morbidity_proxy" = "Years Lived with Morbidity (LE - HALE)",
  "gdp_pc_growth_pct" = "Real GDP per Capita Growth (%)",
  "dependency_ratio_old_age:chronic_ncd_mortality_30_70_pct" = "Old-Age Dependency x Premature NCD Mortality"
)

# Explicit institutional source provenance notes
table_notes <- list(
  "Standard errors clustered by country (ISO3) in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Sample: EU-27 and OECD-38 economies (43 countries), annual panel 2000-2023. All specifications include Country (ISO3) and Year fixed effects.",
  "Sources: Marco Crapanzano's elaboration on World Bank World Development Indicators (WDI: NY.GDP.PCAP.PP.KD, SP.POP.TOTL, SP.POP.DPND.OL, SH.DYN.NCOM.ZS, SP.DYN.IMRT.IN, GC.DOD.TOTL.GD.ZS), IMF World Economic Outlook (WEO: GGXWDG_NGDP General Government Gross Debt % GDP), Eurostat EU-SILC (hlth_silc_04), and WHO Global Health Observatory (GHO: WHOSIS_000002)."
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 3.1: Demographic Ageing, Chronic Morbidity, Economic Output, and Sovereign Debt (EU-27 & OECD, 2000-2023)",
  notes = table_notes,
  output = "04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md"
)

modelsummary(
  models_list,
  coef_map = coef_labels,
  stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
  gof_omit = "IC|Log|Adj|RMSE",
  title = "Table 3.1: Demographic Ageing, Chronic Morbidity, Economic Output, and Sovereign Debt (EU-27 & OECD, 2000-2023)",
  notes = table_notes,
  output = "04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.tex"
)

print("Chapter 3 Econometric Models (v1.0.3) with full institutional source citations successfully exported.")