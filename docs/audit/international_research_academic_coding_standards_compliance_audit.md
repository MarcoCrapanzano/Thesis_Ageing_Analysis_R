# Methodological Alignment & Reproducibility Audit: Research, Academic, Econometric, and Software Engineering Practices

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*

**Author:** Marco Crapanzano

**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome

**Repository Under Review:** `Thesis_Ageing_Analysis_R`

**Review Scope:** End-to-end documentation across Python ingestion and cohort-study pipelines (`05_scripts/`), harmonized processed datasets (`02_data_processed/`), R econometric and visualization scripts (`03_models/`), 41 600-DPI figures (`04_outputs/`), 7 summary/econometric/synthesis tables (`04_outputs/`), and Markdown documentation (`docs/`).

---

## 1. Executive Methodological Summary

This document provides a structured traceability and self-audit matrix detailing how the empirical pipeline, statistical modeling, visual outputs, and academic documentation of the dissertation **align with** established open-science principles, observational reporting guidelines, official statistical classifications, and Sapienza Faculty of Economics academic rules.

**Scope & Disclaimer:** External research frameworks referenced in this document (such as the FAIR Principles, TIER Protocol, STROBE, RECORD, and AEA availability policies) are methodological guidelines rather than certifying authorities. References to them indicate voluntary alignment in project design and documentation, not formal third-party certification, endorsement, or audit by the issuing organizations. Every methodological claim is mapped directly to verifiable repository artifacts and deterministic script executions.

| Methodological Domain | Reference Framework / Benchmark | Repository Verification Locus | Alignment Status |
| :--- | :--- | :--- | :---: |
| **1. Open Science & Data Stewardship** | FAIR Guiding Principles (Wilkinson et al., 2016); Tiered Research Data Management (TIER Protocol 4.0) | `01_data_raw/`, `02_data_processed/`, `03_models/`, `04_outputs/`, `05_scripts/` | **Aligned (Self-Audited)** |
| **2. International Statistical Classifications** | ISO 3166-1 alpha-3, Eurostat NUTS-2 (`2021`), `demo_pjan` / `demo_r_pjangroup`, NACE Rev. 2, EU-LFS (`trng_lfse_01`), Eurostat `isoc_sk_dskl_i21`, SHA/OECD Health Resources | `05_scripts/ch1_*` through `05_scripts/ch6_*` | **Conforms to Taxonomies** |
| **3. Econometric & Observational Reporting** | STROBE (von Elm et al., 2007), RECORD (Benchimol et al., 2015), AEA Data & Code Availability Policy | `03_models/*/01_*_econometrics_*.R`, `table_ch*.md`/`.csv`/`.tex` | **Aligned (Self-Audited)** |
| **4. Scientific Data Visualization** | Tufte (2001) Data-Ink Principles; World Bank DECDG Palette & Colorblind-Safe Aesthetics; 600-DPI Raster Print Specifications | `03_models/*/*.R`, 41 `.png` files in `04_outputs/` | **Implemented** |
| **5. Academic Integrity & Citation Governance** | Sapienza Faculty of Economics *Linee Guida sul Plagio* (Giunta di Facoltà 2014/2015, Arts. 2, 4.1–4.2) | `docs/empirical_findings/chapter_*`, `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` | **Adheres to Faculty Rules** |
| **6. Software Engineering & Reproducibility** | PEP 8 (Python), Tidyverse Style Guide (R), Semantic Versioning (`1.0.0`), Git Version Control | `05_scripts/*.py`, `03_models/*.R`, Git commit history on `main` | **Implemented** |

---

## 2. Open Science & Data Stewardship Practices

### 2.1 Alignment with FAIR Guiding Principles (Wilkinson et al., 2016)

