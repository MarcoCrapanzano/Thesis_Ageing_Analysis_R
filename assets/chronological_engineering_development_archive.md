# Chronological Engineering & Development Archive (`assets/snippet.md`)

**Project Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (`LM-56`), Faculty of Economics, Sapienza University of Rome  
**Repository Architecture:** Reproducible Multi-Language Analytical Pipeline (Python `3.14` & R `4.6.2`)  
**License:** Apache License, Version 2.0  

---

## Executive Purpose

This document serves as a granular chronological engineering archive complementing `docs/audit/research_development_audit_log.md`. It records the architectural evolution, runtime troubleshooting, multi-source API harmonization, PEP 8 / `snake_case` refactoring, and quality-assurance milestones across the entire Master's dissertation repository without calendar timestamps.

---

## Chronological Development & Methodological Log

### Phase 1: Repository Architecture & Governance Setup
* **Objective:** Establish a modular, reproducible directory hierarchy adhering to TIER Protocol 4.0 and FAIR data stewardship principles.
* **Actions Completed:**
  * Initialized the five-tier pipeline structure separating raw inputs, harmonized datasets, statistical models, publication outputs, and execution scripts:
    * `01_data_raw/` — Immutable raw data extracts from institutional APIs.
    * `02_data_processed/` — Harmonized, cleaned, and merged analytical panels with variable codebooks.
    * `03_models/` — Econometric specifications (`fixest`) and 600-DPI visualization scripts (`ggplot2` + `ragg`).
    * `04_outputs/` — Publication-ready regression/synthesis tables and 600-DPI figures.
    * `05_scripts/` — Modular Python API ingestion and cross-chapter synthesis pipelines.
  * Added open-source governance and comprehensive documentation via `LICENSE` (Apache 2.0), `README.md`, `docs/working_index_3.0.md`, and `docs/thesis_coding_analysis_roadmap.md`.

### Phase 2: Computational Environment Configuration
* **Objective:** Configure an isolated, deterministic Python virtual environment (`.venv`) and `pyproject.toml` specification capable of querying international statistical APIs and enforcing PEP 8 linting (`ruff`).
* **Actions Completed:**
  * Provisioned `.venv` with core data science, institutional API, and code-quality packages (`pandas`, `numpy`, `wbgapi`, `requests`, `pycountry`, `eurostat`, `ruff`):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"
