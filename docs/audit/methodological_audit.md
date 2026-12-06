# Comprehensive Methodological, Econometric & Reproducibility Audit

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano (MSc in Health Economics, LM-56 — Sapienza University of Rome)  
**Repository:** `Thesis_Ageing_Analysis_R`  
**Audit Scope:** Commission Examination Scrutiny, Academic Peer Review, & Institutional Technical Due Diligence  
**License:** Apache License, Version 2.0  

---

## 1. Executive Summary & Institutional Governance

This document serves as an independent, end-to-end technical and methodological audit of the empirical pipeline supporting this Master's thesis. Designed to satisfy the evidentiary standards of an academic examination commission, peer-reviewed empirical economics journals, and institutional research review boards, it documents:

1. **Data Provenance & Separation of Concerns:** Strict isolation between immutable institutional API snapshots (`01_data_raw/`), harmonized analytical panels with machine-readable codebooks (`02_data_processed/`), econometric/visualization code (`03_models/`), and publication artifacts (`04_outputs/`).
2. **Bilingual Computational Specialization:** Deterministic division of labor between **Python (`3.14`, `.venv`)** for API ingestion, schema harmonization, and metadata logging, and **R (`4.6.2`)** for fixed-effects panel econometrics (`fixest`) and CoreText-rendered 600-DPI vector/raster graphics (`ragg`).
3. **Identification Boundaries & Falsifiability:** Explicit documentation of fixed-effects absorption, cluster-robust inference, proxy measurement validity, and causal identification limits (associational within-unit conditional correlations vs. structural causal claims).
4. **Full Reproducibility & Auditability:** Trunk-based Git version control (`main` branch), PEP 8 `snake_case` naming compliance (`pyproject.toml` + `ruff`), row-level source provenance tags, and deterministic batch execution.

---

## 2. Repository Architecture & Reproducibility Controls

### 2.1 Directory Hierarchy & Single-Source-of-Truth Discipline

| Directory / File | Governance Role | Immutability & Audit Control |
| :--- | :--- | :--- |
| `01_data_raw/` | Raw institutional API extracts by chapter (`ch2_italy_regional/` – `ch6_conclusions/`) | **Write-once / Read-only:** Never edited manually; overwritten only via deterministic API ingestion scripts. |
| `02_data_processed/` | Harmonized analytical panels (`*_panel.csv`) and variable registries (`*_codebook.csv`, `*_codebook.md`) | **Programmatically derived:** Every column maps to an institutional indicator code, unit, and UTC retrieval timestamp. |
| `03_models/` | Shared visual theme (`wb_style_theme.R`), econometric scripts (`*_econometrics_*.R`), and plotting scripts (`*_visualizations_*.R`) | **Deterministic namespaces:** Explicit `conflicted` preferences (`dplyr::filter`, `dplyr::lag`) prevent silent masking; legacy iterations isolated in `past_versions/`. |
| `04_outputs/` | Regression tables (`table_ch*.md`, `.tex`), diagnostic cross-sections/trends (`.csv`), and 600-DPI figures (`fig_ch*.png`) | **100% Regenerable:** Verified end-to-end across all 24 figures and 4 multi-column regression tables. |
| `05_scripts/` | Modular PEP 8 `snake_case` Python ingestion & synthesis modules (`italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`) | **PEP 8 & PEP 621 compliant:** Declared in `pyproject.toml`, package-indexed (`__init__.py`), and syntax/lint checked (`py_compile`, `ruff`). |
| `docs/` & `assets/` | Commission roadmap (`docs/thesis_coding_analysis_roadmap.md`), working index (`docs/working_index_3.0.md`), static typography (`assets/fonts/`), and CLI reference (`assets/repository_commands_pipeline_reference.md`) | **Self-contained rendering:** Bundled `Inter` and `JetBrainsMono` TrueType fonts eliminate host-OS font substitution drift. |

---

## 3. Data Engineering, Harmonization & Provenance Audit

### 3.1 Multi-Source Institutional Coverage (Chapters 2–6)

