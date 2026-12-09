# Methodological & Reproducibility Audit Log
**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Architecture:** Reproducible Multi-Language Analytical Pipeline (Python & R)  
**License:** Apache License, Version 2.0  

---

## 1. Executive Summary & Governance Architecture

This document provides thesis supervisors and the examination commission with a transparent audit trail of the data engineering, econometric modeling, and publication standards governing the empirical chapters of this Master's thesis.

### Core Engineering & Reproducibility Principles
- **Strict Separation of Concerns:**
  - `01_data_raw/` — Immutable raw snapshots retrieved directly from institutional APIs (never modified in place).
  - `02_data_processed/` — Cleaned, harmonized analytical panels accompanied by machine-readable variable codebooks.
  - `03_models/` — Econometric specifications (`fixest`) and publication visualization scripts (`ggplot2`/`ragg`).
  - `04_outputs/` — Final regression/synthesis tables (`.md`, `.tex`, `.csv`) and 600-DPI figures (`.png`).
  - `05_scripts/` — Modular PEP 8 `snake_case` API ingestion and synthesis pipelines (with superseded iterations isolated in `past_versions/`).
  - `docs/` & `assets/` — Commission-facing methodological documentation (`docs/working_index_3.0.md`, `docs/research_development_audit_log.md`, `docs/thesis_coding_analysis_roadmap.md`, `docs/methodological_audit.md`, and `docs/empirical_findings/`), static typography (`assets/fonts/`), and operational references (`assets/repository_commands_pipeline_reference.md`, `assets/snippet.md`).
- **Cross-Language Specialization & Packaging:** Python (`3.14`, `.venv` managed via `pip`, declared in `pyproject.toml` with `ruff` PEP 8 linting) executes institutional API extraction, harmonization, synthesis, and metadata provenance logging; R (`4.6.2`) executes panel econometrics and macOS CoreText-rendered publication graphics.
- **Version Control & Provenance:** Developed under a trunk-based Git workflow (`main` synced with `origin/main`, with completed `dev` and `refactor/pep8-naming` branches merged via `--no-ff` and cleaned up, and macOS `.DS_Store` metadata permanently excluded via `.gitignore`), with every dataset, regression table, and figure carrying row-level institutional source tracking and explicit attribution to **Marco Crapanzano**.

---

## 2. Chapter 1 Audit: Cross-National & Regional Demographic Structure (`51` Nations & `21` Italian NUTS-2 Units)

### 2.1 Demographic Pyramids, Structural Significance & Late-Career (`55–64`) Cohort Pipeline
- **Active Ingestion & Study Scripts (`05_scripts/ch1_demographics/`):**
  - `ch1_italy_pyramids_ingestion.py`: Queries Eurostat/ISTAT regional 5-year age-sex counts (`demo_r_pjangroup`) across all **21 Italian NUTS-2 regional and autonomous-province units** (`North-West`, `North-East`, `Center`, `South & Islands`, `2025` latest available wave).
  - `ch1_nations_pyramids_ingestion.py`: Harmonizes Eurostat (`demo_pjan`) and World Bank WDI 5-year cohort series across **51 study nations** (`EU & OECD`, `EU Only`, `OECD Only`, `Global Comparator`).
  - `ch1_other_demographic_study.py`: Computes `share_65plus_pct`, `share_80plus_pct`, `old_age_dependency_ratio`, `potential_support_ratio_15_64_per_65plus`, `female_to_male_ratio_65plus`, and 10-year `65+` shifts (`delta_share_65plus_10y_pp`), preserving unavailable 10-year horizons as `NA` without interpolation.
  - `ch1_age55_64_workforce_study.py`: Computes late-career (`55–64`) total population share (`share_55_64_total_pct`), `15–64` working-age share (`share_55_64_working_pct`), `female_to_male_ratio_55_64`, and 10-year `55–64` shifts across all 72 study units (`51` nations + `21` Italian NUTS-2 units).