```

### Phase 3: Cross-National Data Ingestion & Harmonization (Chapter 3)
* **Objective:** Automate the extraction and harmonization of demographic, macroeconomic, fiscal, quality-of-life, mortality, and chronic morbidity indicators across 43 EU-27 and OECD economies (`2000–2024`).
* **Actions Completed:**
  * Developed `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py` (iterated through `v1.0.0–v1.0.5` archived in `05_scripts/ch3_eu_oecd/past_versions/`).
  * Retrieved and archived raw institutional snapshots in `01_data_raw/ch3_eu_oecd/`:
    * `wb_eu_oecd_raw.csv` (World Bank WDI)
    * `who_hale_raw.csv` (WHO Global Health Observatory `WHOSIS_000002`)
    * `imf_weo_debt_raw.csv` (IMF WEO General Government Gross Debt `GGXWDG_NGDP`)
    * `eurostat_silc_hly_raw.csv` (Eurostat EU-SILC `hlth_silc_04` and Healthy Life Years `hlth_hlye`)
  * Engineered `debt_to_gdp_harmonized` with row-level `debt_source_provenance`, real per-capita GDP growth (`gdp_pc_growth_pct`), and longevity–healthspan gaps (`LE - HALE`), exporting `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` (`32` variables) alongside `ch3_eu_oecd_codebook.csv` and `.md`.

### Phase 4: R Econometric Environment & Chapter 3 Panel Modeling
* **Objective:** Bridge the Python ingestion pipeline with R `4.6.2` (`aarch64-apple-darwin23`) to estimate two-way fixed-effects panel regressions with unit-clustered standard errors.
* **Actions Completed:**
  * Authored `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R` implementing two-way fixed-effects (`iso3 + year`) models via `fixest::feols()` with country-clustered standard errors across `log_gdp_pc` (Models 1–3) and `debt_to_gdp_harmonized` (Models 4–5).
  * Configured deterministic package installation (`options(timeout = 300)`, `dependencies = NA`) to avoid CRAN `libcurl` timeouts on unused optional Bayesian packages, added defensive schema checks, and exported `04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md` and `.tex` via `modelsummary`.
  * **Key Empirical Findings Verified:** Rising old-age dependency exerts a statistically significant upward pressure on sovereign debt (`+2.690***` in Model 4; `+4.073***` in Model 5), whereas premature chronic NCD mortality at ages `30–70` (`-0.029**` on `log_gdp_pc`; `+5.079***` on `debt_to_gdp_harmonized` with a `-0.141*` mortality-selection interaction) drives output and fiscal strain rather than chronological dependency alone (`0.001` in Model 2).

### Phase 5: Git Trunk-Based Workflow & Isolated Worktree Standard
* **Objective:** Maintain a clean trunk-based remote repository on GitHub (`main` only between active PR cycles) while enabling parallel local experimentation.
* **Actions Completed:**
  * Synchronized `main` via fast-forward pulls (`git fetch --prune origin` and `git pull --ff-only origin main`) and standardized isolated local worktrees (`git worktree add`) for sandboxed script testing prior to merging into `main`.

### Phase 6: World Bank DECDG Visual Standards, Bundled Fonts & 600-DPI R/`ragg` Rendering
* **Objective:** Establish a unified, colorblind-safe, print-grade visualization standard across all thesis chapters.
* **Actions Completed:**
  * Bundled static TrueType font masters directly in `assets/fonts/` (`Inter-Regular.ttf`, `Inter-SemiBold.ttf`, `Inter-Bold.ttf`, `JetBrainsMono-Regular.ttf`, `JetBrainsMono-Bold.ttf`) to eliminate cross-OS font fallback discrepancies.
  * Authored `03_models/wb_style_theme.R` implementing World Bank DECDG typography, colorblind-safe palettes (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` High-Contrast Crimson for Italy), dynamic year-span extraction (`wb_year_span()`), standardized source attribution (`wb_source_caption()`), collision-free `ggrepel` labels (`set.seed(42)`), and **600-DPI Ultra-HD** PNG exports via `ragg::agg_png`.
  * Rendered all five standalone Chapter 3 figures via `03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R`:
    * `fig_ch3_dependency_vs_debt.png`
    * `fig_ch3_old_age_dependency_trajectory.png`
    * `fig_ch3_sovereign_debt_trajectory.png`
    * `fig_ch3_le_vs_hale_gap.png`
    * `fig_ch3_ncd_vs_healthy_share.png`

