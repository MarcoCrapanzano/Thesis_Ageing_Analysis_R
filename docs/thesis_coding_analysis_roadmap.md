# Thesis Coding & Analysis Roadmap

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* (LM-56, Sapienza University of Rome)  
**Author:** Marco Crapanzano  
**Purpose:** This document maps the empirical chapters of the thesis (`docs/working_index_3.0.md`) directly to the bilingual Python & R repository architecture (`01_data_raw/` through `05_scripts/`). It serves as a verified blueprint ensuring every empirical claim, regression/summary table, and 600-DPI figure in the manuscript is backed by reproducible, provenance-tracked code.

---

## Repository & Naming Conventions

To maintain strict separation of concerns, PEP 8 compliance, and end-to-end provenance across Python ingestion and R modeling, the repository enforces the following structure:

- **`01_data_raw/`**: Immutable institutional API extracts archived by chapter (`ch1_demographics/`, `ch2_italy_regional/`, `ch3_eu_oecd/`, `ch4_workforce_ageing/`, `ch5_tech_health_workforce/`, `ch6_conclusions/`), never overwritten in place.
- **`02_data_processed/`**: Harmonized longitudinal and cross-sectional analytical panels (`*_panel.csv`, `*_latest.csv`) paired with machine- and human-readable variable registries (`*_codebook.csv` and `*_codebook.md`).
- **`03_models/`**: Shared World Bank DECDG visual theme (`wb_style_theme.R`), two-way fixed-effects R econometric scripts (`fixest::feols`, `modelsummary`), and 600-DPI `ragg` visualization scripts (`*_1.0.x.R`), with superseded iterations isolated in `past_versions/`.
- **`04_outputs/`**: Publication-ready regression and synthesis tables (`table_ch*.md`, `.tex`, `.csv`), summary diagnostic CSVs, and standalone 600-DPI PNG figures (`fig_ch*.png`) organized by chapter.
- **`05_scripts/`**: PEP 8 `snake_case` Python API ingestion, demographic/cohort study, and cross-chapter synthesis modules (`ch1_*`, `italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`), plus `wb_style_viz.py` and `past_versions/`.
- **`docs/` & `assets/`**: Commission roadmap (`docs/thesis_coding_analysis_roadmap.md`), audit log (`docs/research_development_audit_log.md`), methodological audit (`docs/methodological_audit.md`), empirical findings (`docs/empirical_findings/`), working index (`docs/working_index_3.0.md`), static typography (`assets/fonts/`), and CLI reference (`assets/repository_commands_pipeline_reference.md`).

---

## Chapter-by-Chapter Empirical Architecture

### Chapter 1: Introduction *(Demographic Scope, Structural Significance, & Late-Career Cohort Baseline)*
*Establishes the empirical demographic scope across **51 study nations** (`EU & OECD`, `EU Only`, `OECD Only`, `Global Comparator`) and **21 Italian NUTS-2 regional/autonomous-province units** (`2025` latest available wave with 10-year cohort shifts), alongside the multidisciplinary research framework bridging Chapters 2–6.*

