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
| `01_data_raw/` | Raw institutional API extracts by chapter (`ch1_demographics/` – `ch6_conclusions/`) | **Write-once / Read-only:** Never edited manually; overwritten only via deterministic API ingestion scripts. |
| `02_data_processed/` | Harmonized analytical panels (`*_panel.csv`, `*_latest.csv`) and variable registries (`*_codebook.csv`, `*_codebook.md`) | **Programmatically derived:** Every column maps to an institutional indicator code, unit, and UTC retrieval timestamp. |
| `03_models/` | Shared visual theme (`wb_style_theme.R`), econometric scripts (`*_econometrics_*.R`), and plotting scripts (`*_visualizations_*.R` / `ch1_*_*.R`) | **Deterministic namespaces:** Explicit `conflicted` preferences (`dplyr::filter`, `dplyr::lag`) prevent silent masking; legacy iterations isolated in `past_versions/`. |
| `04_outputs/` | Regression/synthesis tables (`table_ch*.md`, `.tex`, `.csv`), diagnostic cross-sections/trends (`.csv`), and 600-DPI figures (`fig_ch*.png`) | **100% Regenerable:** Verified end-to-end across all 41 600-DPI figures and 7 publication tables (`Tables 1.1–1.2` and `Tables 2.1–6.1`). |
| `05_scripts/` | Modular PEP 8 `snake_case` Python ingestion, cohort study & synthesis modules (`ch1_*`, `italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`) | **PEP 8 & PEP 621 compliant:** Declared in `pyproject.toml`, package-indexed (`__init__.py`), and syntax/lint checked (`py_compile`, `ruff`). |
| `docs/` & `assets/` | Empirical findings (`docs/empirical_findings/`), working index (`docs/working_index_3.0.md`), static typography (`assets/fonts/`), and CLI reference | **Self-contained rendering:** Bundled `Inter` and `JetBrainsMono` TrueType fonts eliminate host-OS font substitution drift. |

---

## 3. Data Engineering, Harmonization & Provenance Audit

### 3.1 Multi-Source Institutional Coverage (Chapters 1–6)