| Chapter & Analytical Scope | Institutional Sources | Exact API / Dataset Codes | Unit of Observation & Horizon | Key Harmonization & Engineering Safeguards |
| :--- | :--- | :--- | :--- | :--- |
| **Ch. 2: Italy Regional Micro-Perspective** | Eurostat Regional Statistics (`eurostat`) | `lfst_r_lfp2act`, regional demographic/dependency series, hospital beds per 100k, regional GDP per capita (PPS), lifelong learning (`25–64`) | 20 Italian NUTS-2 Regions (`2002–2023`, $N = 460$ region-years) | **Prime-Age Cohort Reconstruction:** Because Eurostat `lfst_r_lfp2act` omits a combined `Y25-54` aggregate at NUTS-2 level, `lf_25_54_ths` is explicitly derived by summing `Y25-34 + Y35-44 + Y45-54` (`min_count=1`) using in-memory dataset caching (`_EUROSTAT_CACHE`). Engineers `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, and `older_worker_gender_gap_pct`. |
| **Ch. 3: EU-27 & OECD Macro-Fiscal & Health** | World Bank WDI (`wbgapi`), WHO GHO, IMF WEO DataMapper, Eurostat EU-SILC | WB: `SP.POP.TOTL`, `SP.POP.1564.TO.ZS`, `SP.POP.65UP.TO.ZS`, `SP.POP.DPND`, `SP.POP.DPND.OL`, `NY.GDP.MKTP.CD`, `NY.GDP.PCAP.PP.KD`, `GC.DOD.TOTL.GD.ZS`, `SP.DYN.LE00.IN`, `SH.DYN.NCOM.ZS`, `SP.DYN.IMRT.IN`; WHO: `WHOSIS_000002`; IMF: `GGXWDG_NGDP`; Eurostat: `hlth_silc_04`, `hlth_hlye` | 43 EU-27 & OECD-38 economies (`2000–2024`, 32 variables) | **Fiscal Series Harmonization & Provenance Tagging:** Constructs `debt_to_gdp_harmonized` prioritizing IMF WEO General Government Gross Debt (`GGXWDG_NGDP`) with World Bank Central Government Debt (`GC.DOD.TOTL.GD.ZS`) fallback, recording row-level `debt_source_provenance`. Harmonizes Eurostat ISO-2 (`EL` $\rightarrow$ `GRC`) to ISO-3 and computes morbidity gap (`LE - HALE`) and healthy life share (`HALE / LE %`). |
| **Ch. 4: Sectoral & Cross-National Workforce Ageing** | Eurostat Labour Force Survey (`eurostat`) | `lfsa_egan2` (NACE Rev. 2: `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), `lfsi_emp_a`, `trng_lfse_01` | Italy, EU-27/EEA & OECD comparators (`2005–2024`, $N = 3,200$ rows) | **Cohort & Sectoral Disaggregation:** Separates prime-age (`25–54`), mature (`55–64`), and senior (`65+`) employment headcounts across manufacturing, construction, trade, ICT, public administration, education, and health/social work, quantifying sectoral ageing concentration and older-worker training deficits. |
| **Ch. 5: Tech Adaptation & Healthcare Workforce** | Eurostat Digital Economy & Health Resources (`eurostat`) | `isoc_sk_dskl_i21` (`indic_is = I_DSK2_BAB`, `unit = PC_IND`), `hlth_rs_prsns`, `hlth_rs_bdsrg`, `lfsi_emp_a`, `trng_lfse_01` | Italy, EU-27/EEA & OECD comparators (`2010–2024`) | **Exact Age-Cohort Filter Disambiguation:** Explicitly filters `ind_type` on `Y55_74` vs. `Y25_54` before aggregation, eliminating cross-cohort averaging bias and restoring exact generational digital skills gaps (`digital_age_gap_pp`), paired with nursing density (`nurses_per_100k`) and hospital bed capacity (`hospital_beds_per_100k`). |
| **Ch. 6: Cross-Pillar Synthesis & Draghi Benchmark** | Internal Harmonized Panels (Ch. 4 & Ch. 5) | Consolidated cross-country latest/benchmark indicators across 8 core dimensions | 18 Benchmark EU & OECD Economies | **Deterministic Multi-Tier Benchmarking:** Evaluates Italy against three explicit reference groups—**EU & OECD Peers**, **All Sample Peers**, and **Top-Quartile Performers**—to quantify structural policy gaps across labor retention, upskilling, digital readiness, and health capacity. |

---