1. **Findable (`F1–F4`):**
   * *Guideline Principle:* Data and metadata are assigned clear identifiers and structured in a searchable, self-describing hierarchy.
   * *Repository Implementation:* Datasets are organized by thesis chapter (`ch1_demographics`, `ch2_italy_regional`, `ch3_eu_oecd`, `ch4_workforce_ageing`, `ch5_tech_health_workforce`, `ch6_conclusions`) with standardized variable naming (`unit_id`, `iso3`, `geo_code`, `istat_code`, `year`, `nace_r2`) and explicit source provenance tags (e.g., `debt_source_provenance` in `02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv`).
2. **Accessible (`A1–A2`):**
   * *Guideline Principle:* Data are retrievable via open, standardized formats without proprietary software lock-in.
   * *Repository Implementation:* Every processed panel/snapshot (`02_data_processed/`) and summary/regression/benchmark table (`04_outputs/`) is stored in plain-text UTF-8 CSV (`.csv`) and Markdown (`.md`) formats (plus `.tex` for regression tables) alongside R and Python scripts.
3. **Interoperable (`I1–I3`):**
   * *Guideline Principle:* Data use formal, shared, and broadly applicable vocabularies and international classifications.
   * *Repository Implementation:* Country and regional entities map across ISO 3166-1 alpha-3 (`ITA`, `DEU`, `FRA`, `SWE`, `JPN`, etc.), Eurostat 2-letter `geo` codes (`IT`, `DE`, `FR`, `SE`), and ISTAT/NUTS-2 regional identifiers, harmonized via explicit lookup dictionaries inside `05_scripts/`.
