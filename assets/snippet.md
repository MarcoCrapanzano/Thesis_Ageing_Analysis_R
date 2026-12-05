# Research & Development Audit Log (`Research_Development_Audit_Log.md`)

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

  ### Phase 6: Chapter 3 Pipeline Consolidation, Multi-Source Enrichment & Econometric Audit (`2026-12-04`)

#### 1. Repository File Lifecycle (Created & Modified Artifacts)
* **Python Ingestion & Harmonization (`05_Scripts/`):**
  * `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.1.py` *(Created / Upgraded from v1.0.0)*: Integrated **IMF WEO DataMapper API (`GGXWDG_NGDP`)** for General Government Gross Debt (% of GDP) and **Eurostat EU-SILC (`hlth_silc_04` & `hlth_hlye`)** for self-reported chronic morbidity and Healthy Life Years at birth alongside the 17 World Bank WDI indicators and WHO GHO HALE (`WHOSIS_000002`). Refactored all DataFrame `.rename()` operations to eliminate Pandas `3.1+` (`PDEP-8`) `inplace=True` deprecation warnings and engineered `debt_to_gdp_harmonized` and `gdp_pc_growth_pct`.
* **Raw & Wrangled Datasets (`01_Data/` & `02_Data_Wrangle/`):**
  * `01_Data/ch3_eu_oecd/imf_weo_debt_raw.csv` *(Created)*: Raw sovereign gross debt panel across EU-27 and OECD-38 (`2000–2024`).
  * `01_Data/ch3_eu_oecd/eurostat_silc_hly_raw.csv` *(Created)*: Harmonized Eurostat chronic morbidity and Healthy Life Years panel mapped from ISO2 (`EL` -> `GRC`) to ISO3.
  * `02_Data_Wrangle/ch3_eu_oecd_macro_panel.csv` *(Regenerated)*: Master harmonized panel (`43` countries, `2000–2024`) with complete fiscal and epidemiological coverage.
* **R Econometric Modeling (`03_Models/`):**
  * `03_Models/02_ch3_eu_oecd_panel_econometrics_1.0.2.R` *(Created / Upgraded from v1.0.0 & v1.0.1)*: Implemented two-way fixed effects (`iso3` + `year` FE) panel models with country-clustered standard errors (`fixest::feols`). Configured `options(timeout = 300)` and `dependencies = NA` to avoid CRAN `libcurl` timeouts on optional Bayesian reverse-dependencies (`rstan`, `brms`, `igraph`, `V8`) in R `4.6.2` (`aarch64-apple-darwin23`), and added defensive schema fallbacks for Eurostat/IMF variables.
* **Publication Outputs (`04_Outputs/ch3_eu_oecd/`):**
  * `04_Outputs/ch3_eu_oecd/table_ch3_panel_regressions.md` & `table_ch3_panel_regressions.tex` *(Regenerated)*: Publication-ready 5-column regression table (`modelsummary 2.6.0` / `tinytable 0.19.0`) reflecting full IMF WEO and Eurostat EU-SILC sample coverage.
  * `04_Outputs/ch3_eu_oecd/fig_ch3_dependency_vs_debt.png` & `fig_ch3_le_vs_hale_gap.png` *(Regenerated)*: Updated scatter and Cleveland dot-plot diagnostics incorporating harmonized general government debt.

---

#### 2. Econometric Results Commentary (`table_ch3_panel_regressions.md`)
* **Fiscal Sustainability & Demographic Pressure (Models 4 & 5):**
  * Incorporating IMF WEO General Government Gross Debt expanded estimation coverage from $N = 255$ to **$N = 978$** in Model 4 ($R^2 = 0.891$, $R^2_{\text{Within}} = 0.084$) and **$N = 892$** in Model 5 ($R^2 = 0.897$, $R^2_{\text{Within}} = 0.126$), reducing dependent-variable missingness from `764` to `12` observations.
  * In Model 4, `dependency_ratio_old_age` is positive and statistically significant at the 1% level (**$+2.690^{***}$**, $SE = 0.909$): a 1 percentage-point rise in the old-age dependency ratio corresponds to a **2.69 percentage-point increase in the Debt-to-GDP ratio**, holding country and year fixed effects constant.
  * Real per-capita GDP growth (`gdp_pc_growth_pct`) acts as a statistically significant fiscal stabilizer via the denominator effect (**$-0.478^{*}$** in Model 4; **$-0.681^{**}$** in Model 5).
  * In Model 5, premature chronic disease mortality (`chronic_ncd_mortality_30_70_pct`) exerts a strong positive pressure on public debt (**$+5.079^{***}$**, $SE = 1.844$), while the negative interaction term (`dependency_ratio_old_age × chronic_ncd_mortality_30_70_pct` $= -0.141^{*}$, $p < 0.1$) captures a **mortality selection effect**: in countries with higher premature working-age NCD mortality, fewer individuals survive into advanced old age, partially dampening the marginal fiscal impact of the dependency ratio.
