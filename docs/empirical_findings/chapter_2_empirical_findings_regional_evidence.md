# Chapter 2 Empirical Findings: Ageing Population in Italy — A Regional Micro-Perspective

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch2_italy_regional/ch2_italy_regional_panel.csv`, `04_outputs/ch2_italy_regional/`)  

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 2 establishes the sub-national empirical baseline for Pillar 1 (*Economic and Fiscal Dimensions*) and Pillar 2 (*Workforce and Labor-Market Dynamics*) across Italy's 20 NUTS-2 / ISTAT regions over `2002–2024` (with balanced econometric panel estimation across `2002–2023`). It examines how regional demographic ageing interacts with territorial economic structure, older-worker labor participation, adult training, and hospital capacity.

* **Demographic Acceleration & Convergence:** Every Italian region experienced rising old-age indicators between `2002` and `2024`, with Southern and Insular regions (*Mezzogiorno*) recording the largest Old-Age Index increases (e.g., Sardegna `+149`, Basilicata `+110`, Molise `+105`, Puglia `+105`) while Liguria reached the highest overall level (`277` in `2024`).
* **Asymmetric Retention Slope (`Table 2.1`, Models 1–2):** Within regions over time, higher old-age dependency is positively associated with `55–64` employment in Central and Northern regions (`1.294***`, `SE = 0.152`), while the *Mezzogiorno* interaction (`-1.034***`, `SE = 0.168`) reduces the net slope to `+0.260` (an approximate `79.9%` attenuation).
* **Replacement & Gender Gaps:** Youth labor-force entrants (`15–24`) per `100` pre-retirees (`55–64`) range from `18.1` (Molise) to `35.5` (Trentino-Alto Adige) across all 20 regions, while `55–64` female employment trails male rates sharply in Southern regions (`30.5%` in Puglia with a `+36.8 pp` gap and `30.8%` in Campania with a `+36.5 pp` gap, versus `67.3%` and a `+1.0 pp` gap in Valle d'Aosta).
* **Upskilling & Bed Capacity Differences:** Southern regions with rising mature workforce shares combine lower `25–64` adult training rates (`6.3%` in Sicilia and `7.0%` in Puglia vs. `13.6%` in Emilia-Romagna) with lower hospital bed density (`195` per `100,000` in Calabria and `255` in Campania vs. `417` in Valle d'Aosta).

---

## 2. Data Provenance & Econometric Identification Framework

Derived from ISTAT and Eurostat Regional Statistics (`demo_r_pjanind2`, `demo_r_mlifexp`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`, `nama_10r_2gdp`, `trng_lfse_04`, and `hlth_rs_bdsrg`) via `05_scripts/ch2_italy_regional/italy_regional_ingestion.py` and `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`.

* **Two-Way Fixed Effects:** All models in `Table 2.1` include region (`istat_code`) and year (`year`) fixed effects with standard errors clustered by region (`20` ISTAT/NUTS-2 units; Trentino-Alto Adige aggregated across Bolzano and Trento).
* **Scope of Inference:** Estimates capture within-region conditional associations over `2002–2023` (`N = 380` in Model 4 due to `hlth_rs_bdsrg` regional bed coverage), not structural causal effects.

---

## 3. Econometric Evidence (`Table 2.1`: Regional Panel Regressions, 2002–2023)

| Regressor / Diagnostic | Model (1): Emp. Rate `55–64` (%) | Model (2): Emp. Rate `55–64` (North/South) | Model (3): Log Regional GDP pc (PPS) | Model (4): Hospital Beds / 100k |
| :--- | :---: | :---: | :---: | :---: |
| **Old-Age Dependency Ratio** (`% 65+ / 15–64`) | `1.126***` `(0.155)` | `1.294***` `(0.152)` | `-0.001` `(0.003)` | `3.929` `(2.515)` |
| **Old-Age Dependency × Mezzogiorno** | — | `-1.034***` `(0.168)` | — | — |
| **Log Regional GDP per Capita (PPS)** | `18.841` `(13.761)` | `23.884**` `(11.258)` | — | `89.931` `(211.354)` |
| **Older-Worker Employment Rate `55–64` (%)** | — | — | `0.002` `(0.001)` | — |
| **Regional Life Expectancy at Birth (Years)** | — | — | `-0.006` `(0.009)` | — |
| **Observations ($N$)** | `434` | `434` | `434` | `380` |
| **$R^2$ (Total)** | `0.957` | `0.970` | `0.994` | `0.828` |
| **$R^2_{\text{Within}}$** | `0.527` | `0.674` | `0.050` | `0.105` |
| **Region (`istat_code`) & Year (`year`) FE** | Yes | Yes | Yes | Yes |

