# Compliance Study & Methodological Audit: International Research, Academic, Econometric, and Software Engineering Standards

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*

**Author:** Marco Crapanzano

**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome

**Repository Under Audit:** `Thesis_Ageing_Analysis_R`

**Audit Scope:** Complete end-to-end verification across Python ingestion pipelines (`05_scripts/`), harmonized processed datasets (`02_data_processed/`), R econometric and visualization scripts (`03_models/`), 24 publication-grade 600-DPI figures (`04_outputs/`), 4 econometric/synthesis tables (`04_outputs/`), and Markdown documentation (`docs/`).

---

## 1. Executive Audit Summary

This document establishes a formal compliance matrix and traceability audit demonstrating how the empirical pipeline, statistical modeling, visual outputs, and academic documentation of the dissertation satisfy **International Research Standards**, **Academic & Institutional Standards** (Sapienza University of Rome, Faculty of Economics), **Health & Econometric Reporting Guidelines**, **International Statistical Classifications**, and **Scientific Software Engineering & Reproducibility Standards**.

Every claim of compliance is mapped directly to verifiable repository artifacts, deterministic script executions, and explicit methodological guardrails.

| Standard Domain | Applicable Framework / Benchmark | Repository Verification Locus | Compliance Status |
| :--- | :--- | :--- | :---: |
| **1. Open Science & Data Stewardship** | FAIR Data Principles (Wilkinson et al., 2016); Tiered Research Data Management (TIER Protocol 4.0) | `01_data_raw/`, `02_data_processed/`, `03_models/`, `04_outputs/`, `05_scripts/` | **Verified** |
| **2. International Statistical Classifications** | ISO 3166-1 alpha-3, Eurostat NUTS-2 (`2021`), NACE Rev. 2, ISCED/EU-LFS (`trng_lfse_01`), Eurostat `isoc_sk_dskl_i21`, SHA/OECD Health Resources | `05_scripts/ch2_*` through `05_scripts/ch6_*` | **Verified** |
| **3. Econometric & Observational Reporting** | STROBE (von Elm et al., 2007), RECORD (Benchimol et al., 2015), AEA Data & Code Availability Policy | `03_models/*/01_*_econometrics_*.R`, `table_ch*.md`/`.csv` | **Verified** |
| **4. Scientific Data Visualization** | Tufte (2001) Data-Ink Principles; Okabe-Ito Colorblind-Safe Aesthetics; ISO/Journal 600-DPI Raster Standards | `03_models/*/02_*_visualizations_*.R`, 24 `.png` files in `04_outputs/` | **Verified** |
| **5. Academic Integrity & Citation Governance** | Sapienza Faculty of Economics *Linee Guida sul Plagio* (Giunta di Facoltà 2014/2015, Arts. 2, 4.1–4.2) | `docs/ch2_*`–`ch6_*`, `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` | **Verified** |
| **6. Software Engineering & Reproducibility** | PEP 8 (Python), Tidyverse Style Guide (R), Semantic Versioning (`1.0.0`), Git Version Control | `05_scripts/*.py`, `03_models/*.R`, Git commit history on `main` | **Verified** |

---

## 2. International Research & Data Stewardship Standards

### 2.1 FAIR Guiding Principles for Scientific Data Management (Wilkinson et al., 2016)

1. **Findable (`F1–F4`):**
   * *Standard Requirement:* Data and metadata are assigned globally unique, persistent identifiers and structured in a searchable, self-describing hierarchy.
   * *Repository Traceability:* All datasets are organized by thesis chapter (`ch2_italy_regional`, `ch3_eu_oecd`, `ch4_workforce_ageing`, `ch5_tech_health_workforce`, `ch6_conclusions`) with standardized variable naming (`iso3`, `geo_code`, `istat_code`, `year`, `nace_r2`) and explicit source provenance tags (e.g., `debt_source_provenance` in `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv`).
2. **Accessible (`A1–A2`):**
   * *Standard Requirement:* Data are retrievable via open, standardized protocols without proprietary lock-in.
   * *Repository Traceability:* Every processed panel (`02_data_processed/`) and regression/benchmark table (`04_outputs/`) is stored in plain-text UTF-8 CSV (`.csv`) and CommonMark/GitHub-Flavored Markdown (`.md`) formats alongside R/Python scripts, ensuring permanent readability across operating systems.
