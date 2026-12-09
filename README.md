# Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives

| Metadata | Details |
| :--- | :--- |
| **Author** | Marco Crapanzano |
| **Programme** | Master of Science (MSc) in Health Economics (`LM-56`), Faculty of Economics, Sapienza University of Rome |
| **Tech Stack** | Python `3.14` (`pandas`, `numpy`, `eurostat`, `wbgapi`, `requests`, `ruff`) · R `4.6.2` (`tidyverse`, `fixest`, `modelsummary`, `ragg`, `conflicted`, `ggrepel`, `systemfonts`) |
| **Outputs** | 5 Harmonized Panels + Ch. 1 Snapshots · 7 Summary, Econometric & Synthesis Tables (`Tables 1.1–1.2`, `Tables 2.1–6.1`) · 41 Print-Ready 600-DPI Figures |
| **License** | Apache License, Version 2.0 (`LICENSE`) |

---

## Table of Contents
1. [Abstract & Research Overview](#1-abstract--research-overview)
2. [Empirical Architecture & Chapter Matrix](#2-empirical-architecture--chapter-matrix)
3. [Repository Architecture (TIER & FAIR Aligned)](#3-repository-architecture-tier--fair-aligned)
4. [Data Provenance & Statistical Taxonomies](#4-data-provenance--statistical-taxonomies)
5. [Methodological & Software Engineering Standards](#5-methodological--software-engineering-standards)
6. [System Requirements & Environment Setup](#6-system-requirements--environment-setup)
7. [Reproducible Execution & Verification](#7-reproducible-execution--verification)
8. [Documentation & Audit Index](#8-documentation--audit-index)
9. [Citation & License](#9-citation--license)

---

## 1. Abstract & Research Overview

This repository houses the end-to-end empirical pipeline, longitudinal datasets, two-way fixed-effects econometric models, and publication-grade visualizations for a Master's dissertation in Health Economics (`LM-56`, Sapienza University of Rome). The study investigates how population ageing interacts with demographic structures and late-career (`55–64`) cohort weights, sub-national economic disparities, sovereign debt sustainability, sectoral labor-force retention, adult lifelong learning, generational digital readiness, and healthcare system capacity.

To ensure full reproducibility and strict separation of concerns, the workflow is split into two deterministic layers:
- **Data Engineering & Harmonization (`05_scripts/`, Python `3.14`):** Automates institutional API extraction (`Eurostat`, `ISTAT`, `World Bank WDI`, `WHO GHO`, `IMF WEO`), enforces strict cohort and taxonomy filtering, preserves structural missingness without silent interpolation, and generates machine- and human-readable codebooks (`02_data_processed/`).
- **Econometric Estimation & Visualization (`03_models/`, R `4.6.2`):** Estimates two-way fixed-effects panel regressions via `fixest::feols()` with unit-clustered standard errors (`modelsummary`) and renders deterministic 600-DPI raster graphics (`ggplot2` + `ragg` + `ggrepel`) styled under World Bank DECDG visual guidelines (`04_outputs/`).

---

## 2. Empirical Architecture & Chapter Matrix

Chapters 1 through 6 establish the demographic baseline and execute the empirical pipeline:

| Chapter & Analytical Pillar | Sample & Horizon | Python Ingestion / Study (`05_scripts/`) | R Models & Viz (`03_models/`) | Verified Outputs (`04_outputs/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Ch. 1: Demographic Structure & `55–64` Cohort Baseline**<br>*Age-sex pyramids, `65+`/`80+` shares, dependency/support ratios & `55–64` workforce cohort metrics* | 51 nations & 21 Italian NUTS-2 units<br>(`2025` wave with 10-year shifts) | `ch1_demographics/`<br>`ch1_*_ingestion.py`<br>`ch1_other_demographic_study.py`<br>`ch1_age55_64_workforce_study.py` | `ch1_demographics/`<br>`01_ch1_italy_pyramids_viz_1.0.0.R` through `04_ch1_age55_64_workforce_1.0.0.R` | `table_ch1_demographic_significance.{csv,md}`<br>`table_ch1_age55_64_workforce.{csv,md}`<br>`17` 600-DPI `.png` figures + 4 snapshot CSVs |
| **Ch. 2: Italy Regional Micro-Perspective**<br>*Sub-national disparities, Mezzogiorno divergence, hospital beds & cohort labor supply* | 20 Italian NUTS-2 regions<br>(`2002–2024` panel; `2002–2023` econometrics) | `ch2_italy_regional/`<br>`italy_regional_ingestion.py` | `01_ch2_italy_regional_econometrics_1.0.0.R`<br>`02_ch2_italy_regional_visualizations_1.0.0.R`<br>`03_ch2_italy_workforce_ageing_viz_1.0.0.R` | `table_ch2_regional_regressions.{md,tex}`<br>`8` 600-DPI `.png` figures + 2 diagnostic CSVs |
| **Ch. 3: EU-27 & OECD Macro-Fiscal & Health**<br>*GDP per capita, harmonized sovereign debt, `LE` vs. `HALE`, & premature NCD mortality* | 43 EU-27 & OECD economies<br>(`2000–2024` panel; `2000–2023` econometrics) | `ch3_eu_oecd/`<br>`eu_oecd_macro_ingestion.py` | `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`<br>`03_ch3_eu_oecd_visualizations_1.0.0.R` | `table_ch3_panel_regressions.{md,tex}`<br>`5` 600-DPI `.png` figures + 2 diagnostic CSVs |
| **Ch. 4: Workforce Ageing Dynamics**<br>*NACE Rev. 2 sectoral mature (`55+`) & senior (`65+`) shares, cohort exit & training gaps* | Italy & EU/OECD peers across 8 NACE Rev. 2 sectors<br>(`2005–2024`) | `ch4_workforce_ageing/`<br>`workforce_ageing_ingestion.py` | `01_ch4_workforce_ageing_econometrics_1.0.0.R`<br>`02_ch4_workforce_ageing_visualizations_1.0.0.R` | `table_ch4_workforce_regressions.{md,tex}`<br>`4` 600-DPI `.png` figures + 1 diagnostic CSV |
| **Ch. 5: Tech & Health Workforce Capacity**<br>*Generational digital skills gap (`25–54` vs. `55–74`), retention, practicing nursing & bed capacity* | Cross-national EU/OECD panel<br>(`2010–2024`) | `ch5_tech_health_workforce/`<br>`tech_health_workforce_ingestion.py` | `01_ch5_tech_health_workforce_econometrics_1.0.0.R`<br>`02_ch5_tech_health_workforce_visualizations_1.0.0.R` | `table_ch5_tech_health_regressions.{md,tex}`<br>`4` 600-DPI `.png` figures + 1 diagnostic CSV |
| **Ch. 6: Cross-Pillar Synthesis & Roadmap**<br>*Peer & top-quartile (`P75`) gap benchmarking & Draghi competitiveness policy alignment* | 18 benchmark economies<br>(`2021–2024` latest consolidated waves) | `ch6_conclusions/`<br>`conclusions_synthesis.py` | `01_ch6_conclusions_visualizations_1.0.0.R`<br>`02_ch6_policy_roadmap_visualization_1.0.0.R` | `table_ch6_draghi_thesis_synthesis.{csv,md}`<br>`3` 600-DPI `.png` figures |

---

## 3. Repository Architecture (TIER & FAIR Aligned)

All tracked directories and files adhere to lowercase `snake_case` naming (`PEP 8`), immutable raw data separation (`TIER Protocol 4.0`), and `FAIR` metadata documentation:

```text
Thesis_Ageing_Analysis_R/
├── 01_data_raw/                  # Immutable institutional API snapshots (never modified in place)
│   ├── ch1_demographics/         # Eurostat & World Bank 5-year age-sex cohort raw snapshots
│   ├── ch2_italy_regional/       # italy_nuts2_istat_raw.csv
│   ├── ch3_eu_oecd/              # wb_eu_oecd_raw.csv, who_hale_raw.csv, imf_weo_debt_raw.csv, eurostat_silc_hly_raw.csv
│   ├── ch4_workforce_ageing/     # ch4_workforce_raw.csv
│   ├── ch5_tech_health_workforce/# ch5_tech_health_raw.csv
│   └── ch6_conclusions/          # ch6_draghi_thesis_raw.csv
├── 02_data_processed/            # Harmonized panels (*_panel.csv), snapshots & codebooks (*_codebook.*)
│   ├── ch1_demographics/         # ch1_*_latest.csv
│   ├── ch2_italy_regional/       # ch2_italy_regional_panel.csv + _codebook.{csv,md}
│   ├── ch3_eu_oecd/              # ch3_eu_oecd_macro_panel.csv + _codebook.{csv,md}
│   ├── ch4_workforce_ageing/     # ch4_workforce_panel.csv + _codebook.{csv,md}
│   ├── ch5_tech_health_workforce/# ch5_tech_health_panel.csv + _codebook.{csv,md}
│   └── ch6_conclusions/          # ch6_draghi_thesis_panel.csv + ch6_draghi_thesis_codebook.csv
├── 03_models/                    # R econometric models (fixest) & 600-DPI ggplot2/ragg scripts
│   ├── wb_style_theme.R          # Shared World Bank DECDG typography, palette & ragg theme
│   ├── ch1_demographics/         # 01_italy_pyramids_viz .. 04_age55_64_workforce
│   ├── ch2_italy_regional/       # 01_econometrics, 02_regional_viz, 03_workforce_ageing_viz
│   ├── ch3_eu_oecd/              # 02_panel_econometrics, 03_visualizations
│   ├── ch4_workforce_ageing/     # 01_econometrics, 02_visualizations
│   ├── ch5_tech_health_workforce/# 01_econometrics, 02_visualizations
│   └── ch6_conclusions/          # 01_conclusions_viz, 02_policy_roadmap_viz
├── 04_outputs/                   # Publication-ready tables (Tables 1.1–1.2, 2.1–6.1) & 41 600-DPI PNGs
│   ├── ch1_demographics/         # table_ch1_demographic_significance.{csv,md}, table_ch1_age55_64_workforce.{csv,md} + 17 PNGs
│   ├── ch2_italy_regional/       # table_ch2_regional_regressions.{md,tex} + 8 PNGs + 2 CSVs
│   ├── ch3_eu_oecd/              # table_ch3_panel_regressions.{md,tex} + 5 PNGs + 2 CSVs
│   ├── ch4_workforce_ageing/     # table_ch4_workforce_regressions.{md,tex} + 4 PNGs + 1 CSV
│   ├── ch5_tech_health_workforce/# table_ch5_tech_health_regressions.{md,tex} + 4 PNGs + 1 CSV
│   └── ch6_conclusions/          # table_ch6_draghi_thesis_synthesis.{csv,md} + 3 PNGs
├── 05_scripts/                   # Modular Python API ingestion, cohort-study & synthesis pipelines
│   ├── __init__.py
│   ├── wb_style_viz.py
│   ├── ch1_demographics/         # ch1_*_ingestion.py, ch1_other_demographic_study.py, ch1_age55_64_workforce_study.py
│   ├── ch2_italy_regional/       # italy_regional_ingestion.py + past_versions/
│   ├── ch3_eu_oecd/              # eu_oecd_macro_ingestion.py + past_versions/
│   ├── ch4_workforce_ageing/     # workforce_ageing_ingestion.py
│   ├── ch5_tech_health_workforce/# tech_health_workforce_ingestion.py
│   └── ch6_conclusions/          # conclusions_synthesis.py
├── assets/
│   ├── fonts/                    # Bundled Inter & JetBrainsMono TrueType fonts for cross-OS rendering
│   ├── repository_commands_pipeline_reference.md
│   └── snippet.md
├── docs/
│   ├── audit/                    # Methodological, compliance, development log & finalization audits
│   ├── empirical_findings/       # Chapter 1–6 empirical findings, defense matrix & manuscript snippets
│   ├── reference_frameworks/     # Draghi (2024), FAIR (2016), PEP 8, Tidyverse & R reference PDFs
│   ├── curriculum_ssd_thesis_mapping.md
│   ├── mathematical_econometric_formulas_reference.md
│   ├── thesis_coding_analysis_roadmap.md
│   └── working_index_3.0.md
├── pyproject.toml                # Python package dependencies & Ruff linter configuration
├── LICENSE                       # Apache License, Version 2.0
└── README.md
```

---

## 4. Data Provenance & Statistical Taxonomies

Every series is mapped to official international statistical classifications and carries explicit source provenance:

- **Eurostat (`eurostat` API):** 5-year age-sex demographics (`demo_pjan`, `demo_r_pjangroup`), regional demographics, longevity, employment, labor force, GDP, lifelong learning, and hospital beds (`demo_r_pjanind2`, `demo_r_mlifexp`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`, `nama_10r_2gdp`, `trng_lfse_04`, `hlth_rs_bdsrg` across NUTS 2021 regions), NACE Rev. 2 sectoral employment (`lfsa_egan2`: `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), older-worker employment (`lfsi_emp_a`), adult lifelong learning (`trng_lfse_01`), digital competencies (`isoc_sk_dskl_i21`, `I_DSK2_BAB` explicitly filtered on `Y55_74` vs. `Y25_54`), SHA healthcare resources (`hlth_rs_prsns` restricted strictly to `PRACT` practicing headcounts; `hlth_rs_bdsrg`), and EU-SILC / Healthy Life Years (`hlth_silc_04`, `hlth_hlye`).
- **World Bank WDI (`wbgapi`):** 5-year demographic age-sex series, demographic dependency (`SP.POP.DPND`, `SP.POP.DPND.OL`), constant-2021 PPP GDP per capita (`NY.GDP.PCAP.PP.KD`), life expectancy (`SP.DYN.LE00.IN`), infant mortality (`SP.DYN.IMRT.IN`), and premature chronic NCD mortality (`SH.DYN.NCOM.ZS`, ages `30–70`).
- **WHO Global Health Observatory:** Healthy Life Expectancy at birth (`WHOSIS_000002`), paired with World Bank life expectancy to measure longevity-healthspan morbidity gaps (`LE - HALE`) and healthy life shares (`HALE / LE %`).
- **IMF World Economic Outlook (WEO):** General government gross debt (`GGXWDG_NGDP`), harmonized with World Bank central government debt (`GC.DOD.TOTL.GD.ZS`) fallback and row-level provenance flags (`debt_source_provenance`).
- **Italian Institutional Context:** Regional macro-areas (`North-West`, `North-East`, `Center`, `South & Islands` / *Mezzogiorno*) and institutional policy context (`ISTAT`, `INAIL`, `MEF`, `Ministry of Health`).

---

## 5. Methodological & Software Engineering Standards

1. **Econometric Identification Discipline:** All panel specifications (`Tables 2.1–5.1`) estimate two-way fixed effects (`unit + year`, or `country × sector + year` in Chapter 4) via `fixest::feols()` with standard errors clustered at the highest administrative/sovereign sampling unit (`~istat_code`, `~iso3`, or `~geo_code`). Parameters are strictly interpreted as **within-unit conditional associations** rather than structural causal claims.
2. **Transparent Missing-Value Semantics:** Unavailable 10-year cohort horizons in Chapter 1, off-survey calendar years in biennial surveys (e.g., `2022` and `2024` in Eurostat `isoc_sk_dskl_i21`), and post-2021 coverage breaks are preserved as explicit `NA` / `nan` values rather than masked by silent interpolation.
3. **Deterministic R & Python Execution:** All scripts run from the repository root using relative paths (zero machine-specific `setwd()` or `/Users/...` calls), explicit R namespace conflict resolution (`conflicted::conflict_prefer()`), and fixed random seeds (`set.seed(42)`) for `ggrepel` label placement.
4. **Publication-Grade Visual Standards:** All 41 figures render at **600 DPI** via `ragg::agg_png` using bundled `Inter` and `JetBrainsMono` fonts (`assets/fonts/`) and a colorblind-safe World Bank DECDG semantic palette (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` Crimson for Italy).

---

## 6. System Requirements & Environment Setup

### Hardware & Platform Compatibility
- **Hardware:** Minimum 64-bit dual-core CPU, 4 GB RAM, and 3 GB disk space; recommended 64-bit quad-core+ CPU (Apple Silicon M-series or modern Intel/AMD), 8–16 GB RAM, and 5 GB+ SSD space.
- **Supported OS:** **macOS** (`11+`, native `arm64` & `x86_64`), **Windows** (`10/11` 64-bit; `Rtools45` if compiling R packages from source), and **Linux** (`Ubuntu 22.04/24.04+`, `Debian`, `RHEL/Rocky/AlmaLinux`; install `libcurl`, `libssl`, `libxml2`, `libfontconfig1-dev`, `libharfbuzz-dev`, `libfribidi-dev`, `libfreetype6-dev` if building `ragg` and `systemfonts` from source).
- **Network:** Required only when re-fetching live API extracts (`05_scripts/`); R econometric and visualization scripts (`03_models/`) run fully offline against `02_data_processed/`.

### 1. Python Environment (`Python 3.14` + `.venv`)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"
```

### 2. R Environment (`R 4.6.2`)
```bash
Rscript -e 'pkgs <- c("tidyverse", "conflicted", "fixest", "modelsummary", "ragg", "scales", "ggrepel", "systemfonts"); missing <- pkgs[!vapply(pkgs, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
```

---

## 7. Reproducible Execution & Verification

Always execute commands from the **repository root** (`Thesis_Ageing_Analysis_R/`).

### Full End-to-End Pipeline (Fail-Fast Batch)
```bash
python 05_scripts/ch1_demographics/ch1_italy_pyramids_ingestion.py && \
python 05_scripts/ch1_demographics/ch1_nations_pyramids_ingestion.py && \
python 05_scripts/ch1_demographics/ch1_other_demographic_study.py && \
python 05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py && \
Rscript 03_models/ch1_demographics/01_ch1_italy_pyramids_viz_1.0.0.R && \
Rscript 03_models/ch1_demographics/02_ch1_nations_pyramids_viz_1.0.0.R && \
Rscript 03_models/ch1_demographics/03_ch1_other_demographic_study_1.0.0.R && \
Rscript 03_models/ch1_demographics/04_ch1_age55_64_workforce_1.0.0.R && \
python 05_scripts/ch2_italy_regional/italy_regional_ingestion.py && \
Rscript 03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R && \
Rscript 03_models/ch2_italy_regional/02_ch2_italy_regional_visualizations_1.0.0.R && \
Rscript 03_models/ch2_italy_regional/03_ch2_italy_workforce_ageing_viz_1.0.0.R && \
python 05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py && \
Rscript 03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R && \
Rscript 03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R && \
python 05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py && \
Rscript 03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R && \
Rscript 03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R && \
python 05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py && \
Rscript 03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R && \
Rscript 03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R && \
python 05_scripts/ch6_conclusions/conclusions_synthesis.py && \
Rscript 03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R && \
Rscript 03_models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R
```

### Code Quality & Output Integrity Checks
```bash
# 1. Python syntax & PEP 8 / Ruff lint verification
python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
ruff check 05_scripts/

# 2. Verify all 41 600-DPI figures are generated
find 04_outputs -name "fig_ch*.png" | wc -l
```

*(For individual chapter runs, VSCodium CLI workflows, Git/GitHub operations, Pandoc manuscript compilation, and macOS repository maintenance, see `assets/repository_commands_pipeline_reference.md`.)*

---

## 8. Documentation & Audit Index

- **Manuscript Architecture & Roadmap:** `docs/working_index_3.0.md` · `docs/thesis_coding_analysis_roadmap.md`
- **Empirical Findings & Defense:** `docs/empirical_findings/` (`chapter_1_*` through `chapter_6_*`, `draghi_report_citations_thesis_defense_matrix.md`, `supplementary_academic_literature_snippets_sapienza_compliant.md`, `thesis_manuscript_empirical_snippets_by_working_index.md`)
- **Methodological & Academic Audits (`docs/audit/`):** `methodological_audit.md` · `international_research_academic_coding_standards_compliance_audit.md` · `research_development_audit_log.md` · `thesis_finalization_audit_bulletproof_action_plan.md`
- **Mathematical, Curriculum & Reference Frameworks:** `docs/mathematical_econometric_formulas_reference.md` · `docs/curriculum_ssd_thesis_mapping.md` · `docs/reference_frameworks/`

---

## 9. Citation & License

- **Code & Documentation License:** Distributed under the **Apache License, Version 2.0** (see `LICENSE`).
- **Statistical Data Attribution:** Underlying primary datasets remain subject to the respective public-data attribution terms of Eurostat, ISTAT, the World Bank, the World Health Organization (WHO), and the International Monetary Fund (IMF).
- **Academic Citation:**
  > Crapanzano, M. (2026). *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* [Master's Thesis, MSc in Health Economics (LM-56), Sapienza University of Rome]. GitHub repository: `Thesis_Ageing_Analysis_R`.