* **Health Capital vs. Chronological Ageing on Economic Growth (Models 1–3):**
  * In the full EU/OECD specification (`Model 2`, $N = 946$, $R^2_{\text{Within}} = 0.383$), chronological old-age dependency (`0.001`) has no statistically significant direct drag on `log_gdp_pc` once health quality is controlled for. Instead, premature chronic NCD mortality (`-0.029**`, $SE = 0.014$) and infant mortality (`-0.035***`, $SE = 0.006$) drive within-country per-capita output losses—a 1 percentage-point reduction in premature NCD mortality (`30–70`) is associated with approximately **2.9% higher GDP per capita**.
  * In the EU-27 sub-sample (`Model 3`, $N = 428$), subjective self-reported chronic morbidity from EU-SILC (`eu_chronic_morbidity_pct` $= 0.001$) is statistically indistinguishable from zero, highlighting cross-national reporting and diagnostic heterogeneity compared to objective epidemiological mortality metrics.

---

#### 3. Thesis Alignment & Structural Coherence (*Working Index 3.0*)
* **Empirical Validation of Core Thesis Hypotheses (Chapter 3 — *Regional and Global Perspectives*):**
  * **Healthy Ageing vs. Pure Demographic Determinism:** The divergence between Model 1 and Model 2 directly substantiates the thesis's central economic argument: population ageing does not mechanically depress per-capita output if accompanied by morbidity compression; rather, **unmanaged chronic disease burden in the 30–70 working-age cohort** is the primary channel eroding macroeconomic productivity.
  * **Sovereign Debt Vulnerability in Rapidly Ageing Economies:** Models 4 and 5 establish the macro-fiscal benchmark against which Italy (`ITA`) is evaluated, demonstrating why high-debt, rapidly ageing economies face compounding fiscal pressure when weak per-capita growth coincides with rising old-age dependency.
  * **Methodological Bridge to Chapter 2 (Italy Micro-Perspective) & Chapter 4 (Workforce & Technology):** The finding that national survey self-reports (`EU-SILC`) mask underlying epidemiological heterogeneity motivates the transition to **Chapter 2**, which disaggregates objective regional health, demographic, and occupational morbidity indicators across **Italy's 20 regions** using administrative micro-data from **ISTAT**, **INAIL**, and the **Ministry of Health**.

  ### Phase 7: Git Branch Topology & Offline Development Worktree Standard (`2026-12-04`)

* **Repository State Synchronization:**
  * Merged Chapter 3 pull request (`PR #2`, commit `77b2787`) into `main` on GitHub and deleted the remote `origin/dev` branch to enforce a clean trunk-based remote repository (`main` only between active PR cycles).
  * Executed `git fetch --prune origin` and `git reset --hard origin/main` across both local worktrees (`Thesis_Ageing_Analysis_R` on `main` and `Thesis_Ageing_Analysis_R_dev` on `dev`), followed by `git branch --unset-upstream` in the development worktree to eliminate stale `refs/remotes/origin/dev` tracking warnings.
* **Adopted Local-First Worktree Protocol:**
  * **Offline Development (`Thesis_Ageing_Analysis_R_dev`):** Designated as the primary local `dev` sandbox for iterative script development, data ingestion, and econometric modeling without requiring a persistent remote `dev` branch.
  * **Controlled Remote Sync:** Remote `origin/dev` is instantiated on demand exclusively when opening a Pull Request (`git push -u origin dev`) and pruned immediately post-merge into `main`.

  ### Phase 8: Chapter 3 Institutional Source Provenance, Codebook & Attribution Standard (`2026-12-04`)