### Phase 7: Chapter 2 Italy Regional Micro-Perspective & Workforce Ageing Expansion
* **Objective:** Disaggregate demographic ageing, Mezzogiorno structural disparities, healthcare capacity, and cohort labor-force dynamics across Italy's 20 NUTS-2 regions (`2002–2024` panel; `2002–2023` econometrics).
* **Actions Completed:**
  * Built `05_scripts/ch2_italy_regional/italy_regional_ingestion.py` (`01_ch2_italy_regional_ingestion_1.0.0.py` archived in `past_versions/`) with in-memory Eurostat caching (`_EUROSTAT_CACHE`). Reconstructed prime-age labor force headcounts (`lf_25_54_ths`) by summing `Y25-34 + Y35-44 + Y45-54` (`min_count=1`) from `lfst_r_lfp2act`, and engineered `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, `older_worker_gender_gap_pct`, and `lifelong_learning_25_64_pct`.
  * Estimated two-way regional fixed-effects models (`istat_code + year`, region-clustered SEs) in `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`, exporting `table_ch2_regional_regressions.md` and `.tex` (documenting the `-1.034***` Mezzogiorno retention attenuation and `+23.884**` regional log GDP per capita association).
  * Rendered 8 standalone 600-DPI regional and workforce figures via `02_ch2_italy_regional_visualizations_1.0.0.R` and `03_ch2_italy_workforce_ageing_viz_1.0.0.R`.

### Phase 8: Chapter 4 Sectoral & Cross-National Workforce Ageing Suite
* **Objective:** Quantify sectoral workforce greying across NACE Rev. 2 industries and cross-national late-career retention and training gaps (`2005–2024`).
* **Actions Completed:**
  * Built `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py` integrating Eurostat LFS sectoral employment (`lfsa_egan2` across `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), older-worker employment (`lfsi_emp_a`), and adult training (`trng_lfse_01`), exporting `02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv` and codebooks.
  * Estimated country-sector (`geo_code^nace_r2 + year`) and country-year (`geo_code + year`) fixed-effects models in `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R` (`table_ch4_workforce_regressions.md` and `.tex`), showing that contracting sectoral employment (`-5.709***`) drives rapid internal workforce ageing.
  * Rendered 4 standalone 600-DPI figures (`fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, `fig_ch4_older_worker_training_gap.png`) via `02_ch4_workforce_ageing_visualizations_1.0.0.R`.

### Phase 9: Chapter 5 Technological & Healthcare Workforce Ageing Suite
* **Objective:** Evaluate the generational digital skills divide (`25–54` vs. `55–74`), lifelong learning, and healthcare workforce/bed capacity (`2010–2024`).
* **Actions Completed:**
  * Built `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py` extracting Eurostat `isoc_sk_dskl_i21` (`I_DSK2_BAB`, `PC_IND`) explicitly filtered on `ind_type == "Y55_74"` and `ind_type == "Y25_54"` (preserving missing biennial waves as `NA` without interpolation), practicing nurse density (`hlth_rs_prsns`, strictly `PRACT`), and hospital beds (`hlth_rs_bdsrg`).
  * Estimated two-way fixed-effects models in `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R` (`table_ch5_tech_health_regressions.md` and `.tex`).
  * Rendered 4 standalone 600-DPI figures (`fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_practicing_nurses_per_100k.png`, `fig_ch5_older_workforce_vs_digital_skills.png`) via `02_ch5_tech_health_workforce_visualizations_1.0.0.R`.

### Phase 10: Chapter 6 Cross-Pillar Synthesis & Draghi Competitiveness Policy Roadmap
* **Objective:** Benchmark Italy's cross-pillar performance across 18 comparator economies (`2021–2024` latest waves) and synthesize multi-horizon policy recommendations aligned with Mario Draghi's EU competitiveness agenda.
* **Actions Completed:**
  * Built `05_scripts/ch6_conclusions/conclusions_synthesis.py` consolidating Chapter 4 and Chapter 5 indicators into `02_data_processed/ch6_conclusions/ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv`, and `04_outputs/ch6_conclusions/table_ch6_draghi_thesis_synthesis.csv`/`.md` (`Table 6.1`).
  * Rendered 3 standalone 600-DPI figures (`fig_ch6_policy_quadrant_retention_digital.png`, `fig_ch6_italy_benchmark_gaps.png`, and `fig_ch6_integrated_policy_roadmap.png`) via `01_ch6_conclusions_visualizations_1.0.0.R` and `02_ch6_policy_roadmap_visualization_1.0.0.R`.

### Phase 11: PEP 8 Refactoring, Documentation Suite & End-to-End Verification
* **Objective:** Enforce repository-wide PEP 8 `snake_case` naming, complete academic/methodological audit documentation, and verify deterministic execution across all 5 empirical chapters.
* **Actions Completed:**
  * Standardized all tracked directories and active scripts to lowercase `snake_case` (`01_data_raw/`, `02_data_processed/`, `03_models/`, `04_outputs/`, `05_scripts/`, `assets/`, `docs/`), verified clean `ruff` and `py_compile` checks, and confirmed `24/24` 600-DPI PNG figures and `5/5` econometric/synthesis tables (`Tables 2.1–6.1`).
  * Organized complete empirical findings (`docs/empirical_findings/`), Sapienza-compliant literature and defense matrices, methodological and standards audits (`docs/audit/`), mathematical formulas reference (`docs/mathematical_econometric_formulas_reference.md`), LM-56 curriculum/SSD mapping (`docs/curriculum_ssd_thesis_mapping.md`), and CLI operational manual (`assets/repository_commands_pipeline_reference.md`).