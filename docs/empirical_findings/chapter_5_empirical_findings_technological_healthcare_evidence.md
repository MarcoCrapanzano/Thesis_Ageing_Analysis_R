# Chapter 5 Empirical Findings: Economic and Technological Innovations for Ageing Systems — Digital Readiness & Healthcare Capacity

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`, `04_outputs/ch5_tech_health_workforce/`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 5 operationalizes Pillar 3 (*Economic and Technological Innovations for Ageing Systems*) by testing how technological readiness—measured through basic-or-above digital competencies across age cohorts—and healthcare system infrastructure (`practicing nurses` and `hospital beds` per $100{,}000$ inhabitants) relate to labor-supply and care-delivery pressures across **Italy, EU-27/EEA, and OECD comparators over 2010–2024**. It draws on Eurostat Digital Society (`isoc_sk_dskl_i21`), Health Care Resources (`hlth_rs_prsns`, `hlth_rs_bdsrg`), Labour Force Survey (`lfsi_emp_a`), and Adult Learning (`trng_lfse_01`) series.

### Core Empirical Takeaways

* **Older-Adult Digital Skills Deficit in Italy (`fig_ch5_older_worker_digital_skills.png`):** Across 17 European and OECD benchmark economies (`2021–2023`), $30.1\%$ of Italian adults aged `55–74` report basic or above-basic digital skills—ranking 14th out of 17 peers (ahead of Portugal at $28.2\%$, Greece at $24.2\%$, and Poland at $18.4\%$) and trailing leaders such as the Netherlands ($72.2\%$), Norway ($68.4\%$), Switzerland ($65.0\%$), Finland ($62.2\%$), Denmark ($55.4\%$), and Sweden ($51.1\%$).
* **Society-Wide Digital Baseline Deficit (`fig_ch5_digital_skills_age_gap.png`):** Filtering `isoc_sk_dskl_i21` by `ind_type` (`Y55_74` vs. `Y25_54`) shows Italy's age gap ($+23.7\text{ pp}$, comparing $53.8\%$ for ages `25–54` against $30.1\%$ for ages `55–74`) is close to Sweden's ($+23.7\text{ pp}$) and Austria's ($+23.2\text{ pp}$), and smaller than in Greece ($+40.4\text{ pp}$), Portugal ($+39.6\text{ pp}$), Poland ($+38.3\text{ pp}$), Ireland ($+38.2\text{ pp}$), or Czechia ($+37.6\text{ pp}$). Italy's low older-adult score reflects low digital proficiency across both prime-age ($53.8\%$, lowest among the 17 peers) and older cohorts rather than an isolated late-life cliff.
* **Cross-National Coupling with Late-Career Employment (`fig_ch5_older_workforce_vs_digital_skills.png`):** Countries with higher `55–74` digital skills generally also sustain higher `55–64` employment rates (Netherlands, Norway, Switzerland, Finland, Denmark, Sweden), whereas Italy ($30.1\%$ digital skills, $60.1\%$ employment), Greece ($24.2\%$, $59.5\%$), and Poland ($18.4\%$, $59.6\%$) sit in a lower-digital, lower-retention group, and Germany ($39.5\%$, $75.9\%$) and Czechia ($42.1\%$, $77.8\%$) pair high retention with lower digital readiness.
* **Biennial Survey Cadence & Healthcare Capacity (`Table 5.1`, Models 1–4):** Because `isoc_sk_dskl_i21` is collected biennially (`2021` and `2023`), the two-way fixed-effects digital-skills regressions estimate on $N = 34$ country-year observations without interpolating missing off-survey years ($R^2 = 0.984\text{–}0.995$; $R^2_{\text{Within}} = 0.019$ in Model 1 and $0.290$ in Model 2). Longer healthcare resource series ($N = 181$, `2010–2021`) show low within-country variation ($R^2_{\text{Within}} = 0.010$ and $0.005$) and highlight Italy's low practicing nurse density ($481$ per $100{,}000$ inhabitants vs. $1{,}017$ in Ireland, $1{,}311$ in Belgium, and $1{,}822$ in Norway).

---

## 2. Data Provenance & Econometric Identification Framework

All figures and regressions in Chapter 5 are generated via `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`, `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R`, and `02_ch5_tech_health_workforce_visualizations_1.0.0.R`.

* **Cohort Filtering & Missing-Value Discipline:** `dig_skills_55_74_pct` and `dig_skills_25_54_pct` are filtered explicitly on `ind_type == "Y55_74"` and `"Y25_54"` (`indic_is = I_DSK2_BAB`, `unit = PC_IND`), while off-survey years (`2022`, `2024`) remain `NA`.
* **Health Workforce Harmonization (`hlth_rs_prsns`):** Practicing nurse headcounts (`2010–2021`) are restricted to standardized `PRACT` series (`Norway`, `Belgium`, `Ireland`, `Italy`, `Austria`), and Figure 5.3 is saved as `fig_ch5_practicing_nurses_per_100k.png` (renamed from the legacy `fig_ch5_practicing_physicians_per_100k.png` path).
* **Two-Way Fixed Effects & Scope of Inference:** All four models in `Table 5.1` include country (`geo_code`) and year (`year`) fixed effects with country-clustered standard errors, capturing within-country conditional associations rather than structural causality.

---

## 3. Econometric Evidence (`Table 5.1`: Digital Skills, Workforce & Healthcare Capacity, 2010–2024)

| Regressor / Diagnostic | Model (1): Dig. Skills `55–74` (%) | Model (2): Emp. Rate `55–64` (%) | Model (3): Nurses / 100k | Model (4): Beds / 100k |
| :--- | :---: | :---: | :---: | :---: |
| **Older-Worker Employment Rate `55–64` (%)** | `-0.354` `(0.695)` | — | `-3.359` `(4.248)` | `1.027` `(1.501)` |
| **Older-Adult Digital Skills `55–74` (%)** | — | `-0.033` `(0.066)` | — | — |
| **Adult Training Participation `55–64` (%)** | `0.029` `(0.301)` | `-0.289***` `(0.083)` | — | — |
| **Practicing Nurses per 100,000 Inhabitants** | — | — | — | `0.011` `(0.035)` |
| **Hospital Beds per 100,000 Inhabitants** | — | — | `0.055` `(0.159)` | — |
| **Observations ($N$)** | `34` | `34` | `181` | `181` |
| **$R^2$ (Total)** | `0.984` | `0.995` | `0.974` | `0.973` |
| **$R^2_{\text{Within}}$** | `0.019` | `0.290` | `0.010` | `0.005` |
| **Country (`geo_code`) & Year (`year`) FE** | Yes | Yes | Yes | Yes |

*Notes:* Standard errors clustered by country in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Effective estimation sample is $N = 34$ for biennial `2021–2023` digital-skills waves and $N = 181$ for healthcare capacity series within the `2010–2024` window. Source: `04_outputs/ch5_tech_health_workforce/table_ch5_tech_health_regressions.md`.

### Analytical Interpretation of Econometric Results

* **Digital Competencies Across Two Biennial Waves (Models 1 & 2):** In Model (1) ($N = 34$, $R^2_{\text{Within}} = 0.019$), neither `55–64` employment (`-0.354`, $SE = 0.695$) nor contemporaneous `55–64` training (`0.029`, $SE = 0.301$) has a statistically significant within-country association with `55–74` digital skills across the `2021–2023` waves. In Model (2) ($N = 34$, $R^2_{\text{Within}} = 0.290$), `55–64` training is negatively associated with `55–64` employment (`-0.289***`, $SE = 0.083$) across those two waves, while `55–74` digital skills are statistically null (`-0.033`, $SE = 0.066$).
* **Healthcare Workforce & Bed Capacity (Models 3 & 4):** Across the `2010–2021` health-capacity sample ($N = 181$), within-country variation in practicing nurse density ($R^2_{\text{Within}} = 0.010$) and hospital bed density ($R^2_{\text{Within}} = 0.005$) shows no statistically significant short-run association with `55–64` employment or cross-input terms, reflecting slow-moving institutional capacity.

---

## 4. Visual & Comparative Evidence Across the 4 Figures

* **Older-Adult Digital Skills (`fig_ch5_older_worker_digital_skills.png`):** Separates high-scoring countries (`> 50%` in Netherlands, Norway, Switzerland, Finland, Denmark, Sweden) from middle-tier peers (`39%–49%`) and lower-scoring countries (`30.1%` in Italy, $28.2\%$ in Portugal, $24.2\%$ in Greece, $18.4\%$ in Poland).
* **Generational Digital Skills Gap (`fig_ch5_digital_skills_age_gap.png`):** Contrasts countries with narrow gaps and high baselines (Netherlands $+14.8\text{ pp}$, Switzerland $+17.4\text{ pp}$, Norway $+18.2\text{ pp}$), steep gaps (Greece $+40.4\text{ pp}$, Portugal $+39.6\text{ pp}$, Poland $+38.3\text{ pp}$, Ireland $+38.2\text{ pp}$, Czechia $+37.6\text{ pp}$), and Italy ($+23.7\text{ pp}$, from $53.8\%$ at ages `25–54` to $30.1\%$ at ages `55–74`).
* **Retention vs. Digital Skills (`fig_ch5_older_workforce_vs_digital_skills.png`):** Illustrates the cross-country grouping across high-digital/high-retention economies, lower-digital/lower-retention economies (Italy, Greece, Poland), and higher-retention/lower-digital economies (Germany, Czechia, Portugal).
* **Practicing Nurse Density (`fig_ch5_practicing_nurses_per_100k.png`):** Shows Italy at $481$ practicing nurses per $100{,}000$ inhabitants compared with Ireland ($1{,}017$), Belgium ($1{,}311$), and Norway ($1{,}822$), alongside Chapter 4's finding that $27.2\%$ of Italy's Health & Social Work workforce is aged `55+`.

---

## 5. Bridge to Chapter 6

Chapter 5 indicates that digital tools and care technology interact with baseline human capital and clinical staffing: in Italy, lower digital skills across `55–74` ($30.1\%$) and `25–54` ($53.8\%$) cohorts and lower nurse density ($481$ per $100{,}000$) point to complementary workforce and training needs examined in Chapter 6 alongside Draghi (2024).
```[cite: 47, 48, 49, 50, 51, 52]

