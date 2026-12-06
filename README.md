# Thesis Analysis Repository: Ageing Populations

**Thesis:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives* (LM-56, Sapienza University of Rome)  
**Author:** Marco Crapanzano  
**License:** Apache License, Version 2.0

## Project Overview

This repository contains the empirical code, data pipelines, econometric models, and figures for a Master's thesis examining population ageing across Italian regional micro-data, cross-national macroeconomic and health panels, sectoral labor-force dynamics, digital readiness, and healthcare workforce capacity.

Work is divided between Python (`05_scripts/`)—which handles institutional API retrieval, panel harmonization, cross-chapter synthesis, and codebook generation—and R (`03_models/`), which estimates fixed-effects panel models (`fixest`) and renders 600-DPI figures (`ggplot2` + `ragg`) and regression tables (`modelsummary`) into `04_outputs/`. Raw data extracts remain untouched once saved, while every processed panel, regression table, and figure retains source attribution and sample-period metadata so results can be traced and re-run from scratch.

## Research Focus & Chapter Scope

- **Chapter 1 (Introduction):** Sets out the research questions and multidisciplinary framing across economic, workforce, and technological dimensions.
- **Chapter 2 (Italy Regional Micro-Perspective):** NUTS-2 regional panel (`2002–2023`, 20 regions) examining demographic ageing, Mezzogiorno differences, hospital bed capacity, cohort labor-force headcounts, and adult lifelong learning.
- **Chapter 3 (EU-27 & OECD Macro-Fiscal & Health):** Cross-national panel (`2000–2024`, 43 economies) examining GDP per capita, public debt-to-GDP, life expectancy versus healthy life expectancy (`HALE`), and premature chronic disease burden.
- **Chapter 4 (Sectoral & Cross-National Workforce Ageing):** Panel dataset (`2005–2024`) across NACE Rev. 2 sectors and EU/OECD comparators tracking mature (`55+`) and senior (`65+`) workforce shares, older-worker employment (`55–64`), and training participation.
- **Chapter 5 (Technological & Healthcare Workforce Capacity):** Cross-national panel (`2010–2024`) comparing older-adult basic digital skills (`55–74` versus `25–54`), late-career employment, lifelong learning, and healthcare workforce and bed capacity.
- **Chapter 6 (Conclusions & Policy Roadmap):** Cross-chapter synthesis benchmarking Italy against EU/OECD and top-quartile peers alongside competitiveness and policy priorities.

## Data Sources & Provenance

Raw pulls are stored as fetched, and derived series record indicator codes, units, retrieval timestamps, and source provenance so data limitations remain visible during analysis and review:

- **Eurostat:** Regional labor force and demographics (`lfst_r_lfp2act`), NACE Rev. 2 employment (`lfsa_egan2`), older-worker employment (`lfsi_emp_a`), lifelong learning (`trng_lfse_01`), digital skills (`isoc_sk_dskl_i21`), health resources (`hlth_rs_prsns`, `hlth_rs_bdsrg`), and EU-SILC / Healthy Life Years (`hlth_silc_04`, `hlth_hlye`). Missing biennial digital-skills waves are left as `NA` rather than interpolated.
- **World Bank (WDI):** Demographic, dependency, macroeconomic output, mortality, and health series queried via `wbgapi`.
- **WHO Global Health Observatory:** Healthy Life Expectancy (`WHOSIS_000002`), used alongside life expectancy to evaluate healthy longevity and chronic disease burden rather than relying solely on self-reported health surveys.
- **IMF (WEO):** General government gross debt (`GGXWDG_NGDP`), combined with World Bank debt fallback and row-level provenance tags (`debt_source_provenance`).
- **Institutional & Comparative Context:** Italian regional and institutional context (Istat/INAIL/MEF/Ministry of Health) alongside EU and OECD benchmarks.

## Repository Structure

Tracked directories and scripts use lowercase `snake_case` naming (`PEP 8`), with superseded script versions kept in `past_versions/` and temporary/OS artifacts (`.DS_Store`, `.Rhistory`, `__pycache__/`) excluded via `.gitignore`:

- **`01_data_raw/`**: Raw API snapshots organized by chapter (`ch2_italy_regional/` through `ch6_conclusions/`).
- **`02_data_processed/`**: Harmonized analytical panels (`*_panel.csv`) and variable codebooks (`*_codebook.csv`, `*_codebook.md`).
- **`03_models/`**: Shared `ragg` and World Bank DECDG theme (`wb_style_theme.R`), `fixest` econometric scripts (`feols` with clustered standard errors and explicit `conflicted` preferences), and 600-DPI plotting scripts (`past_versions/` for prior iterations).
- **`04_outputs/`**: Regression tables (`.md`, `.tex`), diagnostic CSVs, and 24 600-DPI PNG figures across Chapters 2–6.
- **`05_scripts/`**: Modular Python ingestion and synthesis scripts (`italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`), `wb_style_viz.py`, and `past_versions/`.
- **`docs/` & `assets/`**: Working index (`docs/working_index_3.0.md`), coding roadmap (`docs/thesis_coding_analysis_roadmap.md`), development log (`docs/research_development_audit_log.md`), methodological notes (`docs/methodological_audit.md`), bundled `Inter` and `JetBrainsMono` TrueType fonts (`assets/fonts/`) for consistent rendering across machines, and command reference (`assets/repository_commands_pipeline_reference.md`).

## System Requirements & Supported Platforms

### 1. Minimum & Recommended Hardware

| Resource | Minimum Requirement | Recommended Specification |
| :--- | :--- | :--- |
| **Processor (CPU)** | 64-bit dual-core CPU (`x86_64` Intel/AMD or `arm64` / Apple Silicon M1+) | 64-bit quad-core+ CPU (Apple M-series or modern Intel Core / AMD Ryzen) |
| **Memory (RAM)** | 4 GB RAM (sufficient for sequential chapter execution and 600-DPI `ragg` rendering) | 8 GB – 16 GB+ RAM (recommended for full-batch end-to-end regeneration) |
| **Storage (Disk)** | 3 GB free disk space (for R, Python `.venv`, packages, raw/processed datasets, and 600-DPI figures) | 5 GB+ free SSD space |
| **Network** | Active internet connection (required only when re-querying Eurostat, World Bank, WHO, and IMF APIs) | Broadband connection (offline execution supported when running R models on existing `02_data_processed/` panels) |

### 2. Compatible Operating Systems & Computers

The code is cross-platform and runs on 64-bit desktops, laptops, workstations, and Linux servers/VMs meeting the `Python 3.14` and `R 4.6.2` runtime baselines:

| Platform & Computer Class | Supported Operating Systems | CPU Architecture & Notes |
| :--- | :--- | :--- |
| **macOS**<br>MacBook Air / Pro, iMac, Mac mini, Mac Studio | • **Apple Silicon (M1, M2, M3, M4+):** macOS 14 (Sonoma), macOS 15 (Sequoia), macOS 26 (Tahoe) or later<br>• **Intel Macs (`x86_64`):** macOS 11 (Big Sur) through macOS 26 or later | Native `arm64` (`R-4.6.2-arm64.pkg`) and `x86_64` (`R-4.6.2-x86_64.pkg`) builds plus universal2 `Python 3.14`; uses `systemfonts` and `ragg` with bundled project fonts. |
| **Windows PCs & Workstations**<br>64-bit Intel/AMD & Windows-on-ARM laptops/desktops | • Windows 10 (64-bit with UCRT) or Windows 11 (64-bit)<br>• Windows Server 2016 / 2019 / 2022 or later | 64-bit `x86_64` (`R-4.6.2-win.exe` + `Python 3.14` 64-bit) and Windows ARM64 Python support; install `Rtools45` only if compiling R packages from source. |
| **Linux Desktops, Servers & Cloud VMs**<br>Ubuntu/Debian, Fedora/RHEL/Rocky/AlmaLinux, Arch, openSUSE | • Ubuntu 22.04 LTS, 24.04 LTS, 26.04 LTS or Debian 11/12/13+<br>• RHEL / AlmaLinux / Rocky Linux 8/9/10+, Fedora, openSUSE, Arch Linux | Supports `amd64` (`x86_64`) and `arm64` (`aarch64`); requires system development headers (`libcurl`, `libssl`, `libxml2`, `libfontconfig1-dev`, `libharfbuzz-dev`, `libfribidi-dev`, `libfreetype6-dev`) when building `ragg` and `systemfonts` from source. |

## Setup and Installation

### 1. Python Environment (`.venv` & `pip`)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"