- **Summary Tables & Latest Snapshots (`04_outputs/ch1_demographics/`):**
  - `table_ch1_demographic_significance.csv` & `table_ch1_demographic_significance.md`
  - `table_ch1_age55_64_workforce.csv` & `table_ch1_age55_64_workforce.md`
  - `ch1_italy_pyramid_latest.csv`, `ch1_nations_pyramid_latest.csv`, `ch1_demographic_significance_latest.csv`, `ch1_age55_64_workforce_latest.csv`
- **600-DPI Demographic & Late-Career Visualizations (`03_models/ch1_demographics/`, 17 Figures):**
  - **Italian NUTS-2 Population Pyramids (`01_ch1_italy_pyramids_viz_1.0.0.R`, 4 figures):** `fig_ch1_italy_pyramids_part1_oldest.png`, `fig_ch1_italy_pyramids_part2_upper_mid.png`, `fig_ch1_italy_pyramids_part3_lower_mid.png`, `fig_ch1_italy_pyramids_part4_youngest.png`.
  - **Cross-National Population Pyramids (`02_ch1_nations_pyramids_viz_1.0.0.R`, 3 figures):** `fig_ch1_nations_oldest_profiles_pyramids.png`, `fig_ch1_nations_youngest_profiles_pyramids.png`, `fig_ch1_nations_extended_18_pyramids.png`.
  - **Structural `65+` & `80+` Ageing Diagnostics (`03_ch1_other_demographic_study_1.0.0.R`, 4 figures):** `fig_ch1_ageing_pace_vs_level.png`, `fig_ch1_italy_regions_ageing_pace_vs_level.png`, `fig_ch1_oldest_old_share_italy_regions.png`, `fig_ch1_sex_ratio_65plus_vs_share_65plus.png`.
  - **Late-Career `55–64` Workforce Cohort Diagnostics (`04_ch1_age55_64_workforce_1.0.0.R`, 6 figures):** `fig_ch1_55_64_nations_pace_vs_level.png`, `fig_ch1_55_64_nations_working_age_share.png`, `fig_ch1_55_64_nations_sex_ratio_vs_share.png`, `fig_ch1_55_64_italy_regions_pace_vs_level.png`, `fig_ch1_55_64_italy_working_age_share.png`, `fig_ch1_55_64_sex_ratio_vs_share.png`.

---

## 3. Chapter 2 Audit: Italy Regional Micro-Perspective & Workforce Ageing

