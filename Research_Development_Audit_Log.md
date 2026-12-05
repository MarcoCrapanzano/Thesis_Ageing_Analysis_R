# Methodological & Reproducibility Audit Log
**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Architecture:** Reproducible Multi-Language Analytical Pipeline (Python & R)  
**License:** Apache License, Version 2.0  

---

## 1. Executive Summary & Governance Architecture

This document provides thesis supervisors and the examination commission with a transparent audit trail of the data engineering, econometric modeling, and publication standards governing the empirical chapters of this Master's thesis.

### Core Engineering & Reproducibility Principles
* **Strict Separation of Concerns:**
  * `01_Data/` — Immutable raw snapshots retrieved directly from institutional APIs (never modified in place).
  * `02_Data_Wrangle/` — Cleaned, harmonized analytical panels accompanied by machine-readable variable codebooks.
  * `03_Models/` — Econometric specifications (`fixest`) and publication visualization scripts (`ggplot2`/`ragg`).
  * `04_Outputs/` — Final regression tables (`.md`, `.tex`) and 600-DPI figures (`.png`).
  * `05_Scripts/` — Modular API ingestion and synthesis pipelines (with superseded iterations isolated in `past_versions/`).
* **Cross-Language Specialization:** Python (`3.14`, `.venv`) executes institutional API extraction, harmonization, synthesis, and metadata provenance logging; R (`4.6.2`) executes panel econometrics and macOS CoreText-rendered publication graphics.
* **Version Control & Provenance:** Developed under a trunk-based Git workflow (`main` with isolated `dev` feature branches), with every dataset, regression table, and figure carrying row-level institutional source tracking and explicit attribution to **Marco Crapanzano**.

---

## 2. Chapter 2 Audit: Italy Regional Micro-Perspective & Workforce Ageing