| Chapter & Analytical Scope | Institutional Sources | Exact API / Dataset Codes | Unit of Observation & Horizon | Key Harmonization & Engineering Safeguards |
| :--- | :--- | :--- | :--- | :--- |
| **Ch. 1: Demographic Structure & Late-Career (`55–64`) Baseline** | Eurostat (`eurostat`) & World Bank WDI (`wbgapi`) | Eurostat: `demo_pjan`, `demo_r_pjangroup`; WB: 5-year age-sex cohort series | 51 study nations (`NATION`) & 21 Italian NUTS-2 / autonomous-province units (`NUTS2_REGION`, `2025` latest wave with 10-year shifts) | **Cohort Aggregation & Non-Interpolated Horizons:** Builds 5-year age-sex pyramids, `65+` and `80+` shares, old-age dependency, support ratios, `65+` and `55–64` F:M ratios, and `55–64` total and working-age (`15–64`) shares (`Y55-59 + Y60-64`), keeping unavailable 10-year horizons as `NA` without interpolation. |
| **Ch. 2: Italy Regional Micro-Perspective** | ISTAT & Eurostat Regional Statistics (`eurostat`) | `demo_r_pjanind2`, `demo_r_mlifexp`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`, `nama_10r_2gdp`, `trng_lfse_04`, `hlth_rs_bdsrg` | 20 Italian NUTS-2 / ISTAT regions (`2002–2024`; econometric panel `2002–2023`, $N = 434$; beds $N = 380$) | **Prime-Age Cohort Reconstruction & Regional Aggregation:** Reconstructs `25–54` labor-force aggregates where combined sub-bands are omitted, aggregates Trentino-Alto Adige across Bolzano and Trento (`20` NUTS-2 units), and engineers `mature_workforce_share_55plus_pct`, `workforce_replacement_ratio`, and `older_worker_gender_gap_pct`. |
| **Ch. 3: EU-27 & OECD Macro-Fiscal & Health** | World Bank WDI (`wbgapi`), WHO GHO, IMF WEO DataMapper, Eurostat EU-SILC | WB: `SP.POP.TOTL`, `SP.POP.1564.TO.ZS`, `SP.POP.65UP.TO.ZS`, `SP.POP.DPND`, `SP.POP.DPND.OL`, `NY.GDP.MKTP.CD`, `NY.GDP.PCAP.PP.KD`, `GC.DOD.TOTL.GD.ZS`, `SP.DYN.LE00.IN`, `SH.DYN.NCOM.ZS`, `SP.DYN.IMRT.IN`; WHO: `WHOSIS_000002`; IMF: `GGXWDG_NGDP`; Eurostat: `hlth_silc_04` | 43 EU-27 & OECD-38 economies (`2000–2023` econometric panel within `2000–2024` ingestion) | **Fiscal Series Harmonization & Provenance Tagging:** Constructs `debt_to_gdp_harmonized` prioritizing IMF WEO General Government Gross Debt (`GGXWDG_NGDP`) with World Bank debt fallback, recording row-level `debt_source_provenance`. Harmonizes Eurostat ISO-2 (`EL` $\rightarrow$ `GRC`) to ISO-3 and computes morbidity gap (`LE - HALE`) and healthy life share (`HALE / LE %`). |
| **Ch. 4: Sectoral & Cross-National Workforce Ageing** | Eurostat Labour Force Survey & Adult Learning (`eurostat`) | `lfsa_egan2` (NACE Rev. 2: `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), `lfsi_emp_a`, `trng_lfse_01` | Italy, EU-27/EEA & OECD comparators (`2005–2024`; $N = 1,907$ in Models 1–2, $N = 273$ in Model 3, $N = 1,806$ in Model 4) | **Cohort & Sectoral Disaggregation:** Separates prime-age (`25–54`), mature (`55–64`), and senior (`65+`) employment headcounts across manufacturing (`C`), construction (`F`), trade (`G`), ICT (`J`), public administration (`O`), education (`P`), and health/social work (`Q`), quantifying sectoral ageing concentration and `55–64` training rates. |
| **Ch. 5: Tech Adaptation & Healthcare Workforce** | Eurostat Digital Economy, Health Resources & LFS (`eurostat`) | `isoc_sk_dskl_i21` (`indic_is = I_DSK2_BAB`, `unit = PC_IND`), `hlth_rs_prsns`, `hlth_rs_bdsrg`, `lfsi_emp_a`, `trng_lfse_01` | Italy, EU-27/EEA & OECD comparators (`2010–2024`; $N = 34$ for `2021–2023` digital waves; $N = 181$ for health capacity) | **Exact Age-Cohort Filter Disambiguation:** Explicitly filters `ind_type` on `Y55_74` vs. `Y25_54` before aggregation, preserves biennial off-survey years (`2022`, `2024`) as `NA`, restricts practicing nurses (`hlth_rs_prsns`) to standardized `PRACT` series (`fig_ch5_practicing_nurses_per_100k.png`), and pairs nursing density with hospital beds (`per 100k`). |
| **Ch. 6: Cross-Pillar Synthesis & Draghi Benchmark** | Internal Harmonized Panels (`Ch. 2–5`) & Draghi (2024) | Consolidated cross-country latest/benchmark indicators across 7 synthesis rows (`Table 6.1`) | 18 Benchmark EU & OECD Economies (`latest available 2021–2024`) | **Deterministic Multi-Tier Benchmarking:** Evaluates Italy against three explicit reference groups—**EU & OECD Mean**, **All Peers Mean**, and **Top Quartile (`P75`)**—to quantify structural policy gaps and align with Draghi's (2024) competitiveness agenda (`2026–2036` roadmap). |

---

## 4. Econometric Methodology & Statistical Inference Audit

### 4.1 Estimation Strategy & Standard Error Specification

Across all empirical modeling scripts (`03_models/ch2_*` through `ch5_*`), estimation relies on **Two-Way Fixed Effects (TWFE)** linear panel models via `fixest::feols`:

$$Y_{it} = \mathbf{X}_{it}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{it}$$