### 3.1 Regional Panel & Cohort Workforce Expansion
- **Active Ingestion Pipeline:** `05_scripts/ch2_italy_regional/italy_regional_ingestion.py` (archived `1.0.0.py` to `past_versions/`; implements in-memory Eurostat dataset caching `_EUROSTAT_CACHE` and aggregates `Y25-34 + Y35-44 + Y45-54` to construct `lf_25_54_ths`, `lf_total_15plus_ths`, and `mature_workforce_share_55plus_pct` across `2002–2024`, with `2002–2023` econometric panels).
- **Regional Econometrics:** `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R` (`istat_code` + `year` two-way fixed effects with region-clustered standard errors across Italy's 20 regions, `2002–2023`, $N = 434$ in Models 1–3 and $N = 380$ in Model 4, exporting `table_ch2_regional_regressions.md` and `.tex`).
- **Regional & Workforce Visualizations (`04_outputs/ch2_italy_regional/`, 600-DPI PNG via `wb_style_theme.R` and `ragg`, 8 Figures):**
  - Baseline regional suite (`02_ch2_italy_regional_visualizations_1.0.0.R`): `fig_ch2_italy_regional_old_age_index.png`, `fig_ch2_italy_regional_emp_vs_dependency.png`, `fig_ch2_italy_macro_area_trajectories.png`, `fig_ch2_italy_hospital_beds_vs_ageing.png`.
  - Workforce ageing suite (`03_ch2_italy_workforce_ageing_viz_1.0.0.R`): `fig_ch2_italy_mature_workforce_trajectory.png`, `fig_ch2_italy_workforce_replacement_ratio.png`, `fig_ch2_italy_older_worker_gender_gap.png`, `fig_ch2_italy_upskilling_vs_mature_workforce.png`, incorporating regional cohort labor-force headcounts (`lf_15_24_ths`, `lf_25_54_ths`, `lf_55_64_ths`, `lf_15_64_ths`), `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, gender gaps in `55–64` employment, and adult lifelong learning (`lifelong_learning_25_64_pct`).

---

## 4. Chapter 3 Audit: Cross-National Macro & Health Analysis (EU-27 & OECD)

### 4.1 Data Ingestion, Harmonization & Provenance
- **Active Pipeline:** `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py` (archived `1.0.0..py`–`1.0.4.py` to `past_versions/`)
- **Master Panel Output:** `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` (`43` EU-27 and OECD-38 economies, `2000–2024` ingestion window / `2000–2023` econometric window, `32` variables)
- **Variable Registry:** `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_codebook.csv` & `ch3_eu_oecd_codebook.md` (mapping every variable to exact institutional codes, units, and UTC retrieval timestamps)

| Analytical Domain | Institutional Source | Exact Indicator Codes | Harmonization & Derived Metrics |
| :--- | :--- | :--- | :--- |
| **Demographics & Dependency** | World Bank WDI | `SP.POP.TOTL`, `SP.POP.1564.TO.ZS`, `SP.POP.65UP.TO.ZS`, `SP.POP.DPND`, `SP.POP.DPND.OL` | Cohort headcounts, total & old-age dependency ratios, annual demographic change |
| **Macroeconomic Output** | World Bank WDI | `NY.GDP.MKTP.CD`, `NY.GDP.PCAP.PP.KD` | Constant 2021 PPP GDP per capita and real annual per-capita growth (`gdp_pc_growth_pct`) |
| **Sovereign Debt** | IMF WEO & World Bank WDI | `GGXWDG_NGDP` (primary), `GC.DOD.TOTL.GD.ZS` (fallback) | Unified `debt_to_gdp_harmonized` with row-level `debt_source_provenance` tags |
| **Longevity & Healthspan** | World Bank WDI & WHO GHO | `SP.DYN.LE00.IN`, `WHOSIS_000002` (HALE) | Morbidity gap (`LE - HALE`) and healthy life share (`HALE / LE %`) |
| **Chronic Morbidity & Mortality** | World Bank WDI & Eurostat EU-SILC | `SH.DYN.NCOM.ZS`, `SP.DYN.IMRT.IN`, `hlth_silc_04`, `hlth_hlye` | Premature NCD mortality (`ages 30–70`), infant mortality, and EU self-reported morbidity |

---

### 4.2 Econometric Specifications & Key Empirical Findings
- **Active Model Script:** `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R`
- **Regression Outputs:** `04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md` & `table_ch3_panel_regressions.tex`
- **Estimator:** Two-way fixed effects (`iso3` country + `year` FE) via `fixest::feols` with standard errors clustered at the country level (`2000–2023`).

| Specification | Dependent Variable | Sample & Fit | Key Findings & Thesis Interpretation |
| :--- | :--- | :--- | :--- |
| **Models 1–3** *(Growth Channel)* | $\ln(\text{GDP per capita}_{\text{PPP}})$ | EU-27 & OECD ($N = 1,032$ in Model 1; $N = 946$ in Model 2, $R^2_{\text{Within}} = 0.383$); EU-27 ($N = 428$ in Model 3) | Chronological old-age dependency (`0.001` in Model 2) exerts no statistically significant direct slope on output once health capital is controlled for. Instead, **premature chronic NCD mortality (`-0.029**`, $SE = 0.014$)** and infant mortality (`-0.035***`, $SE = 0.006$) associate with lower output per capita. EU-SILC self-reported morbidity (`0.001`, $R^2_{\text{Within}} = 0.037$) is statistically null. |
| **Models 4–5** *(Fiscal Channel)* | General Government Gross Debt (% GDP) | EU-27 & OECD ($N = 978$, $R^2 = 0.891$, $R^2_{\text{Within}} = 0.084$; $N = 892$, $R^2 = 0.897$, $R^2_{\text{Within}} = 0.126$) | Higher old-age dependency associates with higher Debt-to-GDP (**`+2.690***` pp**, $SE = 0.909$ in Model 4; **`+4.073***` pp**, $SE = 1.032$ in Model 5), partially offset by real GDP per capita growth (`-0.478*` and `-0.681**`). Premature NCD mortality (`30–70`) enters with `+5.079***` ($SE = 1.844$) alongside a `-0.141*` ($SE = 0.075$) interaction term. |

---

### 4.3 Publication Visualization Standards (World Bank DECDG Compliance)
- **Active Style & Plotting Scripts:** `03_models/wb_style_theme.R`, `05_scripts/wb_style_viz.py`, & `03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R`
- **Visual Governance:**
  - **Typography & Rendering:** Project-bundled static TrueType fonts (`assets/fonts/Inter-*.ttf`, `JetBrainsMono-Bold.ttf`) shaped via macOS CoreText/HarfBuzz (`ragg::agg_png`) and exported as **600-DPI Ultra-HD PNGs**.
  - **Colorblind-Safe Palette:** World Bank DECDG palette (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` Crimson highlight for Italy) paired with `ggrepel` collision-free labeling, top-aligned horizontal legends, and dynamic source-year provenance (`wb_year_span()` and `wb_source_caption()`).