## 4. Econometric Methodology & Statistical Inference Audit

### 4.1 Estimation Strategy & Standard Error Specification

Across all empirical modeling scripts (`03_models/ch*/01_*_econometrics_*.R` and `02_*_econometrics_*.R`), estimation relies on **Two-Way Fixed Effects (TWFE)** linear panel models via `fixest::feols`:

$$Y_{it} = \mathbf{X}_{it}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{it}$$

* **Unit Fixed Effects ($\alpha_i$):** Absorbs time-invariant unobserved heterogeneity across Italian NUTS-2 regions (`istat_code` in Ch. 2), sovereign nations (`iso3` / `geo_code` in Ch. 3 & Ch. 5), or country-sector cells (`geo_code^nace_r2` in Ch. 4), including historical institutional legacies, geography, baseline pension regimes, and cultural attitudes toward work.
* **Time Fixed Effects ($\gamma_t$):** Absorbs common global and macroeconomic shocks (the 2008–2009 Global Financial Crisis, the 2011–2012 Eurozone sovereign debt crisis, the 2020–2021 COVID-19 pandemic shock, and the 2022–2023 inflation/rate cycle).
* **Cluster-Robust Variance Estimation:** Standard errors are clustered at the macro-unit level (`cluster = ~istat_code` in Ch. 2; `cluster = ~iso3` or `~geo_code` in Ch. 3–5) to account for arbitrary serial correlation and heteroskedasticity within longitudinal trajectories over 15–25 years.
* **Singleton & Missing-Data Transparency:** `fixest` singleton fixed effects and incomplete-case observations are logged explicitly in execution transcripts and regression table footnotes (`N`, $R^2$, and $R^2_{\text{Within}}$ reported in all `.md` and `.tex` outputs).

### 4.2 Summary of Core Empirical Specifications & Findings

1. **Chapter 2 (`table_ch2_regional_regressions.md` / `.tex`):**
   * *Specification:* Regional two-way FE (`istat_code + year`) evaluating older-worker (`55–64`) employment rates, Mezzogiorno (`South & Islands`) interaction dynamics, regional GDP per capita (PPS), and hospital bed capacity (`per 100k`).
   * *Methodological Note:* Time-invariant macro-area main effects (`mezzogiorno_num`) are automatically absorbed by `istat_code` fixed effects (`collin.var`), isolating differential time-varying trajectories and interaction responses across Northern/Central vs. Southern regions.
2. **Chapter 3 (`table_ch3_panel_regressions.md` / `.tex`):**
   * *Growth Channel (Models 1–3, $\ln \text{GDP per capita}_{\text{PPP}}$):* Conditional on country and year FE, chronological old-age dependency ($\hat{\beta} = 0.001$) shows no statistically significant direct drag on output once health capital is controlled for; instead, **premature chronic NCD mortality at ages 30–70** ($\hat{\beta} = -0.029^{**}$, $SE = 0.014$) and infant mortality ($\hat{\beta} = -0.035^{***}$) drive within-country output losses (~2.9% higher GDP per capita per 1 pp reduction in premature NCD mortality).
   * *Fiscal Channel (Models 4–5, General Government Gross Debt % GDP):* A 1 pp increase in old-age dependency is associated with a **`+2.690***` pp** ($SE = 0.909$) rise in Debt-to-GDP, partially cushioned by real GDP per capita growth ($-0.478^{*}$ to $-0.681^{**}$). Premature NCD mortality exerts direct upward fiscal pressure ($+5.079^{***}$), while its negative interaction with dependency ($-0.141^{*}$) captures a **mortality selection effect**.
3. **Chapter 4 (`table_ch4_workforce_regressions.md` / `.tex`):**
   * *Specification:* Country-sector and country-year FE models examining sectoral mature workforce concentration (`55+`), senior (`65+`) workforce retention, older-worker (`55–64`) employment rates, and adult lifelong learning participation.
4. **Chapter 5 (`table_ch5_tech_health_regressions.md` / `.tex`):**
   * *Specification:* Two-way country and year FE regressions evaluating the conditional association between older-adult basic digital skills (`55–74`), older-worker employment (`55–64`), lifelong learning (`55–64`), practicing nursing density (`per 100k`), and hospital bed capacity (`per 100k`).