3. **Interoperable (`I1–I3`):**
   * *Standard Requirement:* Data use formal, accessible, shared, and broadly applicable vocabularies and international classifications.
   * *Repository Traceability:* Country entities map cleanly across ISO 3166-1 alpha-3 (`ITA`, `DEU`, `FRA`, `SWE`, etc.) and Eurostat 2-letter `geo` codes (`IT`, `DE`, `FR`, `SE`), harmonized via explicit lookup dictionaries inside `05_scripts/`.
4. **Reusable (`R1–R1.3`):**
   * *Standard Requirement:* Data are richly described with accurate attributes, clear provenance, and transparent missing-value semantics.
   * *Repository Traceability:* Off-survey calendar years in biennial surveys (e.g., `2022` and `2024` in Eurostat `isoc_sk_dskl_i21`) and post-2021 structural breaks (e.g., Italy's post-2021 `hlth_rs_bdsrg` series in `table_ch6_draghi_thesis_synthesis.md`) are explicitly preserved as `NA` / `nan` rather than masked by silent interpolation.

### 2.2 TIER Protocol 4.0 (Teaching Integrity in Empirical Research)

* *Standard Requirement:* Strict separation between read-only raw inputs, programmatic transformation scripts, analysis-ready processed datasets, statistical estimation scripts, and final outputs.
* *Repository Traceability:*
  * `01_data_raw/`: Immutable institutional source files (Eurostat, ISTAT, World Bank WDI, IMF WEO, WHO GHO).
  * `05_scripts/`: Deterministic Python ingestion and harmonization scripts (`*_ingestion.py`, `conclusions_synthesis.py`).
  * `02_data_processed/`: Clean, normalized analytical panels (`ch2_italy_regional_panel.csv`, `ch3_eu_oecd_macro_panel.csv`, `ch4_workforce_panel.csv`, `ch5_tech_health_panel.csv`, `ch6_draghi_thesis_panel.csv`).
  * `03_models/`: Versioned R econometric and visualization scripts (`01_*_econometrics_*.R`, `02_*_visualizations_*.R`).
  * `04_outputs/`: Regenerable publication tables and 600-DPI figures.

---

## 3. International Statistical & Institutional Classification Standards

To guarantee cross-national and longitudinal comparability for peer reviewers, the European Commission, OECD, and World Bank, all indicators strictly follow official international statistical taxonomies:

| Domain | Official Statistical Standard | Specific Codes / Harmonization Rule Applied | Verifiable Files |
| :--- | :--- | :--- | :--- |
| **Territorial Units (Italy)** | Eurostat NUTS 2021 (Level 2) & ISTAT Regional Codes | 20 Italian regions (`ITC1`–`ITG2` / ISTAT `01`–`20`) grouped into 4 official ISTAT macro-areas (`North-West`, `North-East`, `Center`, `South & Islands` / *Mezzogiorno*) | `05_scripts/ch2_italy_regional/italy_regional_ingestion.py`, `ch2_italy_regional_panel.csv` |
| **Sovereign Jurisdictions** | ISO 3166-1 alpha-3 & Eurostat `geo` | 43 EU-27 and OECD-38 economies (`Ch. 3`); 17–18 European/OECD benchmark peers (`Ch. 4–6`), separating `EU & OECD` dual members from `OECD Only` (`NOR`, `CHE`, `USA`) | `eu_oecd_macro_ingestion.py`, `conclusions_synthesis.py` |
| **Economic Activity** | NACE Rev. 2 (Statistical Classification of Economic Activities in the EU) | `TOTAL` (All activities), `C` (Manufacturing), `F` (Construction), `G` (Wholesale/Retail Trade), `J` (Information & Communication), `O` (Public Admin & Defence), `P` (Education), `Q` (Human Health & Social Work) | `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py`, `fig_ch4_sectoral_mature_share_italy.png` |
| **Digital Competencies** | Eurostat Digital Economy and Society Framework (`isoc_sk_dskl_i21`, post-2021 DigComp 2.2) | Indicator `I_DSK2_BAB` (Basic or above-basic overall digital skills), `unit = PC_IND`, explicitly filtered on `ind_type == "Y55_74"` and `ind_type == "Y25_54"` | `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`, `fig_ch5_digital_skills_age_gap.png` |
| **Healthcare Resources** | Joint OECD / Eurostat / WHO-Europe System of Health Accounts (`SHA` / `hlth_rs_prsns`) | Practicing nurse headcounts restricted strictly to `PRACT` (practicing) per `100,000` inhabitants, excluding non-comparable `LIC` (licensed) or `PROF` (professionally active) series | `tech_health_workforce_ingestion.py`, `fig_ch5_practicing_physicians_per_100k.png` |
| **Fiscal & Macro Accounts** | IMF Government Finance Statistics (`GFSM 2014`) & World Bank `WDI` | Prioritizes IMF WEO General Government Gross Debt (`GGXWDG_NGDP`) with World Bank (`GC.DOD.TOTL.GD.ZS`) fallback; output measured in constant PPP international dollars (`NY.GDP.PCAP.PP.KD`) | `eu_oecd_macro_ingestion.py`, `table_ch3_panel_regressions.md` |
| **Epidemiology & Longevity** | WHO Global Health Observatory (`GHO`) & World Bank Health Nutrition and Population | WHO Life Expectancy at birth (`LE`) and Healthy Life Expectancy (`HALE`); premature mortality from cardiovascular disease, cancer, diabetes, or CRD between ages `30–70` (`SH.DYN.NCOM.ZS`) | `eu_oecd_macro_ingestion.py`, `fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png` |

---

## 4. Econometric & Observational Research Reporting Standards

### 4.1 Alignment with STROBE, RECORD, and AEA Transparency Standards

Observational panel studies in health and labor economics must adhere to the **STROBE** (*Strengthening the Reporting of Observational Studies in Epidemiology*, von Elm et al., 2007), **RECORD** (*Reporting of Studies Conducted Using Observational Routinely-Collected Data*, Benchimol et al., 2015), and **American Economic Association (AEA) Data and Code Availability Policy** standards:

1. **Explicit Identification Boundary (Association vs. Causation):**
   * *Compliance Demonstration:* Across all four econometric tables (`Table 2.1`, `Table 3.1`, `Table 4.1`, `Table 5.1`) and all chapter documentation (`docs/ch2_empirical_findings.md` through `docs/ch6_empirical_findings.md`), parameters estimated via two-way fixed effects are explicitly defined as **within-unit conditional associations** rather than structural causal effects, avoiding over-claiming in the absence of quasi-experimental exogenous instruments.
2. **Two-Way Fixed-Effects (TWFE) & Multi-Dimensional Absorption:**
   * *Compliance Demonstration:* Implemented via `fixest::feols()` (`Berge, 2018`):
     * `Table 2.1`: Region (`istat_code`) + Year (`year`) fixed effects ($N = 380\text{–}434$).
     * `Table 3.1`: Country (`iso3`) + Year (`year`) fixed effects ($N = 428\text{–}1{,}032$).
     * `Table 4.1`: Interacted Country $\times$ Sector (`geo_code^nace_r2`) + Year (`year`) fixed effects in Models 1, 2, and 4 ($N = 1{,}806\text{–}1{,}907$), and Country + Year fixed effects in Model 3 ($N = 273$).
     * `Table 5.1`: Country (`geo_code`) + Year (`year`) fixed effects ($N = 34$ for biennial digital waves; $N = 181$ for health resources).
3. **Cluster-Robust Variance-Covariance Estimation:**
   * *Compliance Demonstration:* Standard errors are clustered at the highest sovereign or administrative sampling unit (`istat_code` in Ch. 2; `iso3` in Ch. 3; `geo_code` in Ch. 4 and Ch. 5) to account for arbitrary serial correlation and cross-sectoral correlation within jurisdictions (Cameron & Miller, 2015).
4. **Full Diagnostic Disclosure (`modelsummary`):**
   * *Compliance Demonstration:* Every regression table (`table_ch2_regional_regressions.md`, `table_ch3_panel_regressions.md`, `table_ch4_workforce_regressions.md`, `table_ch5_tech_health_regressions.md`) reports exact observation counts ($N$), total $R^2$, within-unit $R^2_{\text{Within}}$, fixed-effects indicators, clustered standard errors in parentheses, and standardized significance thresholds ($* p < 0.1$, $** p < 0.05$, $*** p < 0.01$).

---

## 5. Scientific Data Visualization & Graphic Design Standards

All **24 figures** across `04_outputs/` (8 in Ch. 2, 5 in Ch. 3, 4 in Ch. 4, 4 in Ch. 5, and 3 in Ch. 6) adhere to strict quantitative graphic design standards (Tufte, 2001; Cleveland, 1994; Okabe & Ito, 2008):

1. **Print-Grade Spatial Resolution (600 DPI):**
   * Every figure is exported via `ggplot2::ggsave(..., dpi = 600)` in lossless PNG format (`04_outputs/`) with unified physical aspect ratios (`10 × 6` or `11 × 6.5` inches), meeting or exceeding the 300–600 DPI raster requirement of international peer-reviewed journals (e.g., *Journal of Health Economics*, *Health Economics*, *Labour Economics*).
2. **Colorblind-Safe & Print-Contrast Palette:**
   * Visual encodings rely on a high-contrast semantic palette—deep navy (`#0F2537` / `#1B365D`) for EU/OECD comparators, crimson red (`#C8102E` / `#D62728`) for Italy/focal alerts, and cerulean blue (`#0072B2` / `#1F77B4`) for OECD-only peers—preserving legibility under deuteranopia/protanopia and grayscale printing.
3. **High Data-Ink Ratio & Direct Labeling:**
   * Chartjunk, 3D effects, dual-axis distortions, and redundant gridlines are eliminated. Horizontal bar charts, dumbbell gap plots, quadrant scatter plots, and longitudinal trajectories employ direct data labels, dashed sample median reference lines (`fig_ch3_dependency_vs_debt.png`, `fig_ch6_policy_quadrant_retention_digital.png`), and explicit source/sample footers on every canvas.
4. **Zero Label Overlap & Typographic Hierarchy:**
   * Scatter plot annotations utilize `ggrepel::geom_text_repel()` with fixed random seeds (`seed = 42`) to ensure deterministic, non-overlapping country and regional labels across every re-execution.

---

## 6. Academic Integrity & Institutional Standards (Sapienza University of Rome)

### 6.1 Compliance with *Linee Guida sul Plagio della Facoltà di Economia*

This dissertation and its supporting documentation (`docs/`) are governed by the **Linee Guida sul Plagio della Facoltà di Economia** (Sapienza University of Rome, approved by the Giunta di Facoltà on 20 November 2014 and amended on 4 November 2015):

1. **Original Empirical Elaboration (Art. 2):**
   * *Standard Requirement:* Academic theses must reflect personal intellectual elaboration and critical synthesis rather than unattributed compilation.
   * *Compliance Demonstration:* All 24 visual figures and 4 econometric regression tables are original empirical elaborations (*"Marco Crapanzano's elaboration on..."*) computed directly from primary public statistical repositories, accompanied by original economic and policy interpretation.
2. **Explicit Source Attribution & Quotation Governance (Art. 4.1):**
   * *Standard Requirement:* Every external concept, empirical finding, or institutional framework—whether quoted verbatim or paraphrased—must cite the author and publication year.
   * *Compliance Demonstration:* In `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` and `docs/ch6_empirical_findings.md`, every theoretical or institutional reference (e.g., Draghi, 2024; Becker, 1964; Bloom et al., 2015; Cylus et al., 2019; Jürges, 2007; OECD, 2023; WHO, 2020; European Commission, 2021, 2022) is explicitly cited in-text alongside the corresponding primary dataset codes (`Eurostat`, `ISTAT`, `IMF`, `World Bank`, `WHO`).
3. **Complete Bibliographic Metadata (Art. 4.2):**
   * *Standard Requirement:* The bibliography must list all consulted and cited works with author(s), publication year, title, journal/volume, page numbers (where applicable), and publisher/institution.
   * *Compliance Demonstration:* Section 8 of `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` provides a consolidated, Art. 4.2-compliant reference list covering all theoretical, institutional, and statistical sources used across Chapters 1–6.

---

## 7. Scientific Software Engineering & Reproducibility Standards

### 7.1 Coding Standards, Determinism & Auditability

1. **Language-Specific Style & Modularity:**
   * **Python Ingestion Layer (`05_scripts/`, PEP 8):** Modular, single-responsibility ingestion scripts (`italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`) with explicit type validation, missing-value assertions, and deterministic sorting (`sort_values`).
   * **R Econometric & Visualization Layer (`03_models/`, Tidyverse Style Guide):** Explicit namespace qualification (`dplyr::`, `ggplot2::`, `fixest::`, `modelsummary::`), relative project-root paths (eliminating machine-specific `setwd()` calls), and explicit semantic versioning in filenames (`_1.0.0.R`, `_1.0.3.R`).
2. **Deterministic Execution & Reproducibility Verification:**
   * Every figure and table in `04_outputs/` can be regenerated from `02_data_processed/` via a single non-interactive command sequence (`Rscript 03_models/...`), with fixed random seeds (`set.seed(42)`) guaranteeing bit-for-bit identical visual layout across runs.
3. **Version Control & Immutable Audit Trail (Git):**
   * All code, processed data, tables, figures, and documentation are tracked under Git on branch `main`, providing a cryptographically hashed commit history documenting every methodological refinement, diagnostic check, and publication output.

---

## 8. Traceability Matrix: End-to-End Verification Map

| Thesis Chapter | Python Ingestion Script (`05_scripts/`) | Processed Panel (`02_data_processed/`) | R Econometrics & Viz (`03_models/`) | Verified Outputs (`04_outputs/`) | Documentation (`docs/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ch. 2 (Italy Regional)** | `ch2_italy_regional/italy_regional_ingestion.py` | `ch2_italy_regional/ch2_italy_regional_panel.csv` | `01_ch2_italy_regional_econometrics_1.0.0.R`, `02_ch2_italy_regional_visualizations_1.0.0.R` | `table_ch2_regional_regressions.md` + 8 `.png` figures | `docs/ch2_empirical_findings.md` |
| **Ch. 3 (EU/OECD Macro)** | `ch3_eu_oecd/eu_oecd_macro_ingestion.py` | `ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` | `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, `03_ch3_eu_oecd_visualizations_1.0.0.R` | `table_ch3_panel_regressions.md` + 5 `.png` figures | `docs/ch3_empirical_findings.md` |
| **Ch. 4 (Workforce)** | `ch4_workforce_ageing/workforce_ageing_ingestion.py` | `ch4_workforce_ageing/ch4_workforce_panel.csv` | `01_ch4_workforce_ageing_econometrics_1.0.0.R`, `02_ch4_workforce_ageing_visualizations_1.0.0.R` | `table_ch4_workforce_regressions.md` + 4 `.png` figures | `docs/ch4_empirical_findings.md` |
| **Ch. 5 (Tech & Health)** | `ch5_tech_health_workforce/tech_health_workforce_ingestion.py` | `ch5_tech_health_workforce/ch5_tech_health_panel.csv` | `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, `02_ch5_tech_health_workforce_visualizations_1.0.0.R` | `table_ch5_tech_health_regressions.md` + 4 `.png` figures | `docs/ch5_empirical_findings.md` |
| **Ch. 6 (Synthesis)** | `ch6_conclusions/conclusions_synthesis.py` | `ch6_conclusions/ch6_draghi_thesis_panel.csv` | `01_ch6_conclusions_visualizations_1.0.0.R`, `02_ch6_policy_roadmap_visualization_1.0.0.R` | `table_ch6_draghi_thesis_synthesis.md` + 3 `.png` figures | `docs/ch6_empirical_findings.md` |

---

## 9. Compliance References

* **American Economic Association (AEA)** (2020). *Data and Code Availability Policy*. Pittsburgh, PA: AEA.
* **Benchimol, E. I., Smeeth, L., Guttmann, A., et al.** (2015). The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) Statement. *PLOS Medicine*, 12(10), e1001885.
* **Berge, L.** (2018). *Efficient Estimation of Maximum Likelihood Models with Multiple Fixed-Effects: The R Package `FENmlm` / `fixest`*. CREA Discussion Paper Series, University of Luxembourg.
* **Cameron, A. C., & Miller, D. L.** (2015). A Practitioner's Guide to Cluster-Robust Inference. *Journal of Human Resources*, 50(2), 317–372.
* **Cleveland, W. S.** (1994). *The Elements of Graphing Data* (Revised ed.). Summit, NJ: Hobart Press.
* **Okabe, M., & Ito, K.** (2008). *Color Universal Design (CUD): How to Make Figures and Presentations That Are Friendly to Colorblind People*. Tokyo: J*FLY.
* **Project TIER** (2020). *TIER Protocol 4.0: Documentation Standards for Empirical Research*. Haverford, PA: Haverford College.
* **Sapienza Università di Roma — Facoltà di Economia** (2015). *Linee Guida sul Plagio della Facoltà di Economia* (Approvate dalla Giunta di Facoltà il 20 novembre 2014 e modificate il 4 novembre 2015). Roma: Sapienza Università di Roma.
* **Tufte, E. R.** (2001). *The Visual Display of Quantitative Information* (2nd ed.). Cheshire, CT: Graphics Press.
* **von Elm, E., Altman, D. G., Egger, M., Pocock, S. J., Gøtzsche, P. C., & Vandenbroucke, J. P.** (2007). The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) Statement. *The Lancet*, 370(9596), 1453–1457.
* **Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al.** (2016). The FAIR Guiding Principles for Scientific Data Management and Stewardship. *Scientific Data*, 3, 160018.