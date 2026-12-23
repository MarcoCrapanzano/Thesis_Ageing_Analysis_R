# ==============================================================================
# Chapter 3: Ageing Populations - Regional and Global Perspectives (EU & OECD)
# Script: 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R
# Author: Marco Crapanzano
# Purpose: Estimate two-way fixed effects (Country + Year FE) panel regressions
#          examining the impact of demographic ageing and chronic morbidity on
#          economic growth (GDP per capita) and sovereign debt ratios, with
#          explicit institutional source provenance embedded in all outputs.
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

panel_path <- "02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv"
out_dir    <- "04_outputs/ch3_eu_oecd"
stopifnot("Chapter 3 panel CSV not found." = file.exists(panel_path))
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

# 1. Load Harmonized Panel Data from Python Ingestion Pipeline
df <- read_csv(panel_path, show_col_types = FALSE) %>%
  dplyr::filter(year >= 2000, year <= 2023) %>%
  dplyr::mutate(
    log_gdp_pc = ifelse(!is.na(gdp_per_capita_ppp_const) & gdp_per_capita_ppp_const > 0, log(gdp_per_capita_ppp_const), NA_real_),
    log_pop    = ifelse(!is.na(pop_total) & pop_total > 0, log(pop_total), NA_real_)
  )

stopifnot("Chapter 3 panel CSV is empty after filtering (2000–2023)." = nrow(df) > 0)

# Ensure derived columns exist even if using baseline ingestion panel
if (!"gdp_pc_growth_pct" %in% names(df)) {
  df <- df %>%
    arrange(iso3, year) %>%
    group_by(iso3) %>%
    dplyr::mutate(gdp_pc_growth_pct = (gdp_per_capita_ppp_const / dplyr::lag(gdp_per_capita_ppp_const) - 1) * 100) %>%
    ungroup()
}

if (!"debt_to_gdp_harmonized" %in% names(df)) {
  df <- df %>% dplyr::mutate(debt_to_gdp_harmonized = central_gov_debt_pct_gdp)
}

# EU-27 sub-sample for Eurostat EU-SILC health indicator estimation
df_eu <- df %>% dplyr::filter(is_eu27 == TRUE)
stopifnot("EU-27 sub-sample is empty." = nrow(df_eu) > 0)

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
models_list <- list(
  "(1) Log GDP pc (All)"       = m1_gdp_base,
  "(2) Log GDP pc + Health"    = m2_gdp_health,
  "(3) Log GDP pc (EU Health)" = m3_gdp_eu_health,
  "(4) Debt/GDP (All)"         = m4_debt_base,
  "(5) Debt/GDP Interaction"   = m5_debt_interact
)

coef_labels <- c(
  "dependency_ratio_old_age"                                 = "Old-Age Dependency Ratio (% 65+ / 15–64)",
  "log_pop"                                                  = "Log Total Population",
  "chronic_ncd_mortality_30_70_pct"                          = "Premature NCD Mortality 30–70 (%)",
  "infant_mortality_rate"                                    = "Infant Mortality Rate (per 1,000 live births)",
  "eu_chronic_morbidity_pct"                                 = "Self-Reported Chronic Morbidity, EU-SILC (%)",
  "years_lived_with_morbidity_proxy"                         = "Years Lived with Morbidity (LE − HALE)",
  "gdp_pc_growth_pct"                                        = "Real GDP per Capita Growth (%)",
  "dependency_ratio_old_age:chronic_ncd_mortality_30_70_pct" = "Old-Age Dependency × Premature NCD Mortality"
)

table_title <- "Table 3.1: Demographic Ageing, Chronic Morbidity, Economic Output, and Sovereign Debt (EU-27 & OECD, 2000–2023)"

table_notes <- list(
  "Standard errors clustered by country (ISO3) in parentheses. * p < 0.1, ** p < 0.05, *** p < 0.01.",
  "Sample: EU-27 and OECD-38 economies (43 countries), annual panel 2000–2023. All specifications include Country (ISO3) and Year fixed effects; estimates represent within-country conditional associations.",
  "In Model (5), constitutive terms apply at zero on the interacted variable; evaluate marginal effects across observed sample values rather than extrapolating to zero.",
  "Sources: Marco Crapanzano's elaboration on World Bank World Development Indicators (WDI: NY.GDP.PCAP.PP.KD, SP.POP.TOTL, SP.POP.DPND.OL, SH.DYN.NCOM.ZS, SP.DYN.IMRT.IN, GC.DOD.TOTL.GD.ZS), IMF World Economic Outlook (WEO: GGXWDG_NGDP General Government Gross Debt % GDP), Eurostat EU-SILC (hlth_silc_04), and WHO Global Health Observatory (GHO: WHOSIS_000002)."
)

for (ext in c("md", "tex")) {
  modelsummary(
    models_list,
    coef_map = coef_labels,
    stars = c("*" = 0.1, "**" = 0.05, "***" = 0.01),
    gof_omit = "IC|Log|Adj|RMSE",
    title = table_title,
    notes = table_notes,
    output = file.path(out_dir, paste0("table_ch3_panel_regressions.", ext))
  )
}

message("Chapter 3 Econometric Models (v1.0.3) with full institutional source citations successfully exported.")