### 2.1 Regional Panel & Cohort Workforce Expansion
* **Active Ingestion Pipeline:** `05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py` (archived `1.0.0.py` to `past_versions/`)
* **Regional Econometrics:** `03_Models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R` (`istat_code` + `year` two-way fixed effects with region-clustered standard errors across Italy's 20 regions, `2002–2023`, exporting `table_ch2_regional_regressions.md` and `.tex`)
* **Regional & Workforce Visualizations (`04_Outputs/ch2_italy_regional/`, 600-DPI PNG via `wb_style_theme.R` and `ragg`):**
  * Baseline regional suite (`02_ch2_italy_regional_visualizations_1.0.0.R`): `fig_ch2_italy_regional_old_age_index.png`, `fig_ch2_italy_regional_emp_vs_dependency.png`, `fig_ch2_italy_macro_area_trajectories.png`, `fig_ch2_italy_hospital_beds_vs_ageing.png`.
  * Workforce ageing suite (`03_ch2_italy_workforce_ageing_viz_1.0.0.R`): `fig_ch2_italy_mature_workforce_trajectory.png`, `fig_ch2_italy_workforce_replacement_ratio.png`, `fig_ch2_italy_older_worker_gender_gap.png`, `fig_ch2_italy_upskilling_vs_mature_workforce.png`, incorporating regional cohort labor-force headcounts (`lf_15_24_ths`, `lf_25_54_ths`, `lf_55_64_ths`, `lf_15_64_ths`), `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, gender gaps in `55–64` employment, and adult lifelong learning (`lifelong_learning_25_64_pct`).

---

## 3. Chapter 3 Audit: Cross-National Macro & Health Analysis (EU-27 & OECD)

### 3.1 Data Ingestion, Harmonization & Provenance
* **Active Pipeline:** `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.5.py`
* **Master Panel Output:** `02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv` (`43` EU-27 and OECD-38 economies, `2000–2024`, `32` variables)
* **Variable Registry:** `02_Data_Wrangle/ch3_eu_oecd_codebook.csv` & `ch3_eu_oecd_codebook.md` (mapping every variable to exact institutional codes, units, and UTC retrieval timestamps)

| Analytical Domain | Institutional Source | Exact Indicator Codes | Harmonization & Derived Metrics |
| :--- | :--- | :--- | :--- |
| **Demographics & Dependency** | World Bank WDI | `SP.POP.TOTL`, `SP.POP.1564.TO.ZS`, `SP.POP.65UP.TO.ZS`, `SP.POP.DPND`, `SP.POP.DPND.OL` | Cohort headcounts, total & old-age dependency ratios, annual demographic change |
| **Macroeconomic Output** | World Bank WDI | `NY.GDP.MKTP.CD`, `NY.GDP.PCAP.PP.KD` | Constant 2021 PPP GDP per capita and real annual per-capita growth (`gdp_pc_growth_pct`) |
| **Sovereign Debt** | IMF WEO & World Bank WDI | `GGXWDG_NGDP` (primary), `GC.DOD.TOTL.GD.ZS` (fallback) | Unified `debt_to_gdp_harmonized` with row-level `debt_source_provenance` tags |
| **Longevity & Healthspan** | World Bank WDI & WHO GHO | `SP.DYN.LE00.IN`, `WHOSIS_000002` (HALE) | Morbidity gap (`LE - HALE`) and healthy life share (`HALE / LE %`) |
| **Chronic Morbidity & Mortality** | World Bank WDI & Eurostat EU-SILC | `SH.DYN.NCOM.ZS`, `SP.DYN.IMRT.IN`, `hlth_silc_04`, `hlth_hlye` | Premature NCD mortality (`ages 30–70`), infant mortality, and EU self-reported morbidity |

---

### 3.2 Econometric Specifications & Key Empirical Findings
* **Active Model Script:** `03_Models/02_ch3_eu_oecd_panel_econometrics_1.0.3.R`
* **Regression Outputs:** `04_Outputs/ch3_eu_oecd/table_ch3_panel_regressions.md` & `table_ch3_panel_regressions.tex`
* **Estimator:** Two-way fixed effects (`iso3` country + `year` FE) via `fixest::feols` with standard errors clustered at the country level.

| Specification | Dependent Variable | Sample & Fit | Key Findings & Thesis Interpretation |
| :--- | :--- | :--- | :--- |
| **Models 1–3** *(Growth Channel)* | $\ln(\text{GDP per capita}_{\text{PPP}})$ | EU-27 & OECD ($N = 946$, $R^2_{\text{Within}} = 0.383$); EU-27 ($N = 428$) | Chronological old-age dependency (`0.001`) exerts no direct drag on output once health quality is controlled for. Instead, **premature chronic NCD mortality (`-0.029**`, $SE = 0.014$)** and infant mortality (`-0.035***`) drive within-country output losses (~2.9% higher GDP per capita per 1 pp reduction in premature NCD mortality). EU-SILC self-reported morbidity (`0.001`) is statistically indistinguishable from zero, highlighting cross-national reporting heterogeneity. |
| **Models 4–5** *(Fiscal Channel)* | General Government Gross Debt (% GDP) | EU-27 & OECD ($N = 978$, $R^2 = 0.891$; $N = 892$, $R^2 = 0.897$) | A 1 pp rise in old-age dependency increases Debt-to-GDP by **`+2.690***` pp** ($SE = 0.909$), partially offset by real GDP per capita growth (`-0.478*` to `-0.681**`). Premature NCD mortality (`30–70`) adds strong fiscal pressure (`+5.079***`), while its negative interaction with dependency (`-0.141*`) reflects a **mortality selection effect**. |

---

### 3.3 Publication Visualization Standards (World Bank DECDG Compliance)
* **Active Style & Plotting Scripts:** `03_Models/wb_style_theme.R` & `03_Models/03_ch3_eu_oecd_visualizations_1.0.0.R`
* **Visual Governance:**
  * **Typography & Rendering:** Project-bundled static TrueType fonts (`assets/fonts/Inter-*.ttf`, `JetBrainsMono-Bold.ttf`) shaped via macOS CoreText/HarfBuzz (`ragg::agg_png`) and exported as **600-DPI Ultra-HD PNGs**.
  * **Colorblind-Safe Palette:** World Bank DECDG palette (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` Crimson highlight for Italy) paired with `ggrepel` collision-free labeling, top-aligned horizontal legends, and dynamic source-year provenance (`wb_year_span()` and `wb_source_caption()`).

| Figure Artifact (`04_Outputs/ch3_eu_oecd/`) | Chart Type & Analytical Scope |
| :--- | :--- |
| `fig_ch3_dependency_vs_debt.png` | Cross-sectional bubble scatter (`2020–2023`, 20 major benchmark economies) relating total age dependency, sovereign debt-to-GDP, and 65+ population share. |
| `fig_ch3_old_age_dependency_trajectory.png` | Standalone longitudinal trajectory (`2000–2023`) benchmarking Italy (`ITA`) against G7 peers (`JPN`, `DEU`, `FRA`, `USA`) and the `EU-27 Average`. |
| `fig_ch3_sovereign_debt_trajectory.png` | Standalone longitudinal trajectory (`2000–2023`) tracking general government gross debt (% GDP) across Italy, G7 peers, and the `EU-27 Average`. |
| `fig_ch3_le_vs_hale_gap.png` | Ranked dumbbell chart comparing Total Life Expectancy (`LE`) and Healthy Life Expectancy (`HALE`) with morbidity gap annotations (`+XX.Xy`) across all 43 economies. |
| `fig_ch3_ncd_vs_healthy_share.png` | Cross-sectional scatter (`20 major economies`) linking premature chronic NCD mortality (`ages 30–70`) to healthy longevity share (`HALE / LE %`). |

---