*Notes:* Standard errors clustered by Italian NUTS-2 region in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Source: `04_outputs/ch2_italy_regional/table_ch2_regional_regressions.md`.

* **Retention & North–South Asymmetry (Models 1 & 2):** Model (1) shows a positive within-region association between old-age dependency and `55–64` employment (`1.126***`), and Model (2) shows a stronger slope outside the *Mezzogiorno* (`1.294***`) attenuated by `-1.034***` (net slope `+0.260`) in Southern and Insular regions, with `R^2_Within` rising from `0.527` to `0.674`.
* **Regional Output & Bed Capacity (Models 3 & 4):** Within-region shifts in old-age dependency, `55–64` employment, and life expectancy show no statistically significant association with `log_reg_gdp_pc` (`R^2_Within = 0.050`), and hospital beds per `100,000` show no statistically significant within-region slope with dependency or regional GDP (`3.929` and `89.931`, `R^2_Within = 0.105`).

---

## 4. Visual & Descriptive Evidence Across the 8 Verified Regional Figures

* **Old-Age Index & Macro-Area Trajectories (`fig_ch2_italy_regional_old_age_index.png`, `fig_ch2_italy_macro_area_trajectories.png`):** Show broad ageing across all 20 regions (`2002–2024`), with rapid post-2011 increases in the *South & Islands* (surpassing `70.5%` old-age dependency by `2024`) alongside high levels in Liguria (`277` Old-Age Index in `2024`) and the North/Center.
* **Retention, Replacement & Gender Gaps (`fig_ch2_italy_regional_emp_vs_dependency.png`, `fig_ch2_italy_mature_workforce_trajectory.png`, `fig_ch2_italy_workforce_replacement_ratio.png`, `fig_ch2_italy_older_worker_gender_gap.png`):** Contrast `~67%–68%` `55–64` employment in leading Northern/Central regions (Valle d'Aosta, Toscana, Trentino-Alto Adige, Liguria) against `~48%` in Southern regions (Sicilia, Calabria, Puglia, Campania), document `55+` labor-force shares reaching `24.6%–26.0%` across macro-areas (`2002–2024`), highlight replacement ratios below `36` (`18.1` in Molise to `35.5` in Trentino-Alto Adige), and show wide `55–64` gender gaps in Puglia (`+36.8 pp`) and Campania (`+36.5 pp`).
* **Upskilling & Hospital Bed Capacity (`fig_ch2_italy_upskilling_vs_mature_workforce.png`, `fig_ch2_italy_hospital_beds_vs_ageing.png`):** Point to lower `25–64` training (`2021–2024`) in Southern regions (`6.3%` in Sicilia, `7.0%` in Puglia, `7.2%` in Campania and Calabria) versus Emilia-Romagna (`13.6%`), and lower hospital bed density (`2019–2020`) in Calabria (`195` per `100,000`) and Campania (`255`) relative to Northern/Central benchmarks (e.g., `417` in Valle d'Aosta, `364` in Emilia-Romagna).

---

## 5. Implications for Thesis Progression & Policy Design

Chapter 2 motivates Chapter 3's 43-country macro-fiscal and epidemiological analysis by showing that chronological ageing interacts with regional labor-market absorption and rigid care infrastructure. Policy priorities include supporting *Mezzogiorno* labor demand and care services (to aid senior female participation), expanding adult training where ageing and low upskilling overlap, and reinforcing regional care capacity.