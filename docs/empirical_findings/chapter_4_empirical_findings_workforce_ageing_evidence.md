# Chapter 4 Empirical Findings: Workforce Challenges in Ageing Systems — Sectoral & Cross-National Labor Dynamics

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv`, `04_outputs/ch4_workforce_ageing/`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 4 covers Pillar 2 (*Workforce Challenges in Ageing Systems*) across **Italy, EU-27/EEA, and OECD comparators over `2005–2024`**, analyzing NACE Rev. 2 sectoral employment (`lfsa_egan2`), `55–64` employment (`lfsi_emp_a`), and `55–64` adult training (`trng_lfse_01`).

* **Sectoral Contraction & Retention (`Table 4.1`, Models 1–2):** Within country-sector panels (`N = 1,907`), `log_emp_total` has a negative association with the `55+` workforce share (`-5.709***`, `SE = 1.137`, implying `-0.571 pp` for a `-0.1` log-employment change), while national `55–64` employment has a positive association (`0.284***` in Model 1; `0.261***` in Model 2).
* **Ageing Across Italian Sectors (`fig_ch4_sectoral_mature_share_italy.png`, `2008–2024`):** Shares of workers aged `55+` in Italy rose across every tracked NACE Rev. 2 sector, reaching `34.9%` in Education (`+12.8 pp`), `34.0%` in Public Administration & Defence (`+18.7 pp`), `27.2%` in Human Health & Social Work (`+13.3 pp`), `25.8%` in Construction (`+15.4 pp`), `23.0%` in Wholesale & Retail Trade (`+11.1 pp`), `21.9%` in Manufacturing (`+13.2 pp`), and `17.9%` in Information & Communication (`+11.5 pp`).
* **Retention vs. Mature Share & Training (`Table 4.1`, Models 3–4):** Italy holds the 2nd-highest `55+` share of total employment (`25.6%`, behind Germany's `27.3%`) but ranks 14th of 17 peers in `55–64` employment (`60.1%`), exhibits a low `65+` employment share (`~3.3%`), and records a `6.8%` (`6.80%`) `55–64` adult training rate (`Table 6.1`). In Model (4) (`N = 1,806`), `55–64` training participation associates positively with the `65+` employment share (`0.032**`, `SE = 0.012`).

---

## 2. Data Provenance & Econometric Identification Framework

Generated via `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py` and estimated via `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R` and `03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`.

* **Fixed Effects & Clustering:** Models (1), (2), and (4) use country × sector (`geo_code^nace_r2`) and `year` fixed effects across NACE Rev. 2 sectors `C` (Manufacturing), `F` (Construction), `G` (Wholesale & Retail Trade), `J` (Information & Communication), `O` (Public Administration & Defence), `P` (Education), and `Q` (Human Health & Social Work); Model (3) uses `geo_code` and `year` fixed effects on `TOTAL` (`N = 273`). Standard errors are clustered by country (`geo_code`), capturing within-unit conditional associations.

---

## 3. Econometric Evidence (`Table 4.1`: Sectoral & Cross-National Panel Regressions, 2005–2024)

| Regressor / Diagnostic | Model (1): Mature Share `55+` (%) | Model (2): Mature & Training | Model (3): Emp. Rate `55–64` (%) | Model (4): Senior `65+` Share (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Log Sectoral Employment (Thousands)** | `-5.709***` `(1.137)` | — | — | — |
| **Older-Worker Employment Rate `55–64` (%)** | `0.284***` `(0.081)` | `0.261***` `(0.076)` | — | — |
| **Pre-Retirement Cohort Share `55–64` (%)** | — | — | — | `-0.005` `(0.015)` |
| **Adult Training Participation `55–64` (%)** | — | `-0.038` `(0.065)` | `0.060` `(0.173)` | `0.032**` `(0.012)` |
| **Mature Workforce Share `55+` (%)** | — | — | `1.074**` `(0.505)` | — |
| **Observations ($N$)** | `1907` | `1907` | `273` | `1806` |
| **$R^2$ (Total)** | `0.915` | `0.909` | `0.961` | `0.865` |
| **$R^2_{\text{Within}}$** | `0.193` | `0.128` | `0.151` | `0.029` |
| **Year FE (`year`)** | Yes | Yes | Yes | Yes |
| **Country × Sector FE (`geo_code^nace_r2`)** | Yes | Yes | — | Yes |
| **Country FE (`geo_code`)** | — | — | Yes | — |

*Notes:* Standard errors clustered by country in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Source: `04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.md`.

* **Sectoral & Senior Retention Takeaways:** Contraction in sectoral employment (`-5.709***`) and higher `55–64` employment (`0.284***`) both associate with higher `55+` workforce shares, while `55–64` training associates positively with the `65+` share (`0.032**`) in Model (4). In Model (3), `mature_workforce_share_pct` (`1.074**`) shares compositional overlap with `older_emp_rate_55_64_pct`.

---

## 4. Visual & Comparative Evidence Across the 4 Verified Workforce Figures

* **Sectoral Ageing in Italy (`fig_ch4_sectoral_mature_share_italy.png`):** Highlights `2024` `55+` shares in Education (`34.9%`, `+12.8 pp`), Public Administration & Defence (`34.0%`, `+18.7 pp`), Human Health & Social Work (`27.2%`, `+13.3 pp`), and Construction (`25.8%`, `+15.4 pp`), compared with Manufacturing (`21.9%`) and ICT (`17.9%`).
* **Cross-Country Retention, `65+` Share & Training (`fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, `fig_ch4_older_worker_training_gap.png`):** Contrasts Nordic and central European leaders—such as Sweden (`80.5%` `55–64` employment, `24.3%` `55+` share, `5.3%` `65+` share, `~31.2%` `55–64` training) and Denmark (`76.5%` employment, `24.5%` `55+` share, `5.2%` `65+` share, `~25.5%` training)—against Italy (`60.1%` `55–64` employment, `25.6%` `55+` share, `~3.3%` `65+` share, `6.8%` `55–64` training).

---

## 5. Strategic Synthesis & Bridge to Chapter 5

Chapter 4 shows that workforce ageing in Italy combines high `55+` shares in public and care sectors with lower `55–64` employment and training rates, setting up Chapter 5's examination of digital skills and healthcare staffing capacity.