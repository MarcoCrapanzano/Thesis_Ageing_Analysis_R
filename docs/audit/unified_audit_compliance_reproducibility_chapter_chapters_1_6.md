# Audit, Compliance & Reproducibility Chapter: End-to-End Verification (Chapters 1–6)

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository:** `Thesis_Ageing_Analysis_R` · **License:** Apache License, Version 2.0  
**Scope:** Unified audit consolidating Open-Science/FAIR alignment, international statistical taxonomies, econometric identification boundaries, visualization standards, Sapienza anti-plagiarism compliance, technical watch-outs & action plan, and development milestone verification across **41 600-DPI figures** and **7 publication tables** (`Tables 1.1–1.2`, `Tables 2.1–6.1`).

---

## 1. Executive Summary & Institutional Governance Matrix

This chapter provides a single, auditable traceability record for the examination commission, thesis supervisors, and peer reviewers. External frameworks referenced below represent voluntary alignment in project design rather than formal third-party certification.

| Audit Domain | Reference Framework / Benchmark | Repository Verification Locus | Alignment Status |
| :--- | :--- | :--- | :---: |
| **1. Open Science & Data Stewardship** | FAIR Guiding Principles (Wilkinson et al., 2016); TIER Protocol 4.0 | `01_data_raw/`, `02_data_processed/`, `03_models/`, `04_outputs/`, `05_scripts/` | **Aligned (Self-Audited)** |
| **2. International Statistical Classifications** | ISO 3166-1 alpha-3, Eurostat NUTS-2 (`2021`), `demo_pjan` / `demo_r_pjangroup`, NACE Rev. 2, EU-LFS (`trng_lfse_01`), `isoc_sk_dskl_i21`, SHA / WDI Health Resources | `05_scripts/ch1_*` through `05_scripts/ch6_*` | **Conforms to Taxonomies** |
| **3. Econometric & Observational Reporting** | STROBE (von Elm et al., 2007), RECORD (Benchimol et al., 2015), AEA Data & Code Availability Policy | `03_models/*/01_*_econometrics_*.R`, `table_ch*.{md,csv,tex}` | **Aligned (Self-Audited)** |
| **4. Scientific Data Visualization** | Tufte (2001) Data-Ink Principles; World Bank DECDG Palette (`wb_style_theme.R`); 600-DPI `ragg` Export | `03_models/*/*.R`, 41 `.png` files in `04_outputs/` | **Implemented** |
| **5. Academic Integrity & Citation Governance** | Sapienza Faculty of Economics *Linee Guida sul Plagio* (Giunta di Facoltà 2014/2015, Arts. 2, 4.1–4.2) | `docs/empirical_findings/`, `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` | **Adheres to Faculty Rules** |
| **6. Software Engineering & Reproducibility** | PEP 8 / PEP 621 (`pyproject.toml`, `ruff`), Tidyverse Style Guide, Semantic Versioning (`1.0.0`), Git (`main`) | `05_scripts/*.py`, `03_models/*.R`, Git history | **Implemented** |

---

## 2. Repository Architecture, FAIR & TIER Protocol 4.0 Compliance

### 2.1 Directory Hierarchy & Separation of Concerns

| Directory | Governance Role | Immutability & Audit Control |
| :--- | :--- | :--- |
| `01_data_raw/` | Raw institutional API extracts by chapter (`ch1_demographics/` – `ch6_conclusions/`) | **Write-once / Read-only:** Never edited manually; regenerated only via deterministic Python scripts. |
| `02_data_processed/` | Harmonized analytical panels (`*_panel.csv`, `*_latest.csv`) and machine-readable codebooks (`*_codebook.{csv,md}`) | **Programmatically derived:** Every column maps to an institutional code, unit, and UTC ISO-8601 retrieval timestamp (`retrieved_utc`). |
| `03_models/` | Shared theme (`wb_style_theme.R`), `fixest` econometric scripts, and `ragg` 600-DPI plotting scripts | **Non-destructive & deterministic:** `requireNamespace()` guards (no runtime `install.packages()`), explicit library loads (`dplyr`, `readr`, `tidyr`, `ggplot2`, `fixest`, `modelsummary`), `stopifnot()` empty-panel guards, and `set.seed(42)`. |
| `04_outputs/` | Publication tables (`table_ch*.{md,tex,csv}`) and **41 600-DPI PNG figures** (`fig_ch*.png`) | **100% Regenerable:** 17 (Ch. 1) + 8 (Ch. 2) + 5 (Ch. 3) + 4 (Ch. 4) + 4 (Ch. 5) + 3 (Ch. 6) = **41 figures**. |
| `05_scripts/` | Modular PEP 8 `snake_case` Python ingestion, cohort-study, and synthesis scripts | **PEP 8 & PEP 621 compliant:** Declared in `pyproject.toml`, linted with `ruff` and `py_compile`. |
| `docs/` & `assets/` | Empirical findings, unified methodology/audit chapters, and bundled TrueType fonts (`assets/fonts/`) | **Self-contained rendering:** Bundled `Inter` and `JetBrainsMono` fonts prevent host-OS font substitution drift. |