- **1.1 – 1.4. Scope, Structural Ageing Significance, Late-Career Cohort (`55–64`) Baseline, & Methodological Framework**
  - **Demographic Pyramids, Structural Significance, & `55–64` Cohort Ingestion (`05_scripts/ch1_demographics/`):**
    - `ch1_italy_pyramids_ingestion.py`: Extracts Eurostat/ISTAT NUTS-2 5-year age-sex distributions (`demo_r_pjangroup`) across all 21 Italian regional and autonomous-province units (`North-West`, `North-East`, `Center`, `South & Islands`).
    - `ch1_nations_pyramids_ingestion.py`: Harmonizes Eurostat (`demo_pjan`) and World Bank WDI 5-year cohort series across 51 study nations.
    - `ch1_other_demographic_study.py`: Computes `share_65plus_pct`, `share_80plus_pct`, `old_age_dependency_ratio`, `potential_support_ratio_15_64_per_65plus`, `female_to_male_ratio_65plus`, and 10-year `65+` percentage-point changes (`delta_share_65plus_10y_pp`) without interpolating missing horizons.
    - `ch1_age55_64_workforce_study.py`: Aggregates the `55–64` (`Y55-59` + `Y60-64`) late-career bracket relative to total population (`share_55_64_total_pct`) and `15–64` working-age population (`share_55_64_working_pct`), `female_to_male_ratio_55_64`, and 10-year `55–64` shifts across all 72 study units (`51` nations + `21` Italian NUTS-2 units).
    - **Outputs:** `02_data_processed/ch1_demographics/` panels & codebooks, plus `04_outputs/ch1_demographics/` (`ch1_italy_pyramid_latest.csv`, `ch1_nations_pyramid_latest.csv`, `ch1_demographic_significance_latest.csv`, `ch1_age55_64_workforce_latest.csv`, `table_ch1_demographic_significance.csv`/`.md`, and `table_ch1_age55_64_workforce.csv`/`.md`).
  - **600-DPI Demographic & Late-Career Visualizations (`03_models/ch1_demographics/` — 17 Figures):**
    - **Italian NUTS-2 Population Pyramids (`01_ch1_italy_pyramids_viz_1.0.0.R`, 4 figures):**
      - `04_outputs/ch1_demographics/fig_ch1_italy_pyramids_part1_oldest.png`
      - `04_outputs/ch1_demographics/fig_ch1_italy_pyramids_part2_upper_mid.png`
      - `04_outputs/ch1_demographics/fig_ch1_italy_pyramids_part3_lower_mid.png`
      - `04_outputs/ch1_demographics/fig_ch1_italy_pyramids_part4_youngest.png`
    - **Cross-National Population Pyramids (`02_ch1_nations_pyramids_viz_1.0.0.R`, 3 figures):**
      - `04_outputs/ch1_demographics/fig_ch1_nations_oldest_profiles_pyramids.png`
      - `04_outputs/ch1_demographics/fig_ch1_nations_youngest_profiles_pyramids.png`
      - `04_outputs/ch1_demographics/fig_ch1_nations_extended_18_pyramids.png`
    - **Structural `65+` & `80+` Ageing Diagnostics (`03_ch1_other_demographic_study_1.0.0.R`, 4 figures):**
      - `04_outputs/ch1_demographics/fig_ch1_ageing_pace_vs_level.png`
      - `04_outputs/ch1_demographics/fig_ch1_italy_regions_ageing_pace_vs_level.png`
      - `04_outputs/ch1_demographics/fig_ch1_oldest_old_share_italy_regions.png`
      - `04_outputs/ch1_demographics/fig_ch1_sex_ratio_65plus_vs_share_65plus.png`
    - **Late-Career `55–64` Workforce Cohort Diagnostics (`04_ch1_age55_64_workforce_1.0.0.R`, 6 figures):**
      - `04_outputs/ch1_demographics/fig_ch1_55_64_nations_pace_vs_level.png`
      - `04_outputs/ch1_demographics/fig_ch1_55_64_nations_working_age_share.png`
      - `04_outputs/ch1_demographics/fig_ch1_55_64_nations_sex_ratio_vs_share.png`
      - `04_outputs/ch1_demographics/fig_ch1_55_64_italy_regions_pace_vs_level.png`
      - `04_outputs/ch1_demographics/fig_ch1_55_64_italy_working_age_share.png`
      - `04_outputs/ch1_demographics/fig_ch1_55_64_sex_ratio_vs_share.png`

---

### Chapter 2: Ageing Population in Italy – A Micro Perspective *(Pillar 1: Economics & Regional Disparities)*
*Focus: Sub-national NUTS-2 panel analysis across Italy's 20 regions (`2002–2024` panel; `2002–2023` econometrics) examining demographic ageing, Mezzogiorno structural divergence, healthcare capacity, and cohort labor-force dynamics.*