| Figure Artifact (`04_outputs/ch3_eu_oecd/`) | Chart Type & Analytical Scope |
| :--- | :--- |
| `fig_ch3_dependency_vs_debt.png` | Cross-sectional bubble scatter (`2020–2023`, major EU & OECD economies) relating total age dependency, sovereign debt-to-GDP, and 65+ population share. |
| `fig_ch3_old_age_dependency_trajectory.png` | Standalone longitudinal trajectory (`2000–2023`) benchmarking Italy (`ITA`) against G7 peers (`JPN`, `DEU`, `FRA`, `USA`) and the `EU-27 Average`. |
| `fig_ch3_sovereign_debt_trajectory.png` | Standalone longitudinal trajectory (`2000–2023`) tracking general government gross debt (% GDP) across Italy, G7 peers, and the `EU-27 Average`. |
| `fig_ch3_le_vs_hale_gap.png` | Ranked dumbbell chart comparing Total Life Expectancy (`LE`) and Healthy Life Expectancy (`HALE`) with morbidity gap annotations (`+XX.Xy`) across all 43 economies. |
| `fig_ch3_ncd_vs_healthy_share.png` | Cross-sectional scatter (`2020–2023`, major economies) linking premature chronic NCD mortality (`ages 30–70`) to healthy longevity share (`HALE / LE %`). |

---

## 5. Chapter 4 Audit: Sectoral & Cross-National Workforce Ageing