4. **Reusable (`R1–R1.3`):**
   * *Guideline Principle:* Data are richly described with clear provenance and transparent missing-value semantics.
   * *Repository Implementation:* Unavailable 10-year cohort horizons in Chapter 1, off-survey calendar years in biennial surveys (e.g., `2022` and `2024` in Eurostat `isoc_sk_dskl_i21`), and post-2021 coverage gaps (e.g., Italy's post-2021 `hlth_rs_bdsrg` entry in `table_ch6_draghi_thesis_synthesis.md`) are explicitly preserved as `NA` / `nan` rather than masked by silent interpolation.

### 2.2 Alignment with TIER Protocol 4.0 (Teaching Integrity in Empirical Research)

* *Guideline Principle:* Separation between read-only raw inputs, programmatic transformation scripts, analysis-ready processed datasets, statistical estimation scripts, and final outputs.
* *Repository Implementation:*
  * `01_data_raw/`: Immutable institutional source files retrieved from public statistical repositories (Eurostat, ISTAT, World Bank WDI, IMF WEO, WHO GHO), used strictly under their respective public-data attribution terms without implying institutional endorsement.
  * `05_scripts/`: Deterministic Python ingestion, cohort-study, and synthesis scripts (`ch1_*`, `*_ingestion.py`, `conclusions_synthesis.py`).
  * `02_data_processed/`: Clean, normalized analytical panels and snapshots (`ch1_*_latest.csv`, `ch2_italy_regional_panel.csv`, `ch3_eu_oecd_macro_panel.csv`, `ch4_workforce_panel.csv`, `ch5_tech_health_panel.csv`, `ch6_draghi_thesis_panel.csv`).
  * `03_models/`: Versioned R econometric and visualization scripts.
  * `04_outputs/`: Regenerable tables and 600-DPI figures.

---

## 3. Conformance to International Statistical Taxonomies

To support cross-national and longitudinal comparability, all indicators use official public statistical classifications and series definitions:

| Domain | Reference Statistical Taxonomy | Specific Codes / Harmonization Rule Applied | Verifiable Files |
| :--- | :--- | :--- | :--- |
| **Demographic Cohorts & Pyramids** | Eurostat `demo_pjan` & `demo_r_pjangroup` + World Bank Age-Sex Series | 5-year age brackets (`2025` latest wave) across 51 nations (`EU & OECD`, `EU Only`, `OECD Only`, `Global Comparator`) and 21 Italian NUTS-2 / autonomous-province units; `65+`, `80+`, and `55–64` (`Y55-59 + Y60-64`) shares, dependency/support ratios, sex ratios, and 10-year shifts | `05_scripts/ch1_demographics/ch1_*_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py`, `table_ch1_demographic_significance.md`, `table_ch1_age55_64_workforce.md` |
| **Territorial Units (Italy)** | Eurostat NUTS 2021 (Level 2) & ISTAT Regional Codes | 20 Italian regions (`ITC1`–`ITG2` / ISTAT `01`–`20`) in Ch. 2 (`21` regional/autonomous-province units in Ch. 1) grouped into 4 official ISTAT macro-areas (`North-West`, `North-East`, `Center`, `South & Islands` / *Mezzogiorno*) | `05_scripts/ch2_italy_regional/italy_regional_ingestion.py`, `ch2_italy_regional_panel.csv` |
| **Sovereign Jurisdictions** | ISO 3166-1 alpha-3 & Eurostat `geo` | 51 study nations (`Ch. 1`); 43 EU-27 and OECD-38 economies (`Ch. 3`); 17 European/OECD peers (`Ch. 4–5`) and 18 benchmark economies (`Ch. 6`), separating `EU & OECD` dual members from `OECD Only` (`NOR`, `CHE`, `USA`, `JPN`, etc.) | `ch1_nations_pyramids_ingestion.py`, `eu_oecd_macro_ingestion.py`, `conclusions_synthesis.py` |
| **Economic Activity** | NACE Rev. 2 (Statistical Classification of Economic Activities in the EU) | `TOTAL` (All activities), `C` (Manufacturing), `F` (Construction), `G` (Wholesale/Retail Trade), `J` (Information & Communication), `O` (Public Admin & Defence), `P` (Education), `Q` (Human Health & Social Work) | `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py`, `fig_ch4_sectoral_mature_share_italy.png` |
| **Digital Competencies** | Eurostat Digital Economy and Society Framework (`isoc_sk_dskl_i21`, post-2021 DigComp) | Indicator `I_DSK2_BAB` (Basic or above-basic overall digital skills), `unit = PC_IND`, explicitly filtered on `ind_type == "Y55_74"` and `ind_type == "Y25_54"` | `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`, `fig_ch5_digital_skills_age_gap.png` |
| **Healthcare Resources** | Joint OECD / Eurostat / WHO-Europe System of Health Accounts (`SHA` / `hlth_rs_prsns`) | Practicing nurse headcounts restricted strictly to `PRACT` (practicing) per `100,000` inhabitants, excluding non-comparable `LIC` (licensed) or `PROF` (professionally active) series | `tech_health_workforce_ingestion.py`, `fig_ch5_practicing_nurses_per_100k.png` |
| **Fiscal & Macro Accounts** | IMF Government Finance Statistics (`GFSM 2014`) & World Bank `WDI` | Prioritizes IMF WEO General Government Gross Debt (`GGXWDG_NGDP`) with World Bank (`GC.DOD.TOTL.GD.ZS`) fallback; output measured in constant PPP international dollars (`NY.GDP.PCAP.PP.KD`) | `eu_oecd_macro_ingestion.py`, `table_ch3_panel_regressions.md` |
| **Epidemiology & Longevity** | WHO Global Health Observatory (`GHO`) & World Bank Health Nutrition and Population | WHO Life Expectancy at birth (`LE`) and Healthy Life Expectancy (`HALE`); premature mortality from cardiovascular disease, cancer, diabetes, or CRD between ages `30–70` (`SH.DYN.NCOM.ZS`) | `eu_oecd_macro_ingestion.py`, `fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png` |

---

## 4. Econometric & Observational Reporting Practices

### 4.1 Alignment with STROBE, RECORD, and AEA Availability Principles

To promote transparent reporting of observational panel studies, the econometric documentation follows practices outlined in the **STROBE** (*Strengthening the Reporting of Observational Studies in Epidemiology*, von Elm et al., 2007), **RECORD** (*Reporting of Studies Conducted Using Observational Routinely-Collected Data*, Benchimol et al., 2015), and **American Economic Association (AEA) Data and Code Availability Policy** guidelines:

1. **Explicit Identification Boundary (Association vs. Causation):**
   * *Methodological Implementation:* Across all four econometric tables (`Table 2.1`, `Table 3.1`, `Table 4.1`, `Table 5.1`) and all chapter empirical findings (`docs/empirical_findings/chapter_*`), parameters estimated via two-way fixed effects are explicitly defined as **within-unit conditional associations** rather than structural causal effects, avoiding over-claiming in the absence of quasi-experimental exogenous instruments.
2. **Two-Way Fixed-Effects (TWFE) & Multi-Dimensional Absorption:**
   * *Methodological Implementation:* Implemented via `fixest::feols()` (`Berge, 2018`):
     * `Table 2.1`: Region (`istat_code`) + Year (`year`) fixed effects ($N = 380$ in Model 4; $N = 434$ in Models 1–3, `2002–2023`).
     * `Table 3.1`: Country (`iso3`) + Year (`year`) fixed effects ($N = 428\text{–}1{,}032$, `2000–2023`).
     * `Table 4.1`: Interacted Country $\times$ Sector (`geo_code^nace_r2`) + Year (`year`) fixed effects in Models 1, 2, and 4 ($N = 1{,}806\text{–}1{,}907$), and Country + Year fixed effects in Model 3 ($N = 273$, `2005–2024`).
     * `Table 5.1`: Country (`geo_code`) + Year (`year`) fixed effects ($N = 34$ for biennial `2021–2023` digital waves; $N = 181$ for healthcare capacity).
3. **Cluster-Robust Variance-Covariance Estimation:**
   * *Methodological Implementation:* Standard errors are clustered at the highest sovereign or administrative sampling unit (`istat_code` in Ch. 2; `iso3` in Ch. 3; `geo_code` in Ch. 4 and Ch. 5) to account for arbitrary serial correlation and cross-sectoral correlation within jurisdictions (Cameron & Miller, 2015).
4. **Full Diagnostic Disclosure (`modelsummary`):**
   * *Methodological Implementation:* Every regression table (`table_ch2_regional_regressions.md`, `table_ch3_panel_regressions.md`, `table_ch4_workforce_regressions.md`, `table_ch5_tech_health_regressions.md`) reports exact observation counts ($N$), total $R^2$, within-unit $R^2_{\text{Within}}$, fixed-effects indicators, clustered standard errors in parentheses, and standardized significance thresholds ($* p < 0.1$, $** p < 0.05$, $*** p < 0.01$).

---

## 5. Scientific Data Visualization & Graphic Design Practices

All **41 figures** across `04_outputs/` (17 in Ch. 1, 8 in Ch. 2, 5 in Ch. 3, 4 in Ch. 4, 4 in Ch. 5, and 3 in Ch. 6) are constructed using established quantitative graphic design principles (Tufte, 2001; Cleveland, 1994; Okabe & Ito, 2008) and the World Bank DECDG theme (`03_models/wb_style_theme.R`):

1. **High-Resolution Print Output (600 DPI):**
   * Every figure is rendered via `ragg::agg_png` at **600 DPI** with project-bundled TrueType fonts (`assets/fonts/Inter-*.ttf`, `JetBrainsMono-Bold.ttf`) in PNG format (`04_outputs/`).
2. **Colorblind-Safe & Print-Contrast Palette:**
   * Visual encodings use `#002244` Deep Navy for EU & OECD comparators, `#0071BC` Cerulean Blue for OECD-only peers, `#009CA6` Teal for EU-only series, and `#C8102E` Crimson for Italy/focal alerts, preserving contrast across color-vision profiles and print formats.
3. **High Data-Ink Ratio & Direct Labeling:**
   * 3D effects, dual-axis distortions, and redundant gridlines are omitted. Population pyramids, pace-vs-level scatters, bar charts, dumbbell gap plots, quadrant scatters, regional slopes, and longitudinal trajectories use direct value labels, reference lines/medians, and dynamic source-year footers (`wb_source_caption()` and `wb_year_span()`).
4. **Zero Label Overlap & Typographic Hierarchy:**
   * Scatter plot annotations utilize `ggrepel::geom_text_repel()` with fixed random seeds (`set.seed(42)`) to maintain deterministic, non-overlapping labels across runs.

---

## 6. Academic Integrity & Institutional Rules (Sapienza University of Rome)

### 6.1 Adherence to *Linee Guida sul Plagio della Facoltà di Economia*

This dissertation and its supporting documentation (`docs/`) follow the **Linee Guida sul Plagio della Facoltà di Economia** (Sapienza University of Rome, approved by the Giunta di Facoltà on 20 November 2014 and amended on 4 November 2015):

1. **Original Empirical Elaboration (Art. 2):**
   * *Institutional Requirement:* Academic theses must reflect personal intellectual elaboration and critical synthesis rather than unattributed compilation.
   * *Implementation:* All 41 visual figures and 7 summary/regression/synthesis tables (`Tables 1.1–1.2` and `Tables 2.1–6.1`) are original empirical elaborations (*"Marco Crapanzano's elaboration on..."*) computed directly from official statistical repositories, accompanied by original economic and policy interpretation.
2. **Explicit Source Attribution & Quotation Governance (Art. 4.1):**
   * *Institutional Requirement:* Every external concept, empirical finding, or institutional framework—whether quoted verbatim or paraphrased—must cite the author and publication year.
   * *Implementation:* In `docs/supplementary_academic_literature_snippets_sapienza_compliant.md`, `docs/draghi_report_citations_thesis_defense_matrix.md`, and `docs/empirical_findings/chapter_6_empirical_findings_policy_synthesis.md`, theoretical and institutional references (e.g., Draghi, 2024; Becker, 1964; Bloom et al., 2015; Cylus et al., 2019; Jürges, 2007; OECD, 2023; WHO, 2010, 2020, 2024; European Commission, 2021, 2022) are cited in-text alongside the corresponding primary dataset codes (`Eurostat`, `ISTAT`, `IMF`, `World Bank`, `WHO`).
3. **Complete Bibliographic Metadata (Art. 4.2):**
   * *Institutional Requirement:* The bibliography must list all consulted and cited works with author(s), publication year, title, journal/volume, page numbers (where applicable), and publisher/institution.
   * *Implementation:* The reference section of `docs/supplementary_academic_literature_snippets_sapienza_compliant.md` provides complete bibliographic metadata covering all theoretical, institutional, and statistical sources used across Chapters 1–6.

---

## 7. Scientific Software Engineering & Reproducibility Practices

### 7.1 Coding Style, Determinism & Auditability

1. **Language-Specific Style & Modularity:**
   * **Python Ingestion & Cohort-Study Layer (`05_scripts/`, PEP 8):** Modular, single-responsibility scripts (`ch1_*`, `italy_regional_ingestion.py`, `eu_oecd_macro_ingestion.py`, `workforce_ageing_ingestion.py`, `tech_health_workforce_ingestion.py`, `conclusions_synthesis.py`) with explicit type validation, missing-value assertions, and deterministic sorting (`sort_values`).
   * **R Econometric & Visualization Layer (`03_models/`, Tidyverse Style Guide):** Explicit namespace qualification (`dplyr::`, `ggplot2::`, `fixest::`, `modelsummary::`), relative project-root paths, and explicit semantic versioning in filenames (`_1.0.0.R`, `_1.0.3.R`).
2. **Deterministic Execution & Reproducibility:**
   * Every figure and table in `04_outputs/` can be regenerated via Python ingestion/cohort-study/synthesis scripts and R econometric/visualization scripts (`Rscript 03_models/...`), with fixed random seeds (`set.seed(42)`) maintaining consistent visual layouts across runs.
3. **Version Control & History (Git):**
   * Code, processed data, tables, figures, and documentation are tracked under Git on branch `main`, preserving a complete revision history of methodological refinements and output generation.

---

## 8. Traceability Matrix: End-to-End Verification Map

| Thesis Chapter | Python Ingestion / Study Script (`05_scripts/`) | Processed Panel / Snapshot (`02_data_processed/`) | R Econometrics & Viz (`03_models/`) | Generated Outputs (`04_outputs/`) | Documentation (`docs/empirical_findings/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ch. 1 (Demographics & `55–64` Cohort)** | `ch1_demographics/ch1_*_ingestion.py`, `ch1_other_demographic_study.py`, `ch1_age55_64_workforce_study.py` | `ch1_demographics/ch1_*_latest.csv` | `01_ch1_italy_pyramids_viz_1.0.0.R` through `04_ch1_age55_64_workforce_1.0.0.R` | `table_ch1_demographic_significance.md`, `table_ch1_age55_64_workforce.md` + 17 `.png` figures | `chapter_1_empirical_findings_demographic_baseline.md` |
| **Ch. 2 (Italy Regional)** | `ch2_italy_regional/italy_regional_ingestion.py` | `ch2_italy_regional/ch2_italy_regional_panel.csv` | `01_ch2_italy_regional_econometrics_1.0.0.R`, `02_ch2_italy_regional_visualizations_1.0.0.R`, `03_ch2_italy_workforce_ageing_viz_1.0.0.R` | `table_ch2_regional_regressions.md` + 8 `.png` figures | `chapter_2_empirical_findings_regional_evidence.md` |
| **Ch. 3 (EU/OECD Macro)** | `ch3_eu_oecd/eu_oecd_macro_ingestion.py` | `ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv` | `02_ch3_eu_oecd_panel_econometrics_1.0.3.R`, `03_ch3_eu_oecd_visualizations_1.0.0.R` | `table_ch3_panel_regressions.md` + 5 `.png` figures | `chapter_3_empirical_findings_cross_national_evidence.md` |
| **Ch. 4 (Workforce)** | `ch4_workforce_ageing/workforce_ageing_ingestion.py` | `ch4_workforce_ageing/ch4_workforce_panel.csv` | `01_ch4_workforce_ageing_econometrics_1.0.0.R`, `02_ch4_workforce_ageing_visualizations_1.0.0.R` | `table_ch4_workforce_regressions.md` + 4 `.png` figures | `chapter_4_empirical_findings_workforce_ageing_evidence.md` |
| **Ch. 5 (Tech & Health)** | `ch5_tech_health_workforce/tech_health_workforce_ingestion.py` | `ch5_tech_health_workforce/ch5_tech_health_panel.csv` | `01_ch5_tech_health_workforce_econometrics_1.0.0.R`, `02_ch5_tech_health_workforce_visualizations_1.0.0.R` | `table_ch5_tech_health_regressions.md` + 4 `.png` figures | `chapter_5_empirical_findings_technological_healthcare_evidence.md` |
| **Ch. 6 (Synthesis)** | `ch6_conclusions/conclusions_synthesis.py` | `ch6_conclusions/ch6_draghi_thesis_panel.csv` | `01_ch6_conclusions_visualizations_1.0.0.R`, `02_ch6_policy_roadmap_visualization_1.0.0.R` | `table_ch6_draghi_thesis_synthesis.md` + 3 `.png` figures | `chapter_6_empirical_findings_policy_synthesis.md` |

---

## 9. Methodological References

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