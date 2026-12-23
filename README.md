# Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives

| Metadata | Details |
| :--- | :--- |
| **Author** | Marco Crapanzano |
| **Programme** | Master of Science (MSc) in Health Economics (`LM-56`), Faculty of Economics, Sapienza University of Rome |
| **Tech Stack** | Python `3.14` (`pandas`, `numpy`, `eurostat`, `wbgapi`, `requests`, `ruff`) · R `4.6.2` (`tidyverse`, `fixest`, `modelsummary`, `ragg`, `conflicted`, `ggrepel`, `systemfonts`) |
| **Outputs** | 5 Harmonized Panels + Ch. 1 & Ch. 5 Peer Snapshots · 8 Summary, Econometric & Synthesis Tables (`Tables 1.1–1.2`, `Tables 2.1–6.1` + Ch. 5 Doctors/Fertility) · 43 Print-Ready 600-DPI Figures |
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

This repository houses the end-to-end empirical pipeline, longitudinal datasets, two-way fixed-effects econometric models, and publication-grade visualizations for a Master's dissertation in Health Economics (`LM-56`, Sapienza University of Rome). The study investigates how population ageing interacts with demographic structures and late-career (`55–64`) cohort weights, sub-national economic disparities, sovereign debt sustainability, sectoral labor-force retention, adult lifelong learning, generational digital readiness, healthcare workforce capacity, and fertility dynamics.

To ensure full reproducibility and strict separation of concerns, the workflow is split into two deterministic layers:
- **Data Engineering & Harmonization (`05_scripts/`, Python `3.14`):** Automates institutional API extraction (`Eurostat`, `ISTAT`, `World Bank WDI`, `WHO GHO`, `IMF WEO`), enforces strict cohort and taxonomy filtering, tags indicator-level provenance (`*_source`) and series breaks (`dig_skills_series_break`), preserves structural missingness without silent interpolation, and generates machine- and human-readable codebooks (`02_data_processed/`).
- **Econometric Estimation & Visualization (`03_models/`, R `4.6.2`):** Estimates two-way fixed-effects panel regressions via `fixest::feols()` with unit-clustered standard errors (`modelsummary`) and renders deterministic 600-DPI raster graphics (`ggplot2` + `ragg` + `ggrepel`) styled under World Bank DECDG visual guidelines (`04_outputs/`).

---

## 2. Empirical Architecture & Chapter Matrix

Chapters 1 through 6 establish the demographic baseline and execute the empirical pipeline:

| Chapter & Analytical Pillar | Sample & Horizon | Python Ingestion / Study (`05_scripts/`) | R Models & Viz (`03_models/`) | Verified Outputs (`04_outputs/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Ch. 1: Demographic Structure & `55–64` Cohort Baseline**<br>*Age-sex pyramids, `65+`/`80+` shares, dependency/support ratios & `55–64` workforce cohort metrics* | 51 nations & 21 Italian NUTS-2 units<br>(`2025` wave with 10-year shifts) | `ch1_demographics/`<br>`ch1_italy_pyramids_ingestion.py`<br>`ch1_nations_pyramids_ingestion.py`<br>`ch1_other_demographic_study.py`<br>`ch1_age55_64_workforce_study.py` | `ch1_demographics/`<br>`01_ch1_italy_pyramids_viz_1.0.0.R`<br>`02_ch1_nations_pyramids_viz_1.0.0.R`<br>`03_ch1_other_demographic_study_1.0.0.R`<br>`04_ch1_age55_64_workforce_1.0.0.R` | `table_ch1_demographic_significance.{csv,md}`<br>`table_ch1_age55_64_workforce.{csv,md}`<br>`17` 600-DPI `.png` figures + 4 snapshot CSVs |
| **Ch. 2: Italy Regional Micro-Perspective**<br>*Sub-national disparities, Mezzogiorno divergence, hospital beds & cohort labor supply* | 20 Italian NUTS-2 regions<br>(`2002–2024` panel; `2002–2023` econometrics) | `ch2_italy_regional/`<br>`italy_regional_ingestion.py` | `01_ch2_italy_regional_econometrics_1.0.0.R`<br>`02_ch2_italy_regional_visualizations_1.0.0.R`<br>`03_ch2_italy_workforce_ageing_viz_1.0.0.R` | `table_ch2_regional_regressions.{md,tex}`<br>`8` 600-DPI `.png` figures + 2 diagnostic CSVs |
| **Ch. 3: EU-27 & OECD Macro-Fiscal & Health**<br>*GDP per capita, harmonized sovereign debt, `LE` vs. `HALE`, & premature NCD mortality* | 43 EU-27 & OECD economies<br>(`2000–2024` panel; `2000–2023` econometrics) | `ch3_eu_oecd/`<br>`eu_oecd_macro_ingestion.py` | `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`<br>`03_ch3_eu_oecd_visualizations_1.0.0.R` | `table_ch3_panel_regressions.{md,tex}`<br>`5` 600-DPI `.png` figures + 2 diagnostic CSVs |
| **Ch. 4: Workforce Ageing Dynamics**<br>*NACE Rev. 2 sectoral mature (`55+`) & senior (`65+`) shares (`Y15-74` denom.), `65+` vs. `55+` gap & training gaps* | Italy & EU/OECD peers across 8 NACE Rev. 2 sectors<br>(`2005–2024`) | `ch4_workforce_ageing/`<br>`workforce_ageing_ingestion.py` | `01_ch4_workforce_ageing_econometrics_1.0.0.R`<br>`02_ch4_workforce_ageing_visualizations_1.0.0.R` | `table_ch4_workforce_regressions.{md,tex}`<br>`4` 600-DPI `.png` figures + 1 diagnostic CSV |
| **Ch. 5: Tech, Health Workforce & Fertility**<br>*Digital skills gap (`25–54` vs. `55–74`, DigComp 2.0 break-flagged), Eurostat/WDI nurses & physicians (`per 100k`), & TFR (`2000–2024`)* | G7 + EU-27 Focus-6 (`ITA`, `DEU`, `FRA`, `JPN`, `USA`, `EU27_AVG`) + 32-unit panel (`2010–2024`; `2000–2024` WDI) | `ch5_tech_health_workforce/`<br>`tech_health_workforce_ingestion.py` | `01_ch5_tech_health_workforce_econometrics_1.0.0.R`<br>`02_ch5_tech_health_workforce_visualizations_1.0.0.R` | `table_ch5_tech_health_regressions.{md,tex}` (`N = 54, 313`)<br>`table_ch5_doctors_fertility_regressions.{md,tex}` (`N = 373, 407`)<br>`ch5_focus6_health_fertility_panel.csv`<br>`ch5_tech_health_cross_section_latest.csv`<br>`6` 600-DPI `.png` figures |
| **Ch. 6: Cross-Pillar Synthesis & Roadmap**<br>*Italy vs. `EU & OECD Mean`, `All Peers Mean` (excl. Italy), & `P75` benchmark; Draghi (2024) roadmap* | 18 benchmark economies<br>(`2021–2024` latest consolidated waves) | `ch6_conclusions/`<br>`conclusions_synthesis.py` | `01_ch6_conclusions_visualizations_1.0.0.R`<br>`02_ch6_policy_roadmap_visualization_1.0.0.R` | `table_ch6_draghi_thesis_synthesis.{csv,md}`<br>`3` 600-DPI `.png` figures |

---

## 3. Repository Architecture (TIER & FAIR Aligned)

All tracked directories and files mirror the exact repository tree (`PEP 8`, `TIER Protocol 4.0`, and `FAIR`):

```text
Thesis_Ageing_Analysis_R/
├── 01_data_raw/                  # Immutable institutional API snapshots (never modified in place)
│   ├── ch1_demographics/         # demo_pjan_nations_raw.csv, demo_r_d2jan_italy_nuts2_raw.csv,
│   │                             # demo_r_pjangroup_italy_nuts2_raw.csv, wb_nations_pyramid_cohorts_raw.csv
│   ├── ch2_italy_regional/       # italy_nuts2_istat_raw.csv
│   ├── ch3_eu_oecd/              # eurostat_silc_hly_raw.csv, imf_weo_debt_raw.csv, wb_eu_oecd_raw.csv, who_hale_raw.csv
│   ├── ch4_workforce_ageing/     # ch4_workforce_raw.csv
│   ├── ch5_tech_health_workforce/# ch5_tech_health_raw.csv
│   └── ch6_conclusions/          # ch6_draghi_thesis_raw.csv
├── 02_data_processed/            # Harmonized panels (*_panel.csv) & codebooks (*_codebook.*)
│   ├── ch1_demographics/         # 4 panels + 4 codebooks (.csv/.md)
│   ├── ch2_italy_regional/       # ch2_italy_regional_panel.csv + _codebook.{csv,md}
│   ├── ch3_eu_oecd/              # ch3_eu_oecd_macro_panel.csv + _codebook.{csv,md}
│   ├── ch4_workforce_ageing/     # ch4_workforce_panel.csv + _codebook.{csv,md}
│   ├── ch5_tech_health_workforce/# ch5_tech_health_panel.csv + _codebook.{csv,md},
│   │                             # ch5_peer_health_fertility_panel.csv, ch5_peer_health_fertility_latest.csv
│   └── ch6_conclusions/          # ch6_draghi_thesis_panel.csv + ch6_draghi_thesis_codebook.csv
├── 03_models/                    # R econometric models (fixest) & 600-DPI ggplot2/ragg scripts
│   ├── wb_style_theme.R          # Shared World Bank DECDG typography, palette & ragg theme
│   ├── ch1_demographics/         # 01_italy_pyramids_viz .. 04_age55_64_workforce
│   ├── ch2_italy_regional/       # 01_econometrics, 02_regional_viz, 03_workforce_ageing_viz
│   ├── ch3_eu_oecd/              # 02_panel_econometrics, 03_visualizations
│   ├── ch4_workforce_ageing/     # 01_econometrics, 02_visualizations
│   ├── ch5_tech_health_workforce/# 01_econometrics, 02_visualizations
│   └── ch6_conclusions/          # 01_conclusions_viz, 02_policy_roadmap_viz
├── 04_outputs/                   # 8 publication tables & 43 600-DPI PNG figures
│   ├── ch1_demographics/         # 2 tables (.csv/.md) + 4 snapshot CSVs + 17 PNGs
│   ├── ch2_italy_regional/       # table_ch2_regional_regressions.{md,tex} + 2 CSVs + 8 PNGs
│   ├── ch3_eu_oecd/              # table_ch3_panel_regressions.{md,tex} + 2 CSVs + 5 PNGs
│   ├── ch4_workforce_ageing/     # table_ch4_workforce_regressions.{md,tex} + 1 CSV + 4 PNGs
│   ├── ch5_tech_health_workforce/# table_ch5_tech_health_regressions.{md,tex}, table_ch5_doctors_fertility_regressions.{md,tex},
│   │                             # ch5_focus6_health_fertility_panel.csv, ch5_tech_health_cross_section_latest.csv + 6 PNGs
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
│   ├── fonts/                    # Inter & JetBrainsMono TrueType fonts
│   ├── chronological_engineering_development_archive.md
│   └── repository_commands_pipeline_reference.md
├── docs/
│   ├── audit/
│   │   ├── unified_audit_compliance_reproducibility_chapter_chapters_1_6.md
│   │   └── unified_audit_compliance_reproducibility_chapter_chapters_1_6.pdf
│   ├── methodology/
│   │   └── unified_methodological_chapter_chapters_1_6.md
│   ├── reference_frameworks/     # Draghi (2024), FAIR (2016), PEP 8, Tidyverse & R reference PDFs
│   ├── mathematical_econometric_statistical_formulas_reference_verified_v2.md
│   ├── mathematical_econometric_statistical_formulas_reference_verified_v2.pdf
│   └── working_index_3.0.md
├── pyproject.toml                # Python package dependencies & Ruff linter configuration
├── LICENSE                       # Apache License, Version 2.0
└── README.md
```

---

## 4. Data Provenance & Statistical Taxonomies

Every series is mapped to official international statistical classifications and carries explicit source provenance:

- **Eurostat (`eurostat` API):** 5-year age-sex demographics (`demo_pjan`, `demo_r_d2jan`, `demo_r_pjangroup`), regional demographics, longevity, employment, labor force, GDP, lifelong learning, and hospital beds (`demo_r_pjanind2`, `demo_r_mlifexp`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`, `nama_10r_2gdp`, `trng_lfse_04`, `hlth_rs_bdsrg` across NUTS 2021 regions), NACE Rev. 2 sectoral employment (`lfsa_egan2`: `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`, `Y15-74` denominator), older-worker employment (`lfsi_emp_a`, `lfsa_ergan`), adult lifelong learning (`trng_lfse_01`), digital competencies (`isoc_sk_dskl_i21`, `I_DSK2_BAB` explicitly filtered on `Y55_74` vs. `Y25_54`, tagged with `dig_skills_series_break`), SHA healthcare resources (`hlth_rs_prsns` / `hlth_res`, `hlth_rs_prsrg` / `hlth_res`, `hlth_rs_bdsrg`), and EU-SILC / Healthy Life Years (`hlth_silc_04`, `hlth_hlye`).
- **World Bank WDI (`wbgapi`):**
  - *Chapters 1 & 3:* 5-year demographic age-sex series, demographic dependency (`SP.POP.DPND`, `SP.POP.DPND.OL`), constant-2021 PPP GDP per capita (`NY.GDP.PCAP.PP.KD`), life expectancy (`SP.DYN.LE00.IN`), infant mortality (`SP.DYN.IMRT.IN`), and premature chronic NCD mortality (`SH.DYN.NCOM.ZS`, ages `30–70`).
  - *Chapter 5 (`tech_health_workforce_ingestion.py`, `2000–2024` for `ITA`, `DEU`, `FRA`, `JPN`, `USA`, `EUU`):* Nurses & midwives (`SH.MED.NUMW.P3`, converted `× 100.0` to `nurses_per_100k`), physicians (`SH.MED.PHYS.ZS`, converted `× 100.0` to `doctors_per_100k`), and total fertility rate (`SP.DYN.TFRT.IN`). Explicit `*_source` provenance tags record Eurostat vs. WDI origin, with `Derived_EU27_Mean*` tags on `EU27_AVG` aggregate rows.