## 4. Chapter 4 Audit: Sectoral & Cross-National Workforce Ageing

* **Ingestion Pipeline:** `05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py` (`2005–2024` across Italy, EU-27/EEA, and OECD comparators using Eurostat LFS `lfsa_egan2`, `lfsi_emp_a`, and adult learning `trng_lfse_01` across NACE Rev. 2 sectors `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`, with `01_ch4_workforce_ageing_ingestion_1.0.0.py` verified against `HEAD` after accidental modification).
* **Econometric Models:** `03_Models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R` (fixed-effects specifications with country-clustered standard errors exporting `table_ch4_workforce_regressions.md` and `.tex`).
* **600-DPI Visualizations (`03_Models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`):** `fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, and `fig_ch4_older_worker_training_gap.png`.

---

## 5. Chapter 5 Audit: Technological & Healthcare Workforce Ageing

* **Ingestion Pipeline:** `05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py` (`2010–2024` across Italy, EU-27/EEA, and OECD comparators covering Eurostat `isoc_sk_dskl_i21` disaggregated explicitly via `ind_type` `Y55_74` vs. `Y25_54` with `indic_is = I_DSK2_BAB` and `unit = PC_IND`, alongside `hlth_rs_prsns`, `hlth_rs_bdsrg`, `lfsi_emp_a`, and `trng_lfse_01`). Filtering on exact `ind_type` codes resolved an earlier duplicate-value aggregation defect where both age cohorts had averaged identical rows, restoring distinct cohort percentages and percentage-point age gaps (`digital_age_gap_pp`).
* **Econometric Models:** `03_Models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R` (two-way country and year fixed-effects regressions with country-clustered standard errors exporting `table_ch5_tech_health_regressions.md` and `.tex`).
* **600-DPI Visualizations (`03_Models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R`):** `fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_practicing_physicians_per_100k.png`, and `fig_ch5_older_workforce_vs_digital_skills.png`.

---

## 6. Chapter 6 Audit: Conclusions, Draghi Competitiveness Parallel & Policy Agenda

* **Synthesis Pipeline:** `05_Scripts/ch6_conclusions/01_ch6_conclusions_synthesis_1.0.0.py` (consolidates harmonized Chapter 4 and Chapter 5 indicators into `ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv`, and `table_ch6_draghi_thesis_synthesis.csv`/`.md`, comparing Italy against EU & OECD peers, all peers, and top-quartile benchmarks).
* **600-DPI Visualizations (`03_Models/ch6_conclusions/`):** `fig_ch6_policy_quadrant_retention_digital.png` and `fig_ch6_italy_benchmark_gaps.png` via `01_ch6_conclusions_visualizations_1.0.0.R`, plus `fig_ch6_integrated_policy_roadmap.png` *(Scheduled — Author's synthesis)* via `02_ch6_policy_roadmap_visualization_1.0.0.R`.
* **Analytical & Policy Framing:** Connects empirical findings on demographic ageing, labor retention (`55–64`), adult training (`55–64`), generational digital skills divides (`55–74` vs. `25–54`), and healthcare capacity to Mario Draghi's 2024 competitiveness report (*The Future of European Competitiveness*), emphasizing growth-accounting/fiscal constraints, skill-biased technological change, care-sector bottlenecks, differentiated sub-national implementation, identification boundaries, and targeted policy recommendations.
* **Synthesis & Policy Roadmap (`6.1–6.3` Integrated Policy & Implementation Matrix):** Sequences concrete actions across **Short-Term (1–2y)**, **Medium-Term (3–5y)**, and **Long-Term (5–10y)** horizons across **Fiscal Stabilization**, **Workforce Retention & Wellbeing**, and **Age-Tech Scaling**.

---

## 7. Development Milestone Summary

| Phase | Milestone | Status |
| :--- | :--- | :--- |
| **Phases 1–2** | Repository directory architecture, Apache 2.0 governance, and isolated Python/R environments | Completed |
| **Phases 3–6** | Multi-source API ingestion (World Bank, WHO, IMF, Eurostat) and two-way FE panel econometrics (`Models 1–5`) | Completed |
| **Phases 7–8** | Trunk-based Git worktree workflow, row-level provenance tags, and machine-readable codebooks | Completed |
| **Phases 9–14** | World Bank DECDG visual standards, `assets/fonts/` typography bundling, R/`ragg` 600-DPI migration, source-year captions, and `past_versions/` archiving | Completed |
| **Phases 15–18** | Chapters 2, 4, 5, and 6 ingestion, econometrics, 600-DPI visualizations, and Draghi–Thesis policy synthesis | Completed |
| **Phase 19** | Chapter 6 Synthesis & Policy Roadmap (`6.1–6.3` Integrated Policy & Implementation Matrix & `fig_ch6_integrated_policy_roadmap.png`) | Scheduled |