- **Ingestion Pipeline:** `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py` (`2005–2024` across Italy, EU-27/EEA, and OECD comparators using Eurostat LFS `lfsa_egan2`, `lfsi_emp_a`, and adult learning `trng_lfse_01` across NACE Rev. 2 sectors `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`, exporting `ch4_workforce_panel.csv`).
- **Econometric Models:** `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R` (fixed-effects specifications with country-clustered standard errors exporting `table_ch4_workforce_regressions.md` and `.tex`).
- **600-DPI Visualizations (`03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`, 4 Figures):** `fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, and `fig_ch4_older_worker_training_gap.png`.

---

## 6. Chapter 5 Audit: Technological & Healthcare Workforce Ageing

- **Ingestion Pipeline:** `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py` (`2010–2024` across Italy, EU-27/EEA, and OECD comparators covering Eurostat `isoc_sk_dskl_i21` disaggregated explicitly via `ind_type` `Y55_74` vs. `Y25_54` with `indic_is = I_DSK2_BAB` and `unit = PC_IND`, alongside `hlth_rs_prsns`, `hlth_rs_bdsrg`, `lfsi_emp_a`, and `trng_lfse_01`). Filtering on exact `ind_type` codes resolved an earlier duplicate-value aggregation defect where both age cohorts had averaged identical rows, restoring distinct cohort percentages and percentage-point age gaps (`digital_age_gap_pp`).
- **Econometric Models:** `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R` (two-way country and year fixed-effects regressions with country-clustered standard errors exporting `table_ch5_tech_health_regressions.md` and `.tex`).
- **600-DPI Visualizations (`03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R`, 4 Figures):** `fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_practicing_nurses_per_100k.png`, and `fig_ch5_older_workforce_vs_digital_skills.png`.

---

## 7. Chapter 6 Audit: Conclusions, Draghi Competitiveness Parallel & Policy Agenda

- **Synthesis Pipeline:** `05_scripts/ch6_conclusions/conclusions_synthesis.py` (consolidates harmonized Chapter 4 and Chapter 5 indicators into `ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv`, and `table_ch6_draghi_thesis_synthesis.csv`/`.md`, comparing Italy against EU & OECD peers, all peers, and top-quartile benchmarks across `18` economies).
- **600-DPI Visualizations (`03_models/ch6_conclusions/`, 3 Figures):** `fig_ch6_policy_quadrant_retention_digital.png` and `fig_ch6_italy_benchmark_gaps.png` via `01_ch6_conclusions_visualizations_1.0.0.R`, plus `fig_ch6_integrated_policy_roadmap.png` rendered at 600 DPI via `02_ch6_policy_roadmap_visualization_1.0.0.R`.
- **Analytical & Policy Framing:** Connects empirical findings on demographic ageing, labor retention (`55–64`), adult training (`55–64`), generational digital skills divides (`55–74` vs. `25–54`), and healthcare capacity to Mario Draghi's 2024 competitiveness report (*The Future of European Competitiveness*), emphasizing growth-accounting/fiscal constraints, skill-biased technological change, care-sector bottlenecks, differentiated sub-national implementation, identification boundaries, and targeted policy recommendations.
- **Synthesis & Policy Roadmap (`6.1–6.3` Integrated Policy & Implementation Matrix):** Sequences concrete actions across **Short-Term (1–2y)**, **Medium-Term (3–5y)**, and **Long-Term (5–10y)** horizons across **Fiscal Stabilization**, **Workforce Retention & Wellbeing**, and **Age-Tech Scaling**.

---

## 8. Development Milestone Summary

| Phase | Milestone | Status |
| :--- | :--- | :--- |
| **Phases 1–2** | Repository directory architecture, Apache 2.0 governance, and isolated Python/R environments | Completed |
| **Phases 3–6** | Multi-source API ingestion (World Bank, WHO, IMF, Eurostat) and two-way FE panel econometrics (`Models 1–5`) | Completed |
| **Phases 7–8** | Trunk-based Git worktree workflow, row-level provenance tags, and machine-readable codebooks | Completed |
| **Phases 9–14** | World Bank DECDG visual standards, `assets/fonts/` typography bundling, R/`ragg` 600-DPI migration, source-year captions, and `past_versions/` archiving | Completed |
| **Phases 15–19** | Chapters 2, 4, 5, and 6 ingestion, econometrics, 600-DPI visualizations, Draghi–Thesis synthesis, and `fig_ch6_integrated_policy_roadmap.png` | Completed |
| **Phases 20–21** | Chapter 2 prime-age cohort aggregation fix (`Y25-34 + Y35-44 + Y45-54`), full Chapters 2–6 end-to-end verification, PEP 8 `snake_case` refactor (`01_data_raw/`–`05_scripts/`, `docs/`), and `pyproject.toml` standardization | Completed |
| **Phases 22–23** | Merged `refactor/pep8-naming` into `main` (`6a04191`), untracked macOS `.DS_Store` metadata (`ce59338`), synchronized `origin/main`, and authored the comprehensive commission/peer-review audit (`docs/methodological_audit.md`) | Completed |
| **Phases 24–25** | Re-ran clean end-to-end ingestion, econometrics, and 600-DPI figure rendering across Chapters 2–6 and aligned all chapter empirical findings and manuscript/defense documents (`docs/empirical_findings/`, `docs/*.md`) with verified outputs | Completed |
| **Phase 26** | Built and verified the Chapter 1 demographic and late-career (`55–64`) cohort pipeline (`05_scripts/ch1_demographics/`, `03_models/ch1_demographics/`) across 51 nations and 21 Italian NUTS-2 units (`2025` wave), generating `Tables 1.1–1.2` and 17 600-DPI PNG figures (`41/41` figures and `7` publication tables total verified in `04_outputs/`) | Completed |
```[cite: 32]