#### 1. Repository Artifacts Created & Modified
* **Python Ingestion & Metadata Pipeline (`05_Scripts/`):**
  * `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.2.py` *(Created / Upgraded from v1.0.1)*: Embedded row-level debt provenance tracking (`debt_source_provenance` distinguishing `IMF WEO (GGXWDG_NGDP)` vs. `World Bank WDI (GC.DOD.TOTL.GD.ZS)`), automated machine-readable variable codebook generation, and bottom institutional source captions credited to **Marco Crapanzano** across all exported figures.
  * Rebuilt local Python virtual environment (`.venv`, Python `3.14` / Pandas `3.1.2` / `wbgapi 1.0.14` / `eurostat 1.1.1`) inside the consolidated `Thesis_Ageing_Analysis_R` repository directory on the external Samsung 990 Pro SSD.
* **Provenance Codebooks (`02_Data_Wrangle/`):**
  * `02_Data_Wrangle/ch3_eu_oecd_codebook.csv` & `02_Data_Wrangle/ch3_eu_oecd_codebook.md` *(Created)*: Full variable-level registry mapping all 32 panel columns to exact institutional databases (*World Bank WDI*, *WHO GHO*, *IMF WEO*, *Eurostat EU-SILC*), indicator codes, units of measurement, and UTC retrieval timestamps.
* **R Econometric Script & Tables (`03_Models/` & `04_Outputs/ch3_eu_oecd/`):**
  * `03_Models/02_ch3_eu_oecd_panel_econometrics_1.0.3.R` *(Created / Upgraded from v1.0.2)*: Added publication-ready variable labels (`coef_map`), plain LaTeX numeric formatting (`options("modelsummary_format_numeric_latex" = "plain")`), and explicit institutional source footnotes attributed to **Marco Crapanzano** in `table_ch3_panel_regressions.md` and `table_ch3_panel_regressions.tex`.
  * `04_Outputs/ch3_eu_oecd/fig_ch3_dependency_vs_debt.png` & `fig_ch3_le_vs_hale_gap.png` *(Regenerated & Visually Verified)*: Confirmed clean layout and bottom source attribution (`Source: Marco Crapanzano's elaboration on World Bank WDI ... and IMF WEO ...`).

#### 2. Visual & Empirical Verification (`fig_ch3_dependency_vs_debt.png`)
* **Cross-Sectional Positioning (2020–2023):** Visually confirmed the positive structural gradient between total age dependency and general government gross debt across EU-27 and OECD economies, highlighting Japan (`JPN`, ~70% dependency, ~220% debt/GDP) at the upper extreme and positioning Italy (`ITA`, ~57% dependency, ~134% debt/GDP) alongside Greece (`GRC`) and France (`FRA`) in the high-debt, rapidly ageing cluster, contrasted against lower-debt high-dependency peers such as Sweden (`SWE`) and Germany (`DEU`).
* **Standard Established for Subsequent Chapters:** All future ingestion pipelines, codebooks, regression tables, and figures (starting with Chapter 2 regional micro-data) will enforce row-level source provenance and explicit attribution to **Marco Crapanzano**.

### Phase 9: World Bank Data Visualization Standards, Dual-Chart Architecture & Major Nation Readability (`2026-12-04`)

#### 1. Repository Artifacts Created & Modified
* **Shared Visualization Style Module (`05_Scripts/`):**
  * `05_Scripts/wb_style_viz.py` *(Created)*: Enshrined official World Bank Data Visualization Style Guidelines as a repository-wide standard across all thesis chapters. Configured a colorblind-safe institutional palette (`#002244` Deep Navy for EU & OECD, `#0071BC` Cerulean Blue for OECD Only, `#009CA6` Teal for EU Only, and `#C8102E` High-Contrast Crimson for Italy Benchmark), clean sans-serif typography, spine removal (`top`/`right` disabled), horizontal-only gridlines, left-aligned title/subtitle hierarchy, and standardized footer attribution credited to **Marco Crapanzano**.
