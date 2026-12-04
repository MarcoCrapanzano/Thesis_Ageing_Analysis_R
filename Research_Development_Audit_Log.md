# Research & Development Audit Log (`Review.md`)

**Project Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Repository Architecture:** Reproducible Multi-Language Analytical Pipeline (Python & R)  
**License:** Apache License, Version 2.0  

---

## Executive Purpose

This document serves as an official methodological audit log and development chronicle. It is maintained to provide thesis supervisors, academic committees, and prospective industry reviewers with a transparent record of the research workflow, software engineering standards, data provenance, and analytical milestones achieved throughout the execution of this Master's thesis.

---

## Chronological Development & Methodological Log

### Phase 1: Repository Architecture & Governance Setup
* **Date:** December 4, 2026
* **Objective:** Establish a modular, reproducible directory hierarchy adhering to empirical research and data science best practices.
* **Actions Completed:**
  * Initialized the core repository structure separating raw inputs, wrangled datasets, statistical models, publication outputs, and execution scripts:
    * `01_Data/` — Immutable raw data extracts from institutional APIs.
    * `02_Data_Wrangle/` — Harmonized, cleaned, and merged analytical panels.
    * `03_Models/` — Econometric specifications and serialized model objects.
    * `04_Outputs/` — High-resolution visualizations and regression tables.
    * `05_Scripts/` — Modular ingestion and preprocessing pipelines.
  * Added open-source governance and comprehensive project documentation via `LICENSE` (Apache 2.0) and `README.md`.
  * Integrated structural research blueprints (`Marco_Crapanzano-Working_Index_3.0.md` and `Thesis_Coding_Analysis_Roadmap.md`) to ensure direct traceability between theoretical thesis chapters and empirical code artifacts.

---

### Phase 2: Computational Environment Configuration
* **Date:** December 4, 2026
* **Objective:** Configure an isolated, deterministic Python virtual environment (`.venv`) capable of querying international statistical APIs and performing exploratory data visualization.
* **Actions Completed:**
  * Created `Environment_Setup.md` to document dependency management and environment reproducibility.
  * Upgraded package management tooling and installed core data science, econometric, and institutional API libraries (`pandas`, `numpy`, `wbgapi`, `requests`, `pycountry`, `eurostat`, `matplotlib`, `seaborn`) within the project's dedicated virtual environment:

```bash
# Package manager upgrade & core analytical dependencies
pip install --upgrade pip
pip install pandas numpy wbgapi requests pycountry matplotlib seaborn

# Isolated virtual environment (.venv) provisioning with Eurostat API integration
.venv/bin/pip install pandas numpy wbgapi requests eurostat matplotlib seaborn
```

---

### Phase 3: Cross-National Data Ingestion & Harmonization (Chapter 3)
* **Date:** December 4, 2026
* **Objective:** Automate the extraction and harmonization of demographic, macroeconomic, fiscal, quality-of-life, mortality, and chronic morbidity indicators across EU-27 and OECD-38 economies (`2000–2024`).
* **Actions Completed:**
  * Developed and executed `05_Scripts/01_ch3_eu_oecd_macro_ingestion.py`.
  * Retrieved raw institutional datasets from the World Bank World Development Indicators (WDI) API and the World Health Organization (WHO) Global Health Observatory (GHO) OData API, archiving immutable snapshots for auditability:
    * `01_Data/ch3_eu_oecd/wb_eu_oecd_raw.csv`
    * `01_Data/ch3_eu_oecd/who_hale_raw.csv`
  * Computed derived demographic cohorts, sovereign debt harmonizations, and morbidity burden proxies (Life Expectancy minus Healthy Life Expectancy), exporting the analysis-ready longitudinal dataset:
    * `02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv`

---

### Phase 4: Panel Econometric Modeling Architecture (Chapter 3)
* **Date:** December 4, 2026
* **Objective:** Bridge the Python data-wrangling pipeline with R's econometric ecosystem to estimate causal and structural relationships between demographic ageing, chronic disease burden, economic growth, and fiscal sustainability.
* **Actions Completed:**
  * Authored the companion econometric script `03_Models/02_ch3_eu_oecd_panel_econometrics.R`.
  * Implemented two-way fixed-effects (`iso3 + year`) panel regression specifications with country-clustered standard errors (`fixest::feols`) evaluating log GDP per capita and general government debt-to-GDP trajectories across EU-27 and OECD cohorts, configured for automated export via `modelsummary`.

---

## Quality Assurance & Reproducibility Standards

* **Separation of Concerns:** Raw institutional data (`01_Data/`) is never overwritten; all transformations occur programmatically via version-controlled scripts into `02_Data_Wrangle/`.
* **Cross-Language Interoperability:** Python handles API ingestion, JSON/OData parsing, and multi-source merging, while R executes panel econometrics and publication-grade statistical reporting.
* **Version Control Discipline:** Iterative development is isolated within feature branches (`dev`) with atomic commits documenting each structural and analytical milestone.

### Phase 5: R Econometric Environment Provisioning & Troubleshooting (`2026-12-04`)

* **Runtime Environment:** R `4.6.2` (`2026-10-29`, *"Diversified Portfolio"*) on `aarch64-apple-darwin23` (Apple Silicon macOS) via RStudio Desktop.
* **Primary Econometric Packages Installed:**
  * `tidyverse` (`2.0.0`, attaching `dplyr 1.2.1`, `readr 2.2.0`, `ggplot2 4.0.3`, `tidyr 1.3.2`, `purrr 1.2.2`, `stringr 1.6.0`, `tibble 3.3.1`, `lubridate 1.9.5`, `forcats 1.0.1`)
  * `fixest` (high-dimensional two-way fixed effects and clustered standard errors)
  * `modelsummary` (`2.6.0`, with core table rendering engines `tinytable 0.19.0`, `insight 1.7.0`, `parameters 0.31.0`, `performance 0.20.0`)
* **Dependency Resolution & Troubleshooting Notes:**
  * *Issue 1 (CRAN Download Timeout):* Initial automated installation with `dependencies = TRUE` triggered recursive downloads of heavy optional Bayesian/network suites (`rstan`, `brms`, `igraph`, `V8`), resulting in a 60-second `libcurl` timeout on 4 optional packages (`igraph 2.3.4`, `V8 8.3.0`, `fastglm 0.1.4`, `RTMB 2.0`).
  * *Resolution 1:* Increased R download timeout (`options(timeout = 300)`) and restricted automated dependency resolution to core required imports (`dependencies = NA`), ensuring fast, deterministic builds without unused optional dependencies.
  * *Issue 2 (Schema Alignment):* Version `1.0.1` of `02_ch3_eu_oecd_panel_econometrics.R` referenced `eu_chronic_morbidity_pct` (from the Eurostat EU-SILC extension) prior to regenerating the v2 CSV panel.
  * *Resolution 2:* Released `03_Models/02_ch3_eu_oecd_panel_econometrics_1.0.2.R` with defensive column checks that automatically utilize `eu_chronic_morbidity_pct` and `debt_to_gdp_harmonized` when present, while gracefully falling back to `years_lived_with_morbidity_proxy` and `central_gov_debt_pct_gdp` if executed against the baseline World Bank/WHO panel.