### 2.2 FAIR Guiding Principles Self-Audit (Wilkinson et al., 2016)
* **Findable (`F1–F4`):** Chapter-partitioned folders with standardized keys (`unit_id`, `iso3` / `iso3_code`, `geo_code`, `istat_code`, `nace_r2`, `year`) and row-level provenance tags (`debt_source_provenance`, `source_health_fertility`).
* **Accessible (`A1–A2`):** Plain-text UTF-8 CSV (`.csv`), Markdown (`.md`), and LaTeX (`.tex`) artifacts without proprietary lock-in.
* **Interoperable (`I1–I3`):** Explicit lookup dictionaries harmonize ISO 3166-1 alpha-3, Eurostat 2-letter `geo` (`EL` $\rightarrow$ `GRC`, `UK` $\rightarrow$ `GBR`), ISTAT `01–20` / NUTS-2, and NACE Rev. 2 taxonomies.
* **Reusable (`R1–R1.3`):** Missing waves (e.g., unavailable 10-year horizons in Ch. 1, biennial off-survey years in `isoc_sk_dskl_i21`, post-2021 Italian `hlth_rs_bdsrg` in `Table 6.1`) are preserved explicitly as `NA` / `nan` rather than interpolated.

---

## 3. End-to-End Traceability Matrix (Implemented Files & Taxonomies)

| Chapter | Python Ingestion / Synthesis (`05_scripts/`) | Processed Panel (`02_data_processed/`) | R Econometrics & Viz (`03_models/`) | Verified Outputs (`04_outputs/`) |
| :--- | :--- | :--- | :--- | :--- |
| **Ch. 1: Demographics & `55–64` Cohort** | `ch1_italy_pyramids_ingestion.py`, `ch1_nations_pyramids_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py` | `ch1_italy_pyramid_panel.csv`, `ch1_nations_pyramid_panel.csv`, `ch1_demographic_significance_panel.csv`, `ch1_age55_64_workforce_panel.csv` | `01_ch1_italy_pyramids_viz_1.0.0.R` through `04_ch1_age55_64_workforce_1.0.0.R` | `table_ch1_demographic_significance.{csv,md}`, `table_ch1_age55_64_workforce.{csv,md}` + **17 `.png` figures** |
| **Ch. 2: Italy Regional (`20` NUTS-2)** | `italy_regional_ingestion.py` | `ch2_italy_regional_panel.csv`, `ch2_italy_regional_codebook.{csv,md}` | `01_ch2_italy_regional_econometrics_1.0.0.R`, `02_ch2_italy_regional_visualizations_1.0.0.R`, `03_ch2_italy_workforce_ageing_viz_1.0.0.R` | `table_ch2_regional_regressions.{md,tex}` + **8 `.png` figures** |
| **Ch. 3: EU-27 & OECD Macro (`43` Econ.)** | `eu_oecd_macro_ingestion.py` | `ch3_eu_oecd_macro_panel.csv`, `ch3_eu_oecd_codebook.{csv,md}` | `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, `03_ch3_eu_oecd_visualizations_1.0.0.R` | `table_ch3_panel_regressions.{md,tex}` + **5 `.png` figures** |
| **Ch. 4: Workforce Ageing (`NACE Rev. 2`)** | `workforce_ageing_ingestion.py` | `ch4_workforce_panel.csv`, `ch4_workforce_codebook.{csv,md}` | `01_ch4_workforce_ageing_econometrics_1.0.0.R`, `02_ch4_workforce_ageing_visualizations_1.0.0.R` | `table_ch4_workforce_regressions.{md,tex}` + **4 `.png` figures** |
| **Ch. 5: Tech, Health & Fertility** | `tech_health_workforce_ingestion.py` *(WDI `SH.MED.NUMW.P3`, `SH.MED.PHYS.ZS`, `SP.DYN.TFRT.IN`, `2000–2024` + Eurostat merge)* | `ch5_peer_health_fertility_panel.csv`, `ch5_peer_health_fertility_latest.csv`, `ch5_tech_health_panel.csv` | `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, `02_ch5_tech_health_workforce_visualizations_1.0.0.R` | `table_ch5_tech_health_regressions.{md,tex}` + **4 `.png` figures** |
| **Ch. 6: Synthesis & Draghi Roadmap** | `conclusions_synthesis.py` | `ch6_draghi_thesis_panel.csv`, `ch6_draghi_thesis_codebook.csv` | `01_ch6_conclusions_visualizations_1.0.0.R`, `02_ch6_policy_roadmap_visualization_1.0.0.R` | `table_ch6_draghi_thesis_synthesis.{csv,md}` + **3 `.png` figures** |