* **Python Ingestion & Dual-Chart Pipeline (`05_Scripts/`):**
  * `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.3.py` *(Created / Upgraded from v1.0.2)*: Integrated `wb_style_viz.py`, replaced raw snake_case legend titles (`bloc_group`, `pop_retired_65plus_pct`) with a clean horizontal top-aligned legend outside the plot area, expanded non-overlapping country annotations to cover all 20 major G7/EU/benchmark nations (`ITA`, `JPN`, `DEU`, `FRA`, `GBR`, `USA`, `CAN`, `ESP`, `GRC`, `PRT`, `NLD`, `BEL`, `POL`, `SWE`, `FIN`, `DNK`, `KOR`, `AUS`, `CHE`, `ISR`), and implemented a **dual-chart standard (2 complementary chart types per analytical theme)**.
* **Publication Figures (`04_Outputs/ch3_eu_oecd/`):**
  * `fig_ch3_dependency_vs_debt.png` *(Regenerated)*: Cross-sectional bubble scatter (`2020–2023`) with sample median quadrant guides, non-overlapping major-nation labels, and unified top legend.
  * `fig_ch3_dependency_vs_debt_trajectories.png` *(Created)*: Two-panel longitudinal trajectory chart (`2000–2023`) comparing **Italy (`ITA`)** against G7 peers (`JPN`, `DEU`, `FRA`, `USA`) and the `EU-27 Average` across both old-age dependency and sovereign debt-to-GDP.
  * `fig_ch3_le_vs_hale_gap.png` *(Regenerated)*: Ranked World Bank-style dumbbell chart of Total Life Expectancy (`LE`) vs. Healthy Life Expectancy (`HALE`) across all 43 countries with morbidity-gap year annotations for major economies and Italy highlighted.
  * `fig_ch3_ncd_vs_healthy_share.png` *(Created)*: Cross-sectional scatter plotting premature chronic NCD mortality (`ages 30–70`) against healthy life share (`HALE / LE %`), visually substantiating Model 2's econometric findings.

#### 2. Methodological & Visual Audit Compliance
* **International Best-Practice Alignment:** Eliminated legend overlap, raw variable names, and label collisions, ensuring every figure meets World Bank publication standards for visual clarity, accessibility, and institutional source traceability (`Source: Marco Crapanzano's elaboration on ...`).
* **Review Efficiency:** Generating two complementary visual perspectives per empirical theme (cross-sectional positioning + longitudinal trajectory / structural mechanism) provides direct visual triangulation for thesis defense and peer review, establishing the visual template for **Chapter 2 (Italy Regional Micro-Perspective)**.

### Phase 10: Standalone Figure Decomposition, Major-Economy Scatter Filtering & Complete Morbidity Annotations (`2026-12-04`)

#### 1. Repository Artifacts Created & Modified
* **Python Ingestion & Dual-Chart Pipeline (`05_Scripts/`):**
  * `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.4.py` *(Created / Upgraded from v1.0.3)*: Filtered cross-sectional scatter plots (`fig_ch3_dependency_vs_debt.png` and `fig_ch3_ncd_vs_healthy_share.png`) exclusively to the 20 benchmark economies (`MAJOR_NATIONS`) to eliminate unlabeled background bubble clutter and text collisions; added `+XX.Xy` morbidity-gap annotations across all 43 rows in `fig_ch3_le_vs_hale_gap.png`; and decomposed the combined longitudinal trajectory panel into two standalone full-width figures with direct end-of-line country labels.
* **Standalone Publication Figures (`04_Outputs/ch3_eu_oecd/`):**
  * `fig_ch3_dependency_vs_debt.png` *(Regenerated)*: Major-economies cross-sectional bubble scatter (`2020–2023`) with zero unlabeled points, leader lines for tight European clusters (`BEL`, `PRT`, `GBR`, `NLD`, `CHE`), and clean median quadrant guides.
  * `fig_ch3_old_age_dependency_trajectory.png` *(Created — replaces combined Panel A)*: Standalone longitudinal time series (`2000–2023`) tracking `ITA` against `JPN`, `DEU`, `FRA`, `USA`, and the `EU-27 Average` for the old-age dependency ratio (`SP.POP.DPND.OL`).
  * `fig_ch3_sovereign_debt_trajectory.png` *(Created — replaces combined Panel B)*: Standalone longitudinal time series (`2000–2023`) tracking `ITA` against G7 peers and the `EU-27 Average` for general government gross debt (`GGXWDG_NGDP` / `GC.DOD.TOTL.GD.ZS`).
  * `fig_ch3_le_vs_hale_gap.png` *(Regenerated)*: Ranked World Bank-style dumbbell chart displaying `+XX.Xy` (`LE - HALE`) gap values on all 43 EU-27 and OECD economies with `Italy (ITA)` highlighted in crimson.
  * `fig_ch3_ncd_vs_healthy_share.png` *(Regenerated)*: Major-economies scatter plot of premature chronic NCD mortality (`30–70`) against healthy life share (`HALE / LE %`) with zero overlapping labels.
  * `fig_ch3_dependency_vs_debt_trajectories.png` *(Removed)*: Deprecated combined two-panel figure superseded by standalone trajectory exports.