- **WHO Global Health Observatory:** Healthy Life Expectancy at birth (`WHOSIS_000002`), paired with World Bank life expectancy to measure longevity-healthspan morbidity gaps (`LE - HALE`) and healthy life shares (`HALE / LE %`).
- **IMF World Economic Outlook (WEO):** General government gross debt (`GGXWDG_NGDP`), harmonized with World Bank central government debt (`GC.DOD.TOTL.GD.ZS`) fallback and row-level provenance flags (`debt_source_provenance`).

---

## 5. Methodological & Software Engineering Standards

1. **Econometric Identification Discipline:** All panel specifications (`Tables 2.1–5.1` + Ch. 5 supplementary `Table 5.2` doctors/fertility regressions) estimate two-way fixed effects (`unit + year`, or `country × sector + year` in Chapter 4) via `fixest::feols()` with standard errors clustered at the highest administrative/sovereign sampling unit (`~istat_code`, `~iso3`, or `~geo_code`). In Chapter 5, `EU27_AVG` rows are excluded from regressions and digital-skills models restrict strictly to `post_2021_digcomp_2_0`. Parameters are strictly interpreted as **within-unit conditional associations** rather than structural causal claims.
2. **Transparent Missing-Value Semantics:** Unavailable 10-year cohort horizons in Chapter 1, off-survey calendar years in biennial surveys (e.g., `2022` and `2024` in Eurostat `isoc_sk_dskl_i21`), and post-2021 coverage breaks are preserved as explicit `NA` / `nan` values rather than masked by silent interpolation.
3. **Deterministic R & Python Execution:** All scripts run from the repository root using relative paths (zero machine-specific `setwd()` or `/Users/...` calls), non-destructive `requireNamespace()` guards, explicit library imports, `stopifnot()` empty-panel guards, and fixed random seeds (`set.seed(42)`) for `ggrepel` label placement.
4. **Publication-Grade Visual Standards:** All 43 figures render at **600 DPI** via `ragg::agg_png` using bundled `Inter` and `JetBrainsMono` fonts (`assets/fonts/`) and a colorblind-safe World Bank DECDG semantic palette (`#002244` Deep Navy, `#0071BC` Cerulean Blue, `#009CA6` Teal, `#C8102E` Crimson for Italy). Focus-6 Chapter 5 health-capacity charts align strictly on a single common year (`2020` for nurses, `2022` for physicians) via `common_year_slice()`.