- **2.1 – 2.3. Regional Demographic Realities, Older-Worker Employment, Healthcare Capacity, & Workforce Ageing**
  - **Data Ingestion & Harmonization (`05_scripts/ch2_italy_regional/italy_regional_ingestion.py`):**
    - Queries ISTAT and Eurostat regional datasets (`demo_r_pjanind2`, `demo_r_mlifexp`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`, `nama_10r_2gdp`, `trng_lfse_04`, and `hlth_rs_bdsrg`), deriving `lf_25_54_ths` (`Y25-34 + Y35-44 + Y45-54`), `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, and `older_worker_gender_gap_pct`.
    - **Outputs:** `01_data_raw/ch2_italy_regional/italy_nuts2_istat_raw.csv`, `02_data_processed/ch2_italy_regional/ch2_italy_regional_panel.csv` (`2002–2024`), `ch2_italy_regional_codebook.csv`/`.md`.
  - **Regional Panel Econometrics (`03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`):**
    - Estimates two-way fixed-effects (`istat_code` + `year`) specifications with region-clustered standard errors (`fixest::feols`) evaluating `55–64` employment rates (`N = 434`), Mezzogiorno (`South & Islands`) interaction effects, regional GDP per capita (PPS), and hospital bed density (`N = 380`).
    - **Outputs:** `04_outputs/ch2_italy_regional/table_ch2_regional_regressions.md` & `.tex`, plus `ch2_italy_macro_area_time_trends.csv` & `ch2_italy_regional_cross_section_latest.csv`.
  - **600-DPI Regional & Workforce Visualizations (`02_ch2_italy_regional_visualizations_1.0.0.R` & `03_ch2_italy_workforce_ageing_viz_1.0.0.R`, 8 figures):**
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_regional_old_age_index.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_regional_emp_vs_dependency.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_macro_area_trajectories.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_hospital_beds_vs_ageing.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_mature_workforce_trajectory.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_workforce_replacement_ratio.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_older_worker_gender_gap.png`
    - `04_outputs/ch2_italy_regional/fig_ch2_italy_upskilling_vs_mature_workforce.png`

---

### Chapter 3: Ageing Populations: Regional and Global Perspectives *(Pillar 1: Macro-Fiscal & Epidemiological Sustainability)*
*Focus: Cross-national longitudinal panel (`2000–2024` ingestion / `2000–2023` econometrics) across `43` EU-27 and OECD economies testing whether chronological ageing vs. premature chronic disease burden drives output and sovereign debt trajectories.*

- **3.1 – 3.4. Comparative Demographic Trajectories, Health Capital vs. Output, & Sovereign Debt Sustainability**
  - **Multi-Source API Ingestion (`05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py`):**
    - Harmonizes World Bank WDI indicators (`wbgapi`), WHO Global Health Observatory HALE (`WHOSIS_000002`), IMF WEO General Government Gross Debt (`GGXWDG_NGDP`), and Eurostat EU-SILC chronic morbidity (`hlth_silc_04`) with row-level source provenance.
    - **Outputs:** `01_data_raw/ch3_eu_oecd/` (`wb_eu_oecd_raw.csv`, `who_hale_raw.csv`, `imf_weo_debt_raw.csv`, `eurostat_silc_hly_raw.csv`), `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` (`32` variables), `ch3_eu_oecd_codebook.csv`/`.md`.
  - **Two-Way Fixed-Effects Panel Econometrics (`03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R`):**
    - Estimates two-way country-and-year fixed-effects models (`iso3 + year` FE, country-clustered SEs, `2000–2023`) evaluating `log_gdp_pc` (`Models 1–3`) and `debt_to_gdp_harmonized` (`Models 4–5`, old-age dependency, real growth, and premature NCD mortality `30–70` interaction).
    - **Outputs:** `04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md` & `.tex`, plus `ch3_eu_oecd_cross_section_latest.csv` & `ch3_eu_oecd_italy_time_trends.csv`.
  - **600-DPI Comparative Visualizations (`03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R`, 5 figures):**
    - `04_outputs/ch3_eu_oecd/fig_ch3_dependency_vs_debt.png`
    - `04_outputs/ch3_eu_oecd/fig_ch3_old_age_dependency_trajectory.png`
    - `04_outputs/ch3_eu_oecd/fig_ch3_sovereign_debt_trajectory.png`
    - `04_outputs/ch3_eu_oecd/fig_ch3_le_vs_hale_gap.png`
    - `04_outputs/ch3_eu_oecd/fig_ch3_ncd_vs_healthy_share.png`

---

### Chapter 4: Workforce Challenges in Ageing Systems *(Central Focus — Pillar 2: Sectoral & Cross-National Labor Dynamics)*
*Focus: Sectoral NACE Rev. 2 and cross-national panel analysis (`2005–2024`) across Italy, EU-27/EEA, and OECD comparators examining mature workforce concentration (`55+` and `65+`), late-career retention, and older-worker training gaps.*

- **4.1 – 4.8. Workforce Shrinkage, Sectoral Ageing Exposure, Cohort Retention, & Lifelong Learning Gaps**
  - **Sectoral & Cross-National Ingestion (`05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py`):**
    - Extracts Eurostat LFS employment by age and NACE Rev. 2 sector (`lfsa_egan2` across `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), older-worker employment rates (`lfsi_emp_a`), and adult learning participation (`trng_lfse_01`), computing mature (`55+`) and senior (`65+`) workforce shares and age-cohort training gaps.
    - **Outputs:** `01_data_raw/ch4_workforce_ageing/ch4_workforce_raw.csv`, `02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv`, `ch4_workforce_codebook.csv`/`.md`.
  - **Sectoral & Country Panel Econometrics (`03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R`):**
    - Estimates country-sector and country-year fixed-effects regressions with country-clustered standard errors modeling sectoral mature share (`N = 1,907`), older-worker employment (`55–64`, `N = 273`), and senior (`65+`) share (`N = 1,806`).
    - **Outputs:** `04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.md` & `.tex`, plus `ch4_workforce_sector_latest.csv`.
  - **600-DPI Workforce Visualizations (`03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`, 4 figures):**
    - `04_outputs/ch4_workforce_ageing/fig_ch4_sectoral_mature_share_italy.png`
    - `04_outputs/ch4_workforce_ageing/fig_ch4_cross_country_older_emp_55_64.png`
    - `04_outputs/ch4_workforce_ageing/fig_ch4_cohort_exit_stepdown_60_64.png`
    - `04_outputs/ch4_workforce_ageing/fig_ch4_older_worker_training_gap.png`