#### 2. Visual Audit & Modularity Alignment
* **Modular Reusability Across Chapters:** Splitting the longitudinal trajectories into independent figures enables single-variable citation across Chapter 1 (macro-fiscal background), Chapter 3 (international comparison), and defense slides without cropping or layout distortion.
* **Complete Visual Traceability:** Every chart enforces World Bank colorblind-safe styling, zero unlabeled scatter clutter, 100% numeric annotation coverage on ranked dumbbell bars, and explicit provenance credited to **Marco Crapanzano**.

### Phase 11: Project-Bundled Open-Source Typography (`assets/fonts/`), R/CoreText Plotting Migration & Repository Archiving (`2026-12-04`)

#### 1. Repository Artifacts Created, Migrated & Archived
* **Typography Assets (`assets/fonts/`):**
  * Bundled static TrueType font masters directly inside the repository root (`Inter-Regular.ttf`, `Inter-SemiBold.ttf`, `Inter-Bold.ttf`, `JetBrainsMono-Bold.ttf`) to eliminate OS-level font fallback discrepancies and guarantee deterministic kerning across environments.
* **R Visualization Architecture (`03_Models/`):**
  * `03_Models/wb_style_theme.R` *(Created)*: Established the shared R `ggplot2` + `ragg` + `systemfonts` visual standard powered by macOS CoreText/HarfBuzz glyph shaping (`ragg::agg_png`, `300 DPI`, PNG-only exports), locked World Bank DECDG colorblind-safe palettes (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` High-Contrast Crimson), top-aligned horizontal legends, and standardized institutional attribution to **Marco Crapanzano**.
  * `03_Models/03_ch3_eu_oecd_visualizations_1.0.0.R` *(Created)*: Migrated all five Chapter 3 publication figures (`fig_ch3_dependency_vs_debt.png`, `fig_ch3_old_age_dependency_trajectory.png`, `fig_ch3_sovereign_debt_trajectory.png`, `fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png`) to R/`ragg` with physics-based `ggrepel` label collision avoidance, completely eliminating subpixel text wobble and label overlap.
* **Streamlined Python Data Pipeline & Version Archiving (`05_Scripts/` & `03_Models/`):**
  * `05_Scripts/01_ch3_eu_oecd_macro_ingestion_1.0.5.py` *(Created / Upgraded from v1.0.4)*: Removed redundant Matplotlib plotting code so Python remains strictly dedicated to multi-source API ingestion, harmonization, summary CSV exports, and provenance codebooks.
  * `05_Scripts/past_versions/` & `03_Models/past_versions/` *(Created)*: Archived superseded script iterations (`01_ch3_eu_oecd_macro_ingestion_1.0.0..py` through `1.0.4.py`, `wb_style_viz.py`, and `02_ch3_eu_oecd_panel_econometrics_1.0.0.R` through `1.0.2.R`) to maintain a clean, single-source-of-truth workspace.

#### 2. Architectural & Quality Assurance Summary
* **Strict Language Separation:** Python (`05_Scripts/`) owns API ingestion, wrangling, and provenance metadata; R (`03_Models/`) owns panel econometrics and CoreText-rendered publication graphics.
* **Chapter 3 Closure & Readiness for Chapter 2:** With Chapter 3's data pipeline, econometric models, provenance codebooks, and standalone World Bank-standard figures finalized and archived cleanly, development now proceeds to **Chapter 2 (Italy Regional Micro-Perspective: ISTAT, INAIL, and Ministry of Health)**.

### Phase 12: Ultra-HD 600-DPI Print-Grade Rendering Upgrade (`2026-12-04`)

#### 1. Repository Artifacts Updated & Regenerated
* **R Visualization Style Theme (`03_Models/wb_style_theme.R`):**
  * Upgraded `save_wb_plot()` default export resolution from `300 DPI` to **600 DPI Ultra-HD** (`scaling = 1.0`) via `ragg::agg_png`, doubling pixel density (`~6840 × 4500 px` on standard landscape figures and `~6360 × 7920 px` on the 43-nation ranked dumbbell chart) while preserving exact proportional stroke weights, CoreText kerning, and World Bank margins.
* **Chapter 3 Publication Figures (`04_Outputs/ch3_eu_oecd/`):**
  * Regenerated all five standalone Chapter 3 PNG figures at `600 DPI` (`fig_ch3_dependency_vs_debt.png`, `fig_ch3_old_age_dependency_trajectory.png`, `fig_ch3_sovereign_debt_trajectory.png`, `fig_ch3_le_vs_hale_gap.png`, and `fig_ch3_ncd_vs_healthy_share.png`) via `/usr/local/bin/Rscript 03_Models/03_ch3_eu_oecd_visualizations_1.0.0.R` and verified pixel dimensions and DPI metadata with macOS `sips`.

#### 2. Readiness for Chapter 2
* All Chapter 3 data pipelines, econometric specifications, provenance codebooks, and `600 DPI` World Bank-styled figures are complete and archived. Next phase initiates the **Chapter 2 Italy Regional Micro-Perspective** (`05_Scripts/03_ch2_italy_regional_ingestion_1.0.0.py`).

### Phase 13: Commission-Ready Audit Restructuring & Chronological Log Archiving (`2026-12-05`)

#### 1. Documentation Artifacts Updated & Archived
* **`Research_Development_Audit_Log.md` (Streamlined Executive Audit):**
  * Restructured the root audit document from a 12-phase chronological developer changelog into a concise, thematic methodological dossier tailored for thesis supervisors and the academic examination commission—organizing governance standards, Chapter 3 API provenance, two-way fixed-effects empirical results (`Models 1–5`), and `600 DPI` World Bank DECDG visual specifications into direct lookup tables.
* **`snippet.md` (Granular Chronological Engineering Log):**
  * Preserved the complete step-by-step chronological history (`Phases 1–12`), including runtime environment diagnostics, dependency resolution notes, and iterative script evolution, as a dedicated engineering reference archive.

#### 2. Repository Readiness
* All Chapter 3 code, `600 DPI` visualizations, econometric tables, and commission-facing documentation are synchronized and verified. Development is ready to proceed to **Chapter 2 (Italy Regional Micro-Perspective: ISTAT, INAIL, and Ministry of Health)**.

### Phase 14: Mandatory Source-Year Provenance Standard in Shared R Style Theme (`2026-12-05`)

#### 1. Repository Artifacts Updated & Verified
* **Shared R Visualization Style Theme (`03_Models/wb_style_theme.R`):**
  * Promoted dynamic source-year extraction (`wb_year_span()`) and standardized source-year caption formatting (`wb_source_caption(source_detail, year_span)`) into the global repository style module so every figure across Chapter 3 and upcoming Chapter 2 automatically displays exact observation windows (`YYYY–YYYY` or `YYYY`) alongside institutional indicator codes and attribution to **Marco Crapanzano**.
* **Chapter 3 Visualization Pipeline (`03_Models/03_ch3_eu_oecd_visualizations_1.0.0.R` & `04_Outputs/ch3_eu_oecd/`):**
  * Integrated explicit observation and source year spans into all five 600-DPI Ultra-HD PNG figures (`fig_ch3_dependency_vs_debt.png`, `fig_ch3_old_age_dependency_trajectory.png`, `fig_ch3_sovereign_debt_trajectory.png`, `fig_ch3_le_vs_hale_gap.png`, and `fig_ch3_ncd_vs_healthy_share.png`) and verified backward compatibility across the shared theme.

#### 2. Repository Readiness
* The global visualization theme (`03_Models/wb_style_theme.R`) and Chapter 3 empirical outputs are finalized and locked. Development now moves directly to **Chapter 2: Italy Regional Micro-Perspective (`05_Scripts/03_ch2_italy_regional_ingestion_1.0.0.py`)** integrating **ISTAT**, **INAIL**, and **Ministry of Health / ISS Sistema PASSI** regional datasets.

## Phase 15: Chapter 2 Regional Econometrics & Workforce Ageing Expansion + Repository Hygiene

- **Chapter 2 Regional Econometrics (`03_Models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`)**: Implemented two-way fixed effects (`istat_code` + `year`) panel regressions with region-clustered standard errors across Italy's 20 regions (`2002–2023`), testing older-worker employment (`55–64`), Mezzogiorno (`South & Islands`) interaction effects, regional GDP per capita (PPS), and hospital bed capacity (`per 100k`), exported to Markdown and LaTeX (`table_ch2_regional_regressions.md` / `.tex`).
- **Chapter 2 Baseline Regional Visualizations (`03_Models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R`)**: Rendered 4 standalone 600-DPI Ultra-HD figures (`fig_ch2_italy_regional_old_age_index.png`, `fig_ch2_italy_regional_emp_vs_dependency.png`, `fig_ch2_italy_macro_area_trajectories.png`, `fig_ch2_italy_hospital_beds_vs_ageing.png`) using `wb_style_theme.R` and `ragg`.
- **Workforce Ageing Ingestion Upgrade (`05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py`)**: Archived `1.0.0.py` to `past_versions/` and added regional cohort labor-force headcounts (`lf_15_24_ths`, `lf_25_54_ths`, `lf_55_64_ths`, `lf_15_64_ths`), `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, male/female `55–64` employment rates (`older_worker_gender_gap_pct`), and adult lifelong learning (`lifelong_learning_25_64_pct`).
- **Deep Workforce Ageing Visualizations (`03_Models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R`)**: Rendered 4 standalone 600-DPI Ultra-HD workforce figures (`fig_ch2_italy_mature_workforce_trajectory.png`, `fig_ch2_italy_workforce_replacement_ratio.png`, `fig_ch2_italy_older_worker_gender_gap.png`, `fig_ch2_italy_upskilling_vs_mature_workforce.png`), fixing `scale_y_discrete()` ordering after `theme_wb()`.
- **Directory & Asset Alignment**: Organized Chapter 3 artifacts into `ch3_eu_oecd/` subdirectories, restored `05_Scripts/wb_style_viz.py` from `past_versions/`, removed `05_Scripts/__pycache__/`, and relocated `snippet.md` into `assets/`.

## Phase 16: Chapter 4 Sectoral & Cross-National Workforce Ageing Suite + Cache Cleanup

- **Chapter 4 Ingestion (`05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py`)**: Built cross-national and sectoral panel ingestion (`2005–2024`) across Italy, EU-27/EEA, and OECD comparators using Eurostat LFS (`lfsa_egan2`, `lfsi_emp_a`) and adult learning (`trng_lfse_01`) across NACE Rev. 2 sectors (`TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), computing mature workforce share (`55+`), senior (`65+`) share, and older-worker training gaps.
- **Chapter 4 Econometrics (`03_Models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R`)**: Estimated country-sector and country-year fixed-effects models with country-clustered standard errors for sectoral mature share, older-worker employment (`55–64`), senior (`65+`) share, and adult training, exporting `table_ch4_workforce_regressions.md` and `.tex`.
- **Chapter 4 Visualizations (`03_Models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`)**: Rendered 4 standalone 600-DPI Ultra-HD figures (`fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, `fig_ch4_older_worker_training_gap.png`) using `wb_style_theme.R` and `ragg`.
- **Environment Maintenance**: Purged `.venv` pip cache (`50.4 MB` reclaimed across 144 files and 297 directories).

## Phase 17: Chapter 5 Technological & Healthcare Workforce Ageing Suite

- **Chapter 5 Ingestion (`05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py`)**: Built cross-national panel ingestion (`2010–2024`) across Italy, EU-27/EEA, and OECD comparators covering digital skills (`isoc_sk_dskl_i21`, `indic_is = I_DSK2_BAB`, `unit = PC_IND`) disaggregated via exact `ind_type` codes (`Y55_74` vs. `Y25_54`), practicing nurse density (`hlth_rs_prsns`), hospital bed capacity (`hlth_rs_bdsrg`), older-worker employment (`lfsi_emp_a`), and adult training (`trng_lfse_01`), exporting `ch5_tech_health_raw.csv`, `ch5_tech_health_panel.csv`, and codebooks.
- **Chapter 5 Econometrics (`03_Models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R`)**: Estimated two-way country and year fixed-effects panel regressions with country-clustered standard errors linking older-adult digital skills (`55–74`), older-worker employment (`55–64`), adult training, nursing density, and hospital bed capacity, exporting `table_ch5_tech_health_regressions.md` and `.tex`.
- **Chapter 5 Visualizations (`03_Models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R`)**: Built 4 standalone 600-DPI Ultra-HD figures (`fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_practicing_physicians_per_100k.png`, `fig_ch5_older_workforce_vs_digital_skills.png`) using `wb_style_theme.R` and `ragg`.
- **Repository Hygiene**: Verified `05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py` restoration against `HEAD`.

## Phase 18: Chapter 6 Conclusions — Draghi Competitiveness Parallel & Policy Agenda

- **Chapter 6 Synthesis (`05_Scripts/ch6_conclusions/01_ch6_conclusions_synthesis_1.0.0.py`)**: Consolidated harmonized cross-country indicators from Chapters 4 and 5 (`older_emp_rate_55_64_pct`, `training_rate_55_64_pct`, `mature_workforce_share_pct`, `dig_skills_55_74_pct`, `dig_skills_25_54_pct`, `digital_age_gap_pp`, `nurses_per_100k`, and `hospital_beds_per_100k`) into `ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv`, and `table_ch6_draghi_thesis_synthesis.csv`/`.md` comparing Italy against EU & OECD peers, all peers, and top-quartile benchmarks.
- **Chapter 6 Visualizations (`03_Models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R`)**: Rendered 2 standalone 600-DPI figures (`fig_ch6_policy_quadrant_retention_digital.png` and `fig_ch6_italy_benchmark_gaps.png`) using `wb_style_theme.R` and `ragg` to frame active ageing, skill-biased digital readiness, and policy priorities alongside Mario Draghi's competitiveness analysis.

## Phase 19: Chapter 6 Synthesis & Policy Roadmap (`6.1–6.3` Matrix & Roadmap Figure)

- **6.1–6.3 Integrated Policy & Implementation Matrix**: Structured multi-horizon policy recommendations across **Short-Term (1–2y)**, **Medium-Term (3–5y)**, and **Long-Term (5–10y)** horizons aligned to **Fiscal Stabilization**, **Workforce Retention & Wellbeing**, and **Age-Tech Scaling** alongside empirical thesis findings and Mario Draghi's competitiveness report.
- **Policy Roadmap Visualization (`03_Models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R`)**: Authored script to render `fig_ch6_integrated_policy_roadmap.png` *(Scheduled — Author's synthesis)* at 600 DPI via `wb_style_theme.R` and `ragg`.

## Phase 20: End-to-End Pipeline Verification (Chapters 2–6), Cohort Aggregation Fix & Command Reference (`2026-12-05`)

- **Chapter 2 Prime-Age Cohort Fix (`05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py`)**: Diagnosed zero non-null values in `lf_25_54_ths`, `lf_total_15plus_ths`, and `mature_workforce_share_55plus_pct` caused by `Y25-54` not existing as a single age code in Eurostat `lfst_r_lfp2act`; added in-memory dataset caching (`_EUROSTAT_CACHE`) and derived `lf_25_54_ths` by summing `Y25-34 + Y35-44 + Y45-54` (`min_count=1`), restoring full population across Chapter 2 econometrics and 600-DPI visualizations.
- **Python Environment Provisioning**: Installed `wbgapi` and `requests` into `.venv` to enable `05_Scripts/ch3_eu_oecd/01_ch3_eu_oecd_macro_ingestion_1.0.5.py`.
- **Full Multi-Chapter Pipeline Run (Chapters 2–6)**: Executed ingestion, panel econometrics, and 600-DPI `ragg` visualization scripts across Chapters 2, 3, 4, 5, and 6 without halting errors.
- **Repository Commands Reference (`assets/repository_commands_reference.md`)**: Documented grouped inspection (`ls`/`find`), environment, execution, diagnostic, and Git maintenance commands for quick repository upkeep.