---

## 6. System Requirements & Environment Setup

- **Hardware:** Minimum 64-bit dual-core CPU, 4 GB RAM, 3 GB disk; recommended quad-core+, 8–16 GB RAM, 5 GB+ SSD.
- **Supported OS:** macOS (`11+`), Windows (`10/11` 64-bit; `Rtools45`), and Linux (`Ubuntu 22.04/24.04+`, `Debian`, `RHEL/Rocky/AlmaLinux`).
- **Python Environment (`Python 3.14` + `.venv`):**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  pip install --upgrade pip
  pip install -e ".[dev]"
  ```
- **R Environment (`R 4.6.2`):**
  ```bash
  Rscript -e 'pkgs <- c("tidyverse", "conflicted", "fixest", "modelsummary", "ragg", "scales", "ggrepel", "systemfonts"); missing <- pkgs[!vapply(pkgs, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
  ```

---

## 7. Reproducible Execution & Verification

Always execute commands from the **repository root** (`Thesis_Ageing_Analysis_R/`).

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
python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
ruff check 05_scripts/
find 04_outputs -name "fig_ch*.png" | wc -l   # Expected: 43
```

---

## 8. Documentation & Audit Index

- **Unified Methodological Chapter:** `docs/methodology/unified_methodological_chapter_chapters_1_6.md`
- **Unified Audit & Reproducibility Chapter:** `docs/audit/unified_audit_compliance_reproducibility_chapter_chapters_1_6.md`
- **Verified Mathematical & Econometric Formulas:** `docs/mathematical_econometric_statistical_formulas_reference_verified_v2.md`
- **Working Index & Engineering Archive:** `docs/working_index_3.0.md` · `assets/chronological_engineering_development_archive.md` · `assets/repository_commands_pipeline_reference.md`
- **Reference Frameworks:** `docs/reference_frameworks/` (Draghi 2024, FAIR 2016, PEP 8, Tidyverse, R manuals)

---

## 9. Citation & License

- **Code & Documentation License:** Distributed under the **Apache License, Version 2.0** (see `LICENSE`).
- **Statistical Data Attribution:** Underlying primary datasets remain subject to the respective public-data attribution terms of Eurostat, ISTAT, the World Bank, the World Health Organization (WHO), and the International Monetary Fund (IMF).
- **Academic Citation:**
  > Crapanzano, M. (2026). *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* [Master's Thesis, MSc in Health Economics (LM-56), Sapienza University of Rome]. GitHub repository: `Thesis_Ageing_Analysis_R`.