---

## 5. Threats to Validity, Identification Boundaries & Mitigation Matrix

To preempt methodological critiques during commission defense or peer review, all claims in the thesis adhere strictly to the following identification boundaries:

| Methodological Risk | Potential Bias / Critique | Implemented Safeguard & Analytical Framing |
| :--- | :--- | :--- |
| **Reverse Causality & Endogeneity** | Higher GDP per capita or higher older-worker employment may simultaneously fund better healthcare and digital training, rather than purely resulting from them. | **Associational Conditional Framing:** Coefficients from TWFE specifications are interpreted strictly as *within-unit conditional associations* rather than structural causal parameters; no instrumental-variable or quasi-experimental claims are overstated. |
| **Cross-National Survey Reporting Bias** | Subjective self-reported morbidity (`EU-SILC hlth_silc_04`) varies systematically across national cultural norms and welfare generosity (e.g., Northern vs. Southern Europe). | **Objective Biomarker Triangulation:** Chapter 3 explicitly contrasts `EU-SILC` self-reported morbidity (statistically null in Model 3) against objective WHO/WB mortality-based metrics (`HALE` and premature NCD mortality `30–70`), turning measurement divergence into a substantive finding. |
| **Small-Cluster Asymptotics** | Cluster-robust standard errors can under-reject or over-reject when the number of clusters is moderate ($G = 20$ regions in Ch. 2; $G \approx 27\text{–}43$ countries in Ch. 3–5). | **Conservative Clustering & Specification Checks:** Standard errors are clustered at the highest aggregation level (`istat_code` / `iso3`), and findings are triangulated across multiple outcome definitions, sub-samples (EU-27 vs. full EU/OECD), and non-parametric rank/quadrant diagnostics. |
| **Discrete Survey Waves in Digital Skills** | Eurostat `isoc_sk_dskl_i21` digital skills modules are fielded biennially (`2021`, `2023`) following the 2021 methodological break (`DigComp 2.0`). | **No Artificial Interpolation:** Missing inter-survey years are preserved as `NA` rather than linearly imputed, preventing artificial inflation of longitudinal degrees of freedom in Chapter 5 regressions. |
| **Ecological Fallacy** | Macro-regional or national correlations between workforce ageing, training, and digital readiness do not automatically imply individual-level behavioral elasticities. | **Multi-Level Triangulation:** Macro-national findings (Ch. 3–5) are paired with sub-national NUTS-2 evidence (Ch. 2) and sectoral NACE Rev. 2 disaggregation (Ch. 4) to narrow aggregation bias while explicitly noting micro-level data boundaries. |

---

## 6. Visual Communication & Publication Integrity Audit

All 24 thesis figures (`04_outputs/ch*/*.png`) are governed by `03_models/wb_style_theme.R` in accordance with **World Bank Data Visualization Style Guidelines (DECDG)**:

* **Resolution & Glyph Fidelity:** Rendered via `ragg::agg_png` at **600 DPI** using macOS CoreText/HarfBuzz font shaping (`assets/fonts/Inter-*.ttf`, `JetBrainsMono-Bold.ttf`), guaranteeing crisp typographic kerning in LaTeX/Word manuscript compilation without subpixel raster blur.
* **Colorblind Accessibility:** Encodes analytical groupings using a verified colorblind-safe palette (`#002244` Deep Navy for EU & OECD, `#0071BC` Cerulean Blue for OECD Only, `#009CA6` Teal for EU Only, and `#C8102E` High-Contrast Crimson exclusively reserved for the **Italy Benchmark**).
* **Anti-Clutter & Provenance Rules:** Top and right plot spines are suppressed; gridlines are restricted to subtle horizontal reference lines; legends sit horizontally above the plot panel; direct country/region labels use physics-based `ggrepel` collision avoidance; and every figure embeds a dynamic footer (`wb_source_caption()`) listing exact institutional sources, sample year spans (`wb_year_span()`), and attribution to **Marco Crapanzano**.

---

## 7. Independent Verification Protocol (Auditor Checklist)

Any reviewer, supervisor, or institutional auditor can verify the integrity of the entire pipeline from a fresh clone in four commands:

1. **Syntax & PEP 8 Compliance Check:**
   ```bash
   python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
   ruff check 05_scripts/