---

## 4. Econometric, Statistical & Code-Adherence Audit

### 4.1 Fixed-Effects Specifications & Standard Errors (`fixest::feols`)
All econometric tables report exact observation counts ($N$), total $R^2$, within-unit $R^2_{\text{Within}}$, fixed-effects indicators, unit-clustered standard errors in parentheses, and standardized thresholds ($* p < 0.1$, $** p < 0.05$, $*** p < 0.01$):
* **Ch. 2 (`Table 2.1`, `2002–2023`):** `istat_code + year` FE, clustered by `istat_code` ($G = 20$ regions; $N = 434$ in Models 1–3, $N = 380$ in Model 4).
* **Ch. 3 (`Table 3.1`, `2000–2023`):** `iso3 + year` FE, clustered by `iso3` (`43` economies; $N = 1{,}032$ M1, $946$ M2, $428$ M3, $978$ M4, $892$ M5).
* **Ch. 4 (`Table 4.1`, `2005–2024`):** `geo_code^nace_r2 + year` FE in Models 1, 2, 4 ($N = 1{,}907$, $1{,}907$, $1{,}806$); `geo_code + year` FE in Model 3 ($N = 273$, `TOTAL`).
* **Ch. 5 (`Table 5.1`, `2010–2024`):** `geo_code + year` FE, clustered by `geo_code` ($N = 34$ for biennial `2021–2023` digital waves; $N = 181$ for healthcare capacity).

### 4.2 Direct Code-to-Documentation Reconciliation (Verified Discrepancies & Resolutions)
* **Ch. 5 WDI Integration (`tech_health_workforce_ingestion.py`):** Confirmed exact implementation of `PEER_MAP` (`ITA`, `DEU`, `FRA`, `JPN`, `USA`, `EUU`), `YEARS_WDI = 2000–2024`, `× 100.0` density conversion (`nurses_per_100k`, `doctors_per_100k`), independent latest-year extraction (`ch5_peer_health_fertility_latest.csv`), and `combine_first()` nurse-density merge priority into `ch5_tech_health_panel.csv`.
* **Ch. 4 `02_ch4_workforce_ageing_visualizations_1.0.0.R`:** Upgraded `latest_df` summarization from `across(everything(), ...)` to explicit, type-safe `last_non_na()` helper and added explicit `library(ggplot2)` and `stopifnot()` guards.
* **Ch. 6 `02_ch6_policy_roadmap_visualization_1.0.0.R`:** Cast `x` to numeric (`horizon_x = as.numeric(horizon_f)`) paired with `scale_x_continuous()` so both `geom_tile()` layers (cards and left-edge accent stripes) share a single consistent continuous scale.
* **Ch. 2 & Ch. 3 Horizontal Plots:** Restored explicit `scale_y_discrete()` on horizontal region charts (Ch. 2 `pw2`, `pw3`) and the 43-economy longevity gap dumbbell chart (Ch. 3 `p3`).

---

## 5. Comprehensive Watch-Out Registry & Bulletproof Action Plan

### 5.1 Watch-Outs & Identification Boundaries