* **Unit Fixed Effects ($\alpha_i$):** Absorbs time-invariant unobserved heterogeneity across Italian NUTS-2 regions (`istat_code` in Ch. 2), sovereign nations (`iso3` / `geo_code` in Ch. 3 & Ch. 5), or country-sector cells (`geo_code^nace_r2` in Ch. 4), including historical institutional legacies, geography, baseline pension regimes, and cultural attitudes toward work.
* **Time Fixed Effects ($\gamma_t$):** Absorbs common global and macroeconomic shocks (the 2008–2009 Global Financial Crisis, the 2011–2012 Eurozone sovereign debt crisis, the 2020–2021 COVID-19 pandemic shock, and the 2022–2023 inflation/rate cycle).
* **Cluster-Robust Variance Estimation:** Standard errors are clustered at the macro-unit level (`cluster = ~istat_code` in Ch. 2; `cluster = ~iso3` or `~geo_code` in Ch. 3–5) to account for arbitrary serial correlation and heteroskedasticity within longitudinal trajectories.
* **Singleton & Missing-Data Transparency:** `fixest` singleton fixed effects and incomplete-case observations are logged explicitly in execution transcripts and regression table footnotes (`N`, $R^2$, and $R^2_{\text{Within}}$ reported in all `.md` and `.tex` outputs).

### 4.2 Summary of Core Empirical Specifications & Findings

1. **Chapter 2 (`table_ch2_regional_regressions.md` / `.tex`, `2002–2023`):**
   * *Specification:* Regional two-way FE (`istat_code + year`) evaluating older-worker (`55–64`) employment rates (`N = 434`), Mezzogiorno (`South & Islands`) interaction dynamics (`1.294***` main slope vs. `-1.034***` interaction, net slope `+0.260`), regional GDP per capita (`PPS`, `23.884**` in Model 2; `log_reg_gdp_pc` in Model 3), and hospital bed capacity (`per 100k`, `N = 380` in Model 4).
   * *Methodological Note:* Time-invariant macro-area main effects (`mezzogiorno_num`) are absorbed by `istat_code` fixed effects, isolating differential time-varying trajectories and interaction responses across Northern/Central vs. Southern regions.
2. **Chapter 3 (`table_ch3_panel_regressions.md` / `.tex`, `2000–2023`):**
   * *Growth Channel (Models 1–3, $\ln \text{GDP per capita}_{\text{PPP}}$):* Conditional on country and year FE, old-age dependency shows no statistically significant direct slope (`-0.010` in Model 1, $N = 1,032$; `0.001` in Model 2, $N = 946$), whereas **premature chronic NCD mortality at ages 30–70** ($\hat{\beta} = -0.029^{**}$, $SE = 0.014$) and infant mortality ($\hat{\beta} = -0.035^{***}$, $SE = 0.006$) associate with lower output per capita ($R^2_{\text{Within}}$ rises from `0.123` to `0.383`). EU-SILC self-reported chronic morbidity in Model (3) ($N = 428$) is statistically null (`0.001`, $R^2_{\text{Within}} = 0.037$).
   * *Fiscal Channel (Models 4–5, General Government Gross Debt % GDP):* Higher old-age dependency associates with higher Debt-to-GDP (`+2.690***`, $SE = 0.909$ in Model 4, $N = 978$; `+4.073***`, $SE = 1.032$ in Model 5, $N = 892$), cushioned by real GDP per capita growth (`-0.478*` and `-0.681**`). Premature NCD mortality enters with `+5.079***` ($SE = 1.844$) alongside a `-0.141*` ($SE = 0.075$) interaction term.
3. **Chapter 4 (`table_ch4_workforce_regressions.md` / `.tex`, `2005–2024`):**
   * *Specification:* Country-sector (`geo_code^nace_r2 + year`) and country-year (`geo_code + year`) FE models examining sectoral mature workforce share (`55+`, `N = 1,907`), `55–64` employment (`N = 273`), and senior (`65+`) workforce share (`N = 1,806`, where `55–64` training has a `+0.032**`, $SE = 0.012$ association).
4. **Chapter 5 (`table_ch5_tech_health_regressions.md` / `.tex`, `2010–2024`):**
   * *Specification:* Two-way country and year FE regressions evaluating `55–74` digital skills and `55–64` employment across biennial `2021–2023` survey waves (`N = 34` in Models 1–2) and practicing nurse density (`per 100k`) and hospital bed density (`per 100k`) across healthcare observations (`N = 181` in Models 3–4).

---

## 5. Threats to Validity, Identification Boundaries & Mitigation Matrix

To preempt methodological critiques during commission defense or peer review, all claims in the thesis adhere strictly to the following identification boundaries:

| Methodological Risk | Potential Bias / Critique | Implemented Safeguard & Analytical Framing |
| :--- | :--- | :--- |
| **Reverse Causality & Endogeneity** | Higher GDP per capita or higher older-worker employment may simultaneously fund better healthcare and digital training, rather than purely resulting from them. | **Associational Conditional Framing:** Coefficients from TWFE specifications are interpreted strictly as *within-unit conditional associations* rather than structural causal parameters; no instrumental-variable or quasi-experimental claims are overstated. |
| **Cross-National Survey Reporting Bias** | Subjective self-reported morbidity (`EU-SILC hlth_silc_04`) varies systematically across national cultural norms and welfare generosity (e.g., Northern vs. Southern Europe). | **Objective Biomarker Triangulation:** Chapter 3 explicitly contrasts `EU-SILC` self-reported morbidity (statistically null in Model 3) against objective WHO/WB mortality-based metrics (`HALE` and premature NCD mortality `30–70`), turning measurement divergence into a substantive finding. |
| **Small-Cluster Asymptotics** | Cluster-robust standard errors can under-reject or over-reject when the number of clusters is moderate ($G = 20$ regions in Ch. 2; $43$ countries in Ch. 3; `17–18` peers in Ch. 4–6). | **Conservative Clustering & Specification Checks:** Standard errors are clustered at the highest aggregation level (`istat_code` / `iso3` / `geo_code`), and findings are triangulated across multiple outcome definitions, sub-samples (EU-27 vs. full EU/OECD), and non-parametric rank/quadrant diagnostics. |
| **Discrete Survey Waves in Digital Skills** | Eurostat `isoc_sk_dskl_i21` digital skills modules are fielded biennially (`2021`, `2023`) following the 2021 methodological break (`DigComp 2.0`). | **No Artificial Interpolation:** Missing inter-survey years are preserved as `NA` rather than linearly imputed, preventing artificial inflation of longitudinal degrees of freedom in Chapter 5 regressions. |
| **Ecological Fallacy** | Macro-regional or national correlations between workforce ageing, training, and digital readiness do not automatically imply individual-level behavioral elasticities. | **Multi-Level Triangulation:** Macro-national findings (Ch. 3–5) are paired with sub-national NUTS-2 evidence (Ch. 2) and sectoral NACE Rev. 2 disaggregation (Ch. 4) to narrow aggregation bias while explicitly noting micro-level data boundaries. |

---

## 6. Visual Communication & Publication Integrity Audit

All 41 thesis figures (`04_outputs/ch*/*.png` — 17 in Ch. 1, 8 in Ch. 2, 5 in Ch. 3, 4 in Ch. 4, 4 in Ch. 5, and 3 in Ch. 6) are governed by `03_models/wb_style_theme.R` in accordance with **World Bank Data Visualization Style Guidelines (DECDG)**:

* **Resolution & Glyph Fidelity:** Rendered via `ragg::agg_png` at **600 DPI** using macOS CoreText/HarfBuzz font shaping (`assets/fonts/Inter-*.ttf`, `JetBrainsMono-Bold.ttf`), guaranteeing crisp typographic kerning in LaTeX/Word manuscript compilation without subpixel raster blur.
* **Colorblind Accessibility:** Encodes analytical groupings using a verified colorblind-safe palette (`#002244` Deep Navy for EU & OECD, `#0071BC` Cerulean Blue for OECD Only, `#009CA6` Teal for EU Only, and `#C8102E` High-Contrast Crimson exclusively reserved for the **Italy Benchmark**).
* **Anti-Clutter & Provenance Rules:** Top and right plot spines are suppressed; gridlines are restricted to subtle horizontal reference lines; legends sit horizontally above the plot panel; direct country/region labels use physics-based `ggrepel` collision avoidance; and every figure embeds a dynamic footer (`wb_source_caption()`) listing exact institutional sources, sample year spans (`wb_year_span()`), and attribution to **Marco Crapanzano**.

---

## 7. Independent Verification Protocol (Auditor Checklist)

Any reviewer, supervisor, or institutional auditor can verify the integrity of the entire pipeline from a fresh clone:

1. **Syntax & PEP 8 Compliance Check:**
   ```bash
   python3 -m py_compile $(find 05_scripts -maxdepth 2 -name "*.py" | sort)
   ruff check 05_scripts/