---

### Chapter 5: Economic and Technological Innovations for Ageing Systems *(Pillar 3: Digital Skills & Health Workforce Capacity)*
*Focus: Cross-national panel analysis (`2010–2024`) linking older-adult digital readiness (`55–74` vs. `25–54`), labor-market retention, lifelong learning, and healthcare system capacity (`nurses` and `hospital beds` per 100k).*

- **5.1 – 5.7. Digital Readiness, Intergenerational Digital Divide, & Healthcare Workforce Infrastructure**
  - **Tech & Health Workforce Ingestion (`05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`):**
    - Extracts Eurostat basic-or-above digital skills (`isoc_sk_dskl_i21`, `indic_is = I_DSK2_BAB`, `unit = PC_IND`) disaggregated via exact `ind_type` codes (`Y55_74` vs. `Y25_54`) to compute `digital_age_gap_pp`, alongside practicing nurses (`hlth_rs_prsns`), hospital beds (`hlth_rs_bdsrg`), older-worker employment (`lfsi_emp_a`), and training (`trng_lfse_01`).
    - **Outputs:** `01_data_raw/ch5_tech_health_workforce/ch5_tech_health_raw.csv`, `02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`, `ch5_tech_health_codebook.csv`/`.md`.
  - **Two-Way Fixed-Effects Econometrics (`03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R`):**
    - Estimates country and year fixed-effects panel regressions with country-clustered standard errors linking older-adult digital skills (`55–74`), older-worker employment (`55–64`, `N = 34` across biennial `2021–2023` digital waves), and practicing nursing and hospital bed capacity (`N = 181`).
    - **Outputs:** `04_outputs/ch5_tech_health_workforce/table_ch5_tech_health_regressions.md` & `.tex`, plus `ch5_tech_health_cross_section_latest.csv`.
  - **600-DPI Tech & Health Visualizations (`03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R`, 4 figures):**
    - `04_outputs/ch5_tech_health_workforce/fig_ch5_older_worker_digital_skills.png`
    - `04_outputs/ch5_tech_health_workforce/fig_ch5_digital_skills_age_gap.png`
    - `04_outputs/ch5_tech_health_workforce/fig_ch5_practicing_nurses_per_100k.png`
    - `04_outputs/ch5_tech_health_workforce/fig_ch5_older_workforce_vs_digital_skills.png`

---

### Chapter 6: Conclusion *(Cross-Pillar Synthesis & Draghi Competitiveness Policy Roadmap)*
*Focus: Integrated synthesis across `18` benchmark economies comparing Italy against EU/OECD peers across retention, upskilling, digital readiness, and health capacity, framed alongside Mario Draghi's EU competitiveness agenda.*

- **6.1 – 6.3. Empirical Synthesis, Draghi Competitiveness Parallel, & Multi-Horizon Policy Roadmap**
  - **Cross-Chapter Synthesis Pipeline (`05_scripts/ch6_conclusions/conclusions_synthesis.py`):**
    - Consolidates harmonized Chapter 4 and Chapter 5 indicators across `18` benchmark economies (`latest available 2021–2024`), comparing Italy against EU & OECD peers, all peers, and top-quartile (`P75`) benchmarks.
    - **Outputs:** `01_data_raw/ch6_conclusions/ch6_draghi_thesis_raw.csv`, `02_data_processed/ch6_conclusions/ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv`, and `04_outputs/ch6_conclusions/table_ch6_draghi_thesis_synthesis.csv`/`.md`.
  - **600-DPI Synthesis & Policy Roadmap Visualizations (`01_ch6_conclusions_visualizations_1.0.0.R` & `02_ch6_policy_roadmap_visualization_1.0.0.R`, 3 figures):**
    - `04_outputs/ch6_conclusions/fig_ch6_policy_quadrant_retention_digital.png`
    - `04_outputs/ch6_conclusions/fig_ch6_italy_benchmark_gaps.png`
    - `04_outputs/ch6_conclusions/fig_ch6_integrated_policy_roadmap.png`

---

## Reproducible Execution Checklist

All operational commands for inspecting the repository, validating `.venv` and R dependencies, and running Chapters 1–6 sequentially or in fail-fast batch mode are maintained in `assets/repository_commands_pipeline_reference.md`:

1. [x] **Environment & Dependencies:** Python `3.14` `.venv` managed via `pip` (`pandas`, `numpy`, `eurostat`, `wbgapi`, `requests`, `ruff` declared in `pyproject.toml`) and R `4.6.2` (`tidyverse`, `conflicted`, `fixest`, `modelsummary`, `ragg`, `scales`, `ggrepel`, `systemfonts`).
2. [x] **Chapter 1 Execution:** Verified end-to-end across `ch1_italy_pyramids_ingestion.py`, `ch1_nations_pyramids_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py`, and R scripts `01_ch1_italy_pyramids_viz_1.0.0.R` through `04_ch1_age55_64_workforce_1.0.0.R` (`17/17` 600-DPI PNGs + `Tables 1.1–1.2` + latest CSV snapshots).
3. [x] **Chapter 2 Execution:** Verified end-to-end across `italy_regional_ingestion.py`, `01_ch2_italy_regional_econometrics_1.0.0.R`, `02_ch2_italy_regional_visualizations_1.0.0.R`, and `03_ch2_italy_workforce_ageing_viz_1.0.0.R` (`8/8` 600-DPI PNGs + regression tables).
4. [x] **Chapter 3 Execution:** Verified end-to-end across `eu_oecd_macro_ingestion.py`, `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, and `03_ch3_eu_oecd_visualizations_1.0.0.R` (`5/5` 600-DPI PNGs + regression tables).
5. [x] **Chapter 4 Execution:** Verified end-to-end across `workforce_ageing_ingestion.py`, `01_ch4_workforce_ageing_econometrics_1.0.0.R`, and `02_ch4_workforce_ageing_visualizations_1.0.0.R` (`4/4` 600-DPI PNGs + regression tables).
6. [x] **Chapter 5 Execution:** Verified end-to-end across `tech_health_workforce_ingestion.py`, `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, and `02_ch5_tech_health_workforce_visualizations_1.0.0.R` (`4/4` 600-DPI PNGs + regression tables).
7. [x] **Chapter 6 Synthesis & Output Verification:** Verified end-to-end across `conclusions_synthesis.py`, `01_ch6_conclusions_visualizations_1.0.0.R`, and `02_ch6_policy_roadmap_visualization_1.0.0.R` (`3/3` 600-DPI PNGs + synthesis tables; **`41/41` figures** and **`7` publication tables** total verified in `04_outputs/`)[cite: 21, 22, 23, 24, 27, 30].