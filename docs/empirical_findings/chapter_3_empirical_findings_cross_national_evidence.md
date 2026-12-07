# Chapter 3 Empirical Findings: Ageing Populations — Regional and Global Macro-Fiscal & Epidemiological Perspectives

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv`, `04_outputs/ch3_eu_oecd/`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 3 scales the analysis across **43 EU-27 and OECD-38 economies over `2000–2023`** (within a `2000–2024` ingestion pipeline) under Pillar 1 (*Economic, Fiscal, and Epidemiological Dimensions*), examining how old-age dependency and population health indicators relate to real GDP per capita (`PPP`) and sovereign debt (`% of GDP`).

* **Objective Health Capital vs. Chronological Dependency (`Table 3.1`, Models 1–3):** With country and year fixed effects, old-age dependency has no statistically significant direct slope on `log_gdp_pc` (`-0.010` in Model 1; `0.001` in Model 2), while adding premature `30–70` NCD mortality (`-0.029**`, `SE = 0.014`) and infant mortality (`-0.035***`, `SE = 0.006`) raises `R^2_Within` from `0.123` to `0.383`. Subjective EU-SILC chronic morbidity in the EU-27 subsample (`N = 428`) is statistically null (`0.001`, `R^2_Within = 0.037`).
* **Sovereign Debt & Growth Buffers (`Table 3.1`, Models 4–5):** Higher old-age dependency associates with higher Debt-to-GDP (`2.690***`, `SE = 0.909` in Model 4; `4.073***`, `SE = 1.032` in Model 5), while real GDP per capita growth is negatively associated with Debt-to-GDP (`-0.478*` in Model 4; `-0.681**` in Model 5), and the dependency × premature NCD interaction is `-0.141*` (`SE = 0.075`).
* **Italy's Longevity vs. Debt Profile:** Across `2020–2023` data, Italy ranks 6th among the 43 economies in life expectancy (`~83.4` years) with `HALE` around `71.2` years (`85.4%` of life expectancy, a `+12.2`-year gap) and `~9.1%` `30–70` NCD mortality (`2020–2021`), alongside `~38.0%` old-age dependency (`2023`) and `~134%–135%` Debt-to-GDP (`2023`).

---

## 2. Data Provenance & Econometric Identification Framework

Generated via `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py` and estimated via `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R` and `03_models/ch3_eu_oecd/03_ch3_eu_oecd_visualizations_1.0.0.R`.

* **Harmonized Debt & Two-Way Fixed Effects:** Combines IMF WEO (`GGXWDG_NGDP`) and World Bank (`GC.DOD.TOTL.GD.ZS`) debt series with country (`iso3`) and year (`year`) fixed effects and country-clustered standard errors (`43` economies).
* **Scope of Inference:** Estimates reflect within-country conditional associations over `2000–2023`, not structural causal effects. In Model (5), constitutive terms apply at zero on the interacted variable; marginal effects should be evaluated across observed sample values rather than extrapolated to zero.

---

## 3. Econometric Evidence (`Table 3.1`: EU-27 & OECD Panel Regressions, 2000–2023)

| Regressor / Diagnostic | Model (1): Log GDP pc (All) | Model (2): Log GDP pc + Health | Model (3): Log GDP pc (EU Health) | Model (4): Debt/GDP (All) | Model (5): Debt/GDP Interaction |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Old-Age Dependency Ratio** (`% 65+ / 15–64`) | `-0.010` `(0.008)` | `0.001` `(0.007)` | `0.005` `(0.012)` | `2.690***` `(0.909)` | `4.073***` `(1.032)` |
| **Log Total Population** | `-0.724**` `(0.286)` | `-0.355` `(0.283)` | `-0.298` `(0.488)` | — | — |
| **Premature NCD Mortality `30–70` (%)** | — | `-0.029**` `(0.014)` | — | — | `5.079***` `(1.844)` |
| **Infant Mortality Rate** (`per 1,000 births`) | — | `-0.035***` `(0.006)` | — | — | — |
| **Self-Reported Morbidity, EU-SILC (%)** | — | — | `0.001` `(0.004)` | — | — |
| **Real GDP per Capita Growth (%)** | — | — | — | `-0.478*` `(0.255)` | `-0.681**` `(0.257)` |
| **Old-Age Dependency × Premature NCD** | — | — | — | — | `-0.141*` `(0.075)` |
| **Observations ($N$)** | `1032` | `946` | `428` | `978` | `892` |
| **$R^2$ (Total)** | `0.962` | `0.976` | `0.961` | `0.891` | `0.897` |
| **$R^2_{\text{Within}}$** | `0.123` | `0.383` | `0.037` | `0.084` | `0.126` |
| **Country (`iso3`) & Year (`year`) FE** | Yes | Yes | Yes | Yes | Yes |

*Notes:* Standard errors clustered by country (`ISO3`) in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Source: `04_outputs/ch3_eu_oecd/table_ch3_panel_regressions.md`.

* **Output & Health Capital (Models 1–3):** Adding premature NCD mortality (`-0.029**`) and infant mortality (`-0.035***`) in Model (2) increases `R^2_Within` to `0.383`, whereas EU-SILC subjective morbidity in Model (3) is statistically null (`0.001`).
* **Sovereign Debt (Models 4–5):** Old-age dependency (`2.690***` and `4.073***`) and premature NCD mortality (`5.079***`) associate with higher Debt-to-GDP, while real GDP per capita growth (`-0.478*` and `-0.681**`) associates with lower Debt-to-GDP.

---

## 4. Visual & Comparative Evidence Across the 5 Verified Cross-National Figures

* **Dependency & Debt Trajectories (`fig_ch3_old_age_dependency_trajectory.png`, `fig_ch3_sovereign_debt_trajectory.png`):** Track Italy's `2000–2023` rise in old-age dependency (`~27.0%` to `~38.0%`, trailing Japan's `~50.3%` and ahead of Germany's `~36.1%`, France's `~35.6%`, EU-27's `~32.0%`, and the US's `~26.9%`) and Debt-to-GDP (`~134%–135%` in `2023` after a `~155%` peak in `2020`, above the US at `~121%`, France at `~110%`, EU-27 at `~64%`, and Germany at `~62%`).
* **Cross-Country Quadrants & Healthspan (`fig_ch3_dependency_vs_debt.png`, `fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png`):** Situate Italy right at the major-economy median total dependency (`57.4%`) and well above the median debt burden (`87.1%` of GDP), confirm Italy's `~83.4`-year `LE` and `~71.2`-year `HALE` (`85.4%` share, `+12.2`-year gap), and contrast Italy's `~9.1%` `30–70` NCD mortality against higher premature mortality and lower healthy shares in the United States (`~13.7%` NCD mortality, `~82.5%` HALE share) and Poland (`~17.0%` NCD mortality).

---

## 5. Strategic Synthesis & Bridge to Chapter 4

Chapter 3 shows that Italy's challenge centers on pairing strong healthy longevity (`85.4%` `HALE` share) with high old-age dependency (`~38.0%`) and high public debt (`~134%–135%` of GDP), making labor-market participation and growth buffers essential as the thesis moves into Chapter 4's workforce analysis.