| ID | Category | Watch-Out / Vulnerability | Mitigation / Analytical Framing |
| :--- | :--- | :--- | :--- |
| **W1** | **Data & Labeling Hygiene** | Ensure all cross-references point to `fig_ch5_practicing_nurses_per_100k.png` (practicing nurses, not physicians). | Verify figure filenames and captions across all prose and lists. |
| **W2** | **Numerical Consistency** | Minor rounding differences (`6.8%` vs. `6.80%`, `481` vs. `480.71`, `25.0%` vs. `25.05%`). | Enforce **1 decimal in prose**, **2 decimals in summary/synthesis tables**. |
| **W3** | **Citation Completeness** | Any remaining `[p. XX]` placeholders in literature notes. | Replace with exact page/section references per Sapienza rules (Arts. 4.1–4.2). |
| **W4** | **Reverse Causality** | Simultaneous feedback in `Table 2.1` M2 (`log GDPpc` $\leftrightarrow$ `Emp 55–64`) and `Table 4.1` M1 (`log Emp` $\leftrightarrow$ `Mature 55+`). | Frame strictly as *within-unit conditional associations*; test 1-year lagged regressors ($X_{i,t-1}$) in Appendix B. |
| **W5** | **Mechanical Overlap** | `Table 4.1` M3 regresses `Emp Rate 55–64` on `Mature Share 55+` (`1.074**`). | Re-estimate omitting `Mature Share 55+` or substituting Ch. 1 `55–64` pop. share. |
| **W6** | **Small-$N$ Short Panel** | `Table 5.1` M1–M2 ($N = 34$ across two biennial `2021–2023` waves). | Note low within-country power explicitly; do not read nulls as proof of zero long-run effect. |
| **W7** | **Small-Cluster Asymptotics** | $G = 20$ regions in Ch. 2; short $N = 34$ in Ch. 5. | Report wild cluster bootstrap $p$-values (`fwildclusterboot::boottest`) alongside clustered SEs. |
| **W8** | **Macro-Debt Persistence** | `Table 3.1` M4–M5 model Debt-to-GDP levels in static TWFE rather than a dynamic debt identity. | Check robustness in first differences ($\Delta \text{Debt/GDP}_{i,t}$) or with a lagged dependent variable. |
| **W9** | **Scope Boundary** | Conceptual discussions (blockchain, wearables, burnout, HR AI) extend beyond regression variables. | Signpost clearly between tested econometric estimates and conceptual/policy extensions. |
| **W10** | **Data Vintage Alignment** | Ch. 1 (`2025`), Ch. 2 beds (`2002–2020`), Ch. 3 (`2000–2023`), Ch. 6 Italy beds (`nan`). | Include a unified **Data Vintage & Panel Architecture** summary table in Chapter 1. |

---

## 6. Academic Integrity, Visualization & Independent Verification

* **Sapienza *Linee Guida sul Plagio* (Arts. 2, 4.1–4.2):** All **41 figures** and **7 tables** are original empirical elaborations (*"Marco Crapanzano's elaboration on..."*), with complete in-text citations and bibliographic metadata across `docs/`.
* **World Bank DECDG Visual Standards:** Every PNG is rendered at **600 DPI** via `ragg::agg_png` using bundled TrueType fonts (`Inter`, `JetBrainsMono`), colorblind-safe `WB_COLORS` (`#002244`, `#0071BC`, `#009CA6`, `#C8102E`), `ggrepel` (`set.seed(42)`), and dynamic `wb_source_caption()` provenance footers.
* **Auditor Verification Commands:**
  ```bash
  python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
  ruff check 05_scripts/
  ```

---

## 7. Methodological References

* **AEA** (2020). *Data and Code Availability Policy*.
* **Benchimol, E. I., et al.** (2015). The RECORD Statement. *PLOS Medicine*, 12(10), e1001885.
* **Berge, L.** (2018). *Efficient Estimation of Maximum Likelihood Models with Multiple Fixed-Effects (`fixest`)*. CREA Discussion Paper.
* **Cameron, A. C., & Miller, D. L.** (2015). A Practitioner's Guide to Cluster-Robust Inference. *J. Human Resources*, 50(2), 317–372.
* **Cleveland, W. S.** (1994). *The Elements of Graphing Data*. Hobart Press.
* **Okabe, M., & Ito, K.** (2008). *Color Universal Design (CUD)*. J*FLY.
* **Project TIER** (2020). *TIER Protocol 4.0*. Haverford College.
* **Sapienza Università di Roma — Facoltà di Economia** (2015). *Linee Guida sul Plagio della Facoltà di Economia*.
* **Tufte, E. R.** (2001). *The Visual Display of Quantitative Information* (2nd ed.). Graphics Press.
* **von Elm, E., et al.** (2007). The STROBE Statement. *The Lancet*, 370(9596), 1453–1457.
* **Wilkinson, M. D., et al.** (2016). The FAIR Guiding Principles. *Scientific Data*, 3, 160018.