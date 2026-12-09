# Curriculum, SSD & Empirical Thesis Alignment

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome (`https://economia.web.uniroma1.it/it/health-economics`)  
**Repository:** `Thesis_Ageing_Analysis_R`  
**Cross-Referenced Documents:** `docs/working_index_3.0.md`, `docs/methodological_audit.md`, `docs/research_development_audit_log.md`, `docs/thesis_coding_analysis_roadmap.md`, and the active Python (`05_scripts/`) and R (`03_models/`) codebase.

---

## 1. Overview & Purpose

Population ageing affects demographic structures, late-career cohort composition, public budgets, sovereign debt dynamics, labor supply, sectoral skill structures, health and longevity outcomes, healthcare capacity, and digital readiness. Investigating these interactions empirically across **51 study nations** and **21 Italian NUTS-2 regional/autonomous-province units** (`2025` latest available demographic/cohort wave with 10-year cohort shifts in Chapter 1), Italian NUTS-2 regional panels (`2002–2024` panel; `2002–2023` regional econometrics in Chapter 2), 43 EU-27 and OECD economies (`2000–2024` ingestion / `2000–2023` macro econometrics in Chapter 3), sectoral and cross-national labor markets (`2005–2024` in Chapter 4), digital and healthcare workforce indicators (`2010–2024` in Chapter 5), and cross-pillar synthesis across 18 benchmark economies (Chapter 6) draws directly on the disciplinary foundations of the LM-56 curriculum at Sapienza University of Rome.

This document maps each of the 13 curriculum courses and its associated *Settore Scientifico-Disciplinare* (SSD) to the corresponding datasets, derived indicators, econometric models, tables, figures, and scripts in `Thesis_Ageing_Analysis_R`. To keep the mapping transparent and verifiable, each course section distinguishes between:

* **Implemented Code & Empirical Artifacts:** Datasets, derived metrics, two-way fixed-effects models (`fixest::feols`), regression/summary tables, 600-DPI figures, and scripts present in the repository.
* **Cross-Chapter & Methodological Integration:** How course concepts connect with the six-chapter thesis structure (`docs/working_index_3.0.md`), econometric and validity safeguards (`docs/methodological_audit.md`), and pipeline history (`docs/research_development_audit_log.md`).
* **Scope Boundaries:** Specialized topics within a course syllabus—such as clinical records, patient-level cost-effectiveness ratios, statutory legal texts, or internal hospital accounting—that lie outside the current regional, sectoral, and cross-country panel scope.

---

## 2. Course-by-Course & SSD Mapping

### 2.1 Public Finance of Health Systems (`10596428` — `SECS-P/03`)

**Disciplinary Scope:** Public expenditure and healthcare financing, fiscal sustainability under demographic pressure, sovereign debt dynamics, and resource allocation across levels of government.

**Integration in the Thesis:**
* **Sovereign Fiscal & Debt Panel (Chapter 3):** `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py` produces `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` (`43` EU-27 and OECD economies, `2000–2024` ingestion / `2000–2023` econometrics), constructing `debt_to_gdp_harmonized` from IMF World Economic Outlook general government gross debt (`GGXWDG_NGDP`) with World Bank central government debt (`GC.DOD.TOTL.GD.ZS`) fallback and row-level provenance tags (`debt_source_provenance`).
* **Fiscal & Growth Regressions:** `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R` (`table_ch3_panel_regressions.md` and `.tex`) estimates two-way fixed-effects specifications (`iso3` and `year` fixed effects, country-clustered standard errors) across `log_gdp_pc` and `debt_to_gdp_harmonized`, examining old-age dependency, real GDP per capita growth, and premature non-communicable disease (NCD) mortality (`ages 30–70`), including their interaction.
* **Demographic, Regional & Policy Context (Chapters 1, 2 & 6):** Connects with Chapter 1's cross-national and regional old-age dependency and support-ratio baselines (`ch1_other_demographic_study.py`, `table_ch1_demographic_significance.{csv,md}`), incorporates NUTS-2 regional GDP per capita (PPS) and hospital beds per 100k in `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R` and `02_ch2_italy_regional_visualizations_1.0.0.R`, generates `fig_ch3_dependency_vs_debt.png` and `fig_ch3_sovereign_debt_trajectory.png`, and informs Chapter 6 fiscal trade-offs.

**Scope Boundary:** Evaluates macro-fiscal and regional panels rather than line-item budget execution or individual copayment schedules.

---

### 2.2 Statistics for Health Economics (`10596373` — `SECS-S/01`)

**Disciplinary Scope:** Statistical indicator construction, cohort and subgroup gap measurement, handling missing or survey-based observations, and structured data reporting.

**Integration in the Thesis:**
* **Demographic & Cohort Derived Metrics:** In Chapter 1 (`05_scripts/ch1_demographics/ch1_other_demographic_study.py` and `ch1_age55_64_workforce_study.py`), computes `share_65plus_pct`, `share_80plus_pct`, `old_age_dependency_ratio`, `potential_support_ratio_15_64_per_65plus`, `female_to_male_ratio_65plus`, `share_55_64_total_pct`, `share_55_64_working_pct`, `female_to_male_ratio_55_64`, and 10-year percentage-point shifts (`delta_share_65plus_10y_pp`, `delta_share_55_64_10y_pp`, `delta_share_55_64_working_10y_pp`) across 51 nations and 21 Italian NUTS-2 units (`table_ch1_demographic_significance.{csv,md}`, `table_ch1_age55_64_workforce.{csv,md}`). In Chapter 2, `05_scripts/ch2_italy_regional/italy_regional_ingestion.py` (`2002–2024` panel; `2002–2023` econometrics) reconstructs prime-age (`25–54`) labor-force headcounts (`lf_25_54_ths`) by summing Eurostat `Y25-34 + Y35-44 + Y45-54` (`min_count=1`) and computes `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, and `older_worker_gender_gap_pct`. Across Chapters 3–6, the ingestion and synthesis scripts compute longevity/morbidity differentials (`LE - HALE` and healthy life share), mature (`55+`) and senior (`65+`) employment shares, older-worker training gaps, generational digital skills gaps (`digital_age_gap_pp`), and benchmark comparisons across 18 economies in `05_scripts/ch6_conclusions/conclusions_synthesis.py`.
* **Missing-Wave, Horizon & Cohort Filtering Hygiene:** Preserves missing 10-year cohort horizons and missing biennial Eurostat digital-skills survey waves (`isoc_sk_dskl_i21`) as `NA` rather than interpolating missing years, filters exact Eurostat `ind_type` codes (`Y55_74` vs. `Y25_54`) in Chapter 5 to prevent cross-cohort averaging distortion, and generates codebooks (`*_codebook.csv`, `*_codebook.md`) alongside diagnostic summary CSVs (`*_cross_section_latest.csv`, `*_time_trends.csv`).

**Scope Boundary:** Relies on descriptive indicators, comparative gaps, and fixed-effects panel estimation rather than stochastic micro-simulation or Bayesian survival models.

---

### 2.3 Health Econometrics (`10592238` — `SECS-P/05`)

**Disciplinary Scope:** Longitudinal panel econometrics, two-way fixed effects, clustered variance estimation, collinearity and absorption diagnostics, and disciplined empirical interpretation.

**Integration in the Thesis:**
* **Two-Way Fixed-Effects Specifications:** Implemented via `fixest::feols` and exported via `modelsummary` (`table_ch2_regional_regressions.{md,tex}`, `table_ch3_panel_regressions.{md,tex}`, `table_ch4_workforce_regressions.{md,tex}`, and `table_ch5_tech_health_regressions.{md,tex}`), controlling for unit and time fixed effects with standard errors clustered at the panel unit (`~istat_code`, `~iso3`, or `~geo_code`).
* **Identification & Diagnostic Safeguards:** Explicitly documents collinearity absorption under fixed effects (such as time-invariant macro-area indicators under regional fixed effects), singleton/missing-case counts, small-cluster considerations (`G = 20` regions in Chapter 2; `43` economies in Chapter 3; `17–18` peers in Chapters 4–6), and strict framing of estimates as within-unit conditional associations rather than unconditional causal effects.

**Scope Boundary:** Uses two-way fixed-effects panel regressions rather than instrumental variables (2SLS), regression discontinuity, or event-study designs.

---

### 2.4 Globalization Health and Economic Development (`10592231` — `SECS-P/01`)

**Disciplinary Scope:** Cross-country economic development, PPP output and growth dynamics, demographic-economic linkages, and comparative peer benchmarking.

**Integration in the Thesis:**
* **Cross-National Demographic & Macro Panels (Chapters 1, 3 & 6):** Examines cross-national demographic structures across 51 nations in Chapter 1 (`ch1_nations_pyramids_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py`) and 43 EU-27 and OECD economies (`2000–2024` ingestion / `2000–2023` econometrics) in Chapter 3 across constant-2021 PPP GDP per capita (`NY.GDP.PCAP.PP.KD`), real annual per-capita growth, demographic dependency, and health indicators (`eu_oecd_macro_ingestion.py`, `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, `03_ch3_eu_oecd_visualizations_1.0.0.R`).
* **Regional & International Benchmarks (Chapters 2 & 6):** Contrasts Italian NUTS-2 regional patterns (including Mezzogiorno comparisons) and benchmarks Italy against EU, OECD, G7, and top-quartile peers (`fig_ch6_italy_benchmark_gaps.png`, `fig_ch6_policy_quadrant_retention_digital.png`).

**Scope Boundary:** Focuses on EU-27, OECD, and benchmark economies rather than developing-country trade or balance-of-payments panels.

---

### 2.5 Population Dynamics (`10592243` — `SECS-S/04`)

**Disciplinary Scope:** Demographic age structure, old-age and total dependency ratios, cohort succession, labor-force exit patterns, and longevity/mortality trends.

**Integration in the Thesis:**
* **Demographic Age Pyramids, Dependency & Cohort Structure (Chapters 1–3):** Builds 5-year age-sex pyramids and structural ageing/late-career metrics across 51 nations and 21 Italian NUTS-2 units (`2025` wave) in `05_scripts/ch1_demographics/` (`01_ch1_italy_pyramids_viz_1.0.0.R` through `04_ch1_age55_64_workforce_1.0.0.R`, 17 figures), and tracks total population (`SP.POP.TOTL`), working-age (`SP.POP.1564.TO.ZS`) and `65+` (`SP.POP.65UP.TO.ZS`) shares, total dependency (`SP.POP.DPND`), old-age dependency (`SP.POP.DPND.OL`), regional old-age indices (`fig_ch2_italy_regional_old_age_index.png`), regional employment vs. dependency (`fig_ch2_italy_regional_emp_vs_dependency.png`), and old-age dependency trajectories (`fig_ch3_old_age_dependency_trajectory.png`).
* **Cohort Succession & Late-Career Exit:** Reconstructs prime-age (`25–54`) labor-force totals (`Y25-34 + Y35-44 + Y45-54`) in Chapter 2, evaluates mature (`55+`) and senior (`65+`) employment across NACE Rev. 2 sectors (`lfsa_egan2`) and countries (`lfsi_emp_a`) in Chapter 4, and visualizes workforce replacement ratios (`fig_ch2_italy_workforce_replacement_ratio.png`) and age `60–64` exit step-downs (`fig_ch4_cohort_exit_stepdown_60_64.png`).

**Scope Boundary:** Uses official demographic and labor-force series rather than building a standalone cohort-component population projection model.

---

### 2.6 Information Technologies for Health (`10596374` — `MED/01`)

**Disciplinary Scope:** Digital capabilities, health information systems, and technological readiness in health and ageing societies.

**Integration in the Thesis:**
* **Digital Skills & Age-Cohort Divide (Chapters 5 & 6):** `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py` (`2010–2024`) retrieves Eurostat basic-or-above digital skills (`isoc_sk_dskl_i21`, `indic_is = I_DSK2_BAB`, `unit = PC_IND`) for older adults (`Y55_74`) and prime-age adults (`Y25_54`), computing `digital_age_gap_pp` and analyzing it alongside older-worker employment (`55–64`), adult learning (`trng_lfse_01`), and health capacity in `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, `02_ch5_tech_health_workforce_visualizations_1.0.0.R` (`fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_older_worker_vs_digital_skills.png`), and `fig_ch6_policy_quadrant_retention_digital.png`.

**Scope Boundary:** Examines macro digital-skills indicators and policy/competitiveness implications rather than clinical EHR software engineering or patient-level telemedicine trials.

---

### 2.7 Pharmacoeconomics and Economics of Biopharmaceutical Industry (`10596453` — `SECS-P/03`)

**Disciplinary Scope:** Valuation of health outcomes and healthy life extension, pharmaceutical/biopharmaceutical market dynamics, and resource allocation under budget constraints.

**Integration in the Thesis:**
* **Health-Quality & Healthy-Longevity Assessment (Chapter 3):** Evaluates Healthy Life Expectancy (`WHOSIS_000002`), life expectancy (`SP.DYN.LE00.IN`), the longevity-healthspan gap (`LE - HALE`), healthy life share (`HALE / LE %`), and premature NCD mortality (`SH.DYN.NCOM.ZS`) in `eu_oecd_macro_ingestion.py`, `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, and `03_ch3_eu_oecd_visualizations_1.0.0.R` (`fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png`), highlighting health status during added years of life alongside chronological longevity.

**Scope Boundary:** Does not compute drug-specific cost-effectiveness ratios (ICERs), QALY models, or pharmaceutical pricing/patent regressions.

---

### 2.8 Management of Public and Private Health Companies (`10592239` — `SECS-P/08`)

**Disciplinary Scope:** Organizational and workforce management of public and private healthcare providers, staffing pressures, and service delivery capacity.

**Integration in the Thesis:**
* **Healthcare Workforce & Bed Capacity:** Tracks practicing nurses (`hlth_rs_prsns`), hospital beds (`hlth_rs_bdsrg`), and regional hospital beds per 100k (`fig_ch2_italy_hospital_beds_vs_ageing.png`, `fig_ch5_practicing_nurses_per_100k.png`, and Chapter 5/6 regressions), alongside NACE Rev. 2 employment (`lfsa_egan2`, including human health and social work `Q`, public administration `O`, education `P`, manufacturing `C`, construction `F`, trade `G`, and ICT `J`) and adult training (`trng_lfse_01`) in Chapter 4 (`fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_older_worker_training_gap.png`).

**Scope Boundary:** Analyzes regional, sectoral, and cross-national workforce/capacity indicators rather than internal hospital financial statements, DRG audits, or facility-level shift schedules.

---

### 2.9 Regulations of Health Services and Pharmaceutical Markets (`10592236` — `IUS/05`)

**Disciplinary Scope:** Legal, institutional, and regulatory rules governing healthcare organization, market governance, and public-private arrangements.

**Integration in the Thesis:**
* **Institutional & Policy Context (Chapters 2, 5 & 6):** Informs how regional and cross-national differences—such as sub-national governance in Italy, labor-market and training institutions, and Chapter 6's policy roadmap (`conclusions_synthesis.py`, `02_ch6_policy_roadmap_visualization_1.0.0.R`, `fig_ch6_integrated_policy_roadmap.png`)—are interpreted within institutional constraints.

**Scope Boundary:** Treats legal and regulatory frameworks as interpretive and policy context rather than coding statutory provisions as econometric variables.

---

### 2.10 Performance Evaluation (`10592234` — `SECS-P/07`)

**Disciplinary Scope:** Indicator selection, comparative performance measurement, peer and top-quartile benchmarking, and policy/program evaluation.

**Integration in the Thesis:**
* **Cross-Pillar Benchmarking & Synthesis (Chapter 6):** `05_scripts/ch6_conclusions/conclusions_synthesis.py` consolidates Chapter 4 and Chapter 5 indicators across 18 economies (`ch6_draghi_thesis_panel.csv`, `table_ch6_draghi_thesis_synthesis.csv` and `.md`), comparing Italy against EU & OECD peers, all peers, and top-quartile benchmarks across retention, training, digital skills, and health capacity (`fig_ch6_italy_benchmark_gaps.png`, `fig_ch6_policy_quadrant_retention_digital.png`, `fig_ch6_integrated_policy_roadmap.png`).

**Scope Boundary:** Performs comparative benchmarking and fixed-effects panel analysis rather than quasi-experimental evaluation of a single policy reform.

---

### 2.11 Health Economics and Policy (`10592232` — `SECS-P/02`)

**Disciplinary Scope:** Core economic analysis of health and human-capital trade-offs, resource allocation under scarcity, and public policy design.

**Integration in the Thesis:**
* **Integrative Backbone Across Chapters 1–6:** Connects demographic ageing and late-career cohort weights (Chapter 1), health status, older-worker labor retention (`55–64`), lifelong learning (`trng_lfse_01`), digital skills (`55–74` vs. `25–54`), and healthcare workforce/bed capacity across the econometric models (`03_models/ch*/01_*`, `02_*`) and Chapter 6's synthesis and policy roadmap (`05_scripts/ch6_conclusions/`, `03_models/ch6_conclusions/`).

**Scope Boundary:** Focuses on macro, regional, and sectoral empirical evidence and policy synthesis rather than structural estimation of individual insurance demand or moral hazard.

---

### 2.12 Hygiene and Epidemiology (`10592233` — `MED/42`)

**Disciplinary Scope:** Population health epidemiology, disease burden indicators, mortality and morbidity metrics, and preventive public-health perspectives.

**Integration in the Thesis:**
* **Epidemiological & Health-Expectancy Indicators (Chapter 3):** Integrates premature chronic NCD mortality (`SH.DYN.NCOM.ZS`, ages `30–70`), infant mortality (`SP.DYN.IMRT.IN`), life expectancy (`SP.DYN.LE00.IN`), Healthy Life Expectancy (`WHOSIS_000002`), and Eurostat EU-SILC / Healthy Life Years (`hlth_silc_04`, `hlth_hlye`) in `eu_oecd_macro_ingestion.py`, `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, and `03_ch3_eu_oecd_visualizations_1.0.0.R` (`fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png`), contrasting objective mortality/longevity metrics with self-reported survey morbidity and accounting for mortality selection dynamics.

**Scope Boundary:** Uses aggregate population-level mortality, life-expectancy, and health-expectancy series rather than clinical cohort follow-up or laboratory/environmental surveillance.

---

### 2.13 Stata Laboratory (`AAF2152` — `-`)

**Disciplinary Scope:** Reproducible quantitative scripting, data cleaning and reshaping, tabular and graphical output automation, and structured empirical reporting.

**Integration in the Thesis:**
* **Reproducible Bilingual Pipeline:** Translates structured empirical scripting into a modular Python (`3.14` in `.venv` via `pip` and `pyproject.toml`, linted with `ruff`) and R (`4.6.2`) workflow (`05_scripts/*.py`, `03_models/**/*.R`, `03_models/wb_style_theme.R`, `05_scripts/wb_style_viz.py`, `assets/repository_commands_pipeline_reference.md`) that maintains immutable raw extracts (`01_data_raw/`), harmonized panels and codebooks (`02_data_processed/`), `fixest` regression tables (`.md` and `.tex`), and 41 600-DPI PNG figures (`04_outputs/`).

**Scope Boundary:** Implements the empirical pipeline in Python and R rather than Stata `.do` scripts.

---

## 3. Summary Cross-Reference: Chapters, Audits, Courses & SSDs

| Thesis Chapter (`working_index_3.0.md`) | Key Pipeline & Audit Artifacts (`methodological_audit.md` & `research_development_audit_log.md`) | Courses & SSDs Engaged |
| :--- | :--- | :--- |
| **Ch. 1: Introduction** (`2025` wave; 51 nations & 21 Italian NUTS-2 units) | `ch1_*_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py`, `01_ch1_*` through `04_ch1_*` visualizations, `table_ch1_demographic_significance.{csv,md}`, `table_ch1_age55_64_workforce.{csv,md}`, 17 600-DPI figures | `Population Dynamics` (`SECS-S/04`), `Health Economics and Policy` (`SECS-P/02`), `Globalization Health and Economic Development` (`SECS-P/01`), `Statistics for Health Economics` (`SECS-S/01`) |
| **Ch. 2: Ageing Population in Italy – A Micro Perspective** (`2002–2024` panel; `2002–2023` econometrics, 20 NUTS-2 regions) | `italy_regional_ingestion.py`, `01_ch2_italy_regional_econometrics_1.0.0.R`, `02_*` & `03_*` visualizations, `table_ch2_regional_regressions.{md,tex}`, 8 600-DPI figures | `Population Dynamics` (`SECS-S/04`), `Health Econometrics` (`SECS-P/05`), `Statistics for Health Economics` (`SECS-S/01`), `Public Finance of Health Systems` (`SECS-P/03`), `Management of Public and Private Health Companies` (`SECS-P/08`), `Health Economics and Policy` (`SECS-P/02`) |
| **Ch. 3: Ageing Populations: Regional and Global Perspectives** (`2000–2024` ingestion / `2000–2023` econometrics, 43 EU-27 & OECD economies) | `eu_oecd_macro_ingestion.py`, `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, `03_ch3_eu_oecd_visualizations_1.0.0.R`, `table_ch3_panel_regressions.{md,tex}`, 5 600-DPI figures | `Public Finance of Health Systems` (`SECS-P/03`), `Globalization Health and Economic Development` (`SECS-P/01`), `Hygiene and Epidemiology` (`MED/42`), `Pharmacoeconomics and Economics of Biopharmaceutical Industry` (`SECS-P/03`), `Health Econometrics` (`SECS-P/05`), `Statistics for Health Economics` (`SECS-S/01`), `Population Dynamics` (`SECS-S/04`) |
| **Ch. 4: Workforce Challenges in Ageing Systems** (`2005–2024`, NACE Rev. 2 & EU/OECD peers) | `workforce_ageing_ingestion.py`, `01_ch4_workforce_ageing_econometrics_1.0.0.R`, `02_ch4_workforce_ageing_visualizations_1.0.0.R`, `table_ch4_workforce_regressions.{md,tex}`, 4 600-DPI figures | `Population Dynamics` (`SECS-S/04`), `Health Econometrics` (`SECS-P/05`), `Statistics for Health Economics` (`SECS-S/01`), `Management of Public and Private Health Companies` (`SECS-P/08`), `Health Economics and Policy` (`SECS-P/02`) |
| **Ch. 5: Economic and Technological Innovations for Ageing Systems** (`2010–2024`, digital skills, retention, training & health capacity) | `tech_health_workforce_ingestion.py`, `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, `02_ch5_tech_health_workforce_visualizations_1.0.0.R`, `table_ch5_tech_health_regressions.{md,tex}`, 4 600-DPI figures | `Information Technologies for Health` (`MED/01`), `Management of Public and Private Health Companies` (`SECS-P/08`), `Health Econometrics` (`SECS-P/05`), `Statistics for Health Economics` (`SECS-S/01`), `Health Economics and Policy` (`SECS-P/02`) |
| **Ch. 6: Conclusion** (Synthesis across 18 benchmark economies, Draghi parallel & policy roadmap) | `conclusions_synthesis.py`, `01_ch6_conclusions_visualizations_1.0.0.R`, `02_ch6_policy_roadmap_visualization_1.0.0.R`, `table_ch6_draghi_thesis_synthesis.{csv,md}`, 3 600-DPI figures + audit & reference docs | `Performance Evaluation` (`SECS-P/07`), `Health Economics and Policy` (`SECS-P/02`), `Regulations of Health Services and Pharmaceutical Markets` (`IUS/05`), `Globalization Health and Economic Development` (`SECS-P/01`), `Public Finance of Health Systems` (`SECS-P/03`), `Stata Laboratory` (`AAF2152`) |
```[cite: 21, 22, 23, 24, 27, 30, 31]