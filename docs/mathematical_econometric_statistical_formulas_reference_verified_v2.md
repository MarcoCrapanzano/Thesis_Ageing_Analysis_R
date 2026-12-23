# Mathematical, Econometric & Statistical Formulas Reference (Verified v2)

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository:** `Thesis_Ageing_Analysis_R`  

---

## 1. Master Letter & Symbol Decoder

Every formula in this thesis turns raw institutional data into **shares, ratios, cohort shifts, gaps, or panel regression specifications** so we can compare Italian regions, economic sectors, and countries consistently.

### 1.1 Index Letters (Subscripts & Parentheticals)

* $i$ (*Unit / Geographic index*):
  * **Chapter 1:** 51 study nations (`unit_level = NATION`) or 21 Italian NUTS-2 regional/autonomous-province units (`unit_level = NUTS2_REGION`, `2025` latest available wave).
  * **Chapter 2:** 20 Italian NUTS-2 regions (`istat_code`).
  * **Chapters 3–6:** Country (`iso3` in Chapter 3; `geo_code` in Chapters 4–6).
* $s$ (*Sector index*): NACE Rev. 2 economic sector in **Chapter 4** (`nace_r2`, covering `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`).
* $t$ (*Time / Year index*): Calendar year (`year`).
* $a$ (*Age-bracket index*): Specific age cohort (e.g., `Y25-34`, `Y35-44`, `Y45-54` in Chapter 2; 5-year demographic age brackets in Chapter 1).
* $j$ (*Peer-country summation index*): Used in **Chapter 6** when summing over peer countries $j$ inside a benchmark set $G$.
* $k$ (*Indicator index*): Identifies each benchmark indicator evaluated in **Chapter 6**.

### 1.2 Greek Letters (Parameters, Fixed Effects & Errors)

* $\beta$ (*Beta — Slope coefficient*): Change in the dependent variable per 1-unit increase in the explanatory variable, holding other regressors and fixed effects constant.
* $\delta$ (*Delta — Alternative slope coefficient*): Distinguishes a second regression specification's slopes within the same chapter.
* $\Delta$ (*Capital Delta — Difference / Shift / Gap*): Difference between two quantities (e.g., $\Delta^{(10\text{y})}S_{i,t} = S_{i,t} - S_{i,t-10}$ or $\Delta_k^{\text{Peer}} = X_{\text{ITA},k} - \bar{X}_k^{\text{Peers}}$).
* $\alpha_i$ (*Unit Fixed Effect*): Region or country intercept (`istat_code`, `iso3`, or `geo_code`), absorbing time-invariant unobserved heterogeneity.
* $\alpha_{i,s}$ (*Country-Sector Fixed Effect*): Used in **Chapter 4** (`geo_code^nace_r2`), assigning a distinct intercept to each country-sector cell.
* $\gamma_t$ (*Year Fixed Effect*): Year-specific intercept (`year`), absorbing common shocks affecting all units simultaneously.
* $\varepsilon_{i,t}$ (*Residual / Error term*): Unexplained variation, with variance-covariance matrices clustered at the cross-sectional unit level (`~istat_code`, `~iso3`, or `~geo_code`).
* $\sum$ (*Summation operator*): Sums over all indexed terms.

### 1.3 Mathematical Operators & Symbols

* $\ln(\cdot)$: Natural logarithm.
* $Q_{0.75}$: 75th percentile (top-quartile cutoff).
* $|G|$: Set cardinality (number of countries in benchmark set $G$).
* $\in$ / $\setminus$: Set membership ("belongs to") and set difference ("excluding").

---

## 2. Chapter 1 Formulas: Demographic Structure & Late-Career (`55–64`) Cohort Metrics

**Verified Source Scripts & Outputs:**
* `05_scripts/ch1_demographics/ch1_other_demographic_study.py` (`table_ch1_demographic_significance.{csv,md}`)
* `05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py` (`table_ch1_age55_64_workforce.{csv,md}`)

### 2.1 Senior (`65+`) and Oldest-Old (`80+`) Population Shares

$$\text{Share}_{i,t}^{(65+)} = 100 \times \frac{\text{Pop}_{i,t}^{(65+)}}{\text{Pop}_{i,t}^{(\text{Total})}}, \qquad \text{Share}_{i,t}^{(80+)} = 100 \times \frac{\text{Pop}_{i,t}^{(80+)}}{\text{Pop}_{i,t}^{(\text{Total})}}$$

### 2.2 Old-Age Dependency Ratio & Potential Support Ratio

$$\text{OAD}_{i,t} = 100 \times \frac{\text{Pop}_{i,t}^{(65+)}}{\text{Pop}_{i,t}^{(15\text{–}64)}}, \qquad \text{PSR}_{i,t}^{(15\text{–}64 / 65+)} = \frac{\text{Pop}_{i,t}^{(15\text{–}64)}}{\text{Pop}_{i,t}^{(65+)}}$$

### 2.3 Late-Career (`55–64`) Total & Working-Age Cohort Shares

$$\text{Share}_{i,t}^{(55\text{–}64, \text{Tot})} = 100 \times \frac{\text{Pop}_{i,t}^{(55\text{–}59)} + \text{Pop}_{i,t}^{(60\text{–}64)}}{\text{Pop}_{i,t}^{(\text{Total})}}, \qquad \text{Share}_{i,t}^{(55\text{–}64, \text{Work})} = 100 \times \frac{\text{Pop}_{i,t}^{(55\text{–}59)} + \text{Pop}_{i,t}^{(60\text{–}64)}}{\text{Pop}_{i,t}^{(15\text{–}64)}}$$

### 2.4 Older-Age Female-to-Male Sex Ratios & 10-Year Cohort Shifts

$$\text{FM}_{i,t}^{(65+)} = \frac{\text{Pop}_{i,t,\text{Female}}^{(65+)}}{\text{Pop}_{i,t,\text{Male}}^{(65+)}}, \qquad \text{FM}_{i,t}^{(55\text{–}64)} = \frac{\text{Pop}_{i,t,\text{Female}}^{(55\text{–}64)}}{\text{Pop}_{i,t,\text{Male}}^{(55\text{–}64)}}, \qquad \Delta^{(10\text{y})}S_{i,t} = S_{i,t} - S_{i,t-10}$$

*Unavailable 10-year horizons remain `NA` without interpolation.*

---

## 3. Chapter 2 Formulas: Italy Regional Data Engineering & Panel Econometrics

**Verified Source Scripts:**
* `05_scripts/ch2_italy_regional/italy_regional_ingestion.py`
* `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`

### 3.1 Prime-Age Labor Force Reconstruction (`25–54`)

$$\text{LF}_{i,t}^{(25\text{–}54)} = \sum_{a \in \{\text{Y25-34},\, \text{Y35-44},\, \text{Y45-54}\}} \text{LF}_{i,t}^{(a)} = \text{LF}_{i,t}^{(\text{Y25-34})} + \text{LF}_{i,t}^{(\text{Y35-44})} + \text{LF}_{i,t}^{(\text{Y45-54})}$$

*Uses `.sum(axis=1, min_count=1)` so rows where all three cohorts are missing remain `NaN`.*

### 3.2 Mature Workforce Share (`55+`)

$$\text{MatureShare}_{i,t}^{(55+)} = 100 \times \frac{\text{LF}_{i,t}^{(55\text{–}64)} + \text{LF}_{i,t}^{(65+)}}{\text{LF}_{i,t}^{(15+)}}$$

*Where $\text{LF}_{i,t}^{(15+)}$ (`lf_total_15plus_ths`) sums disjoint age brackets (`15–24`, `25–54`, `55–64`, `65+`) to prevent double-counting.*

### 3.3 Workforce Replacement Ratio

$$\text{ReplacementRatio}_{i,t} = 100 \times \frac{\text{LF}_{i,t}^{(15\text{–}24)}}{\text{LF}_{i,t}^{(55\text{–}64)}}$$

### 3.4 Older-Worker Gender Employment Gap (`55–64`)

$$\text{GenderGap}_{i,t}^{(55\text{–}64)} = \text{EmpRate}_{i,t,\text{Male}}^{(55\text{–}64)} - \text{EmpRate}_{i,t,\text{Female}}^{(55\text{–}64)}$$

### 3.5 Regional Two-Way Fixed-Effects Econometrics

$$Y_{i,t} = \mathbf{X}_{i,t}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{i,t}$$

*Estimated via `fixest::feols(..., cluster = ~istat_code)` (`2002–2023`, $N = 434$ in Models 1–3, $N = 380$ in Model 4). Time-invariant macro-area main effects (`mezzogiorno_num`) are absorbed by $\alpha_i$.*

---

## 4. Chapter 3 Formulas: Cross-National Macro-Fiscal & Epidemiological Models

**Verified Source Scripts:**
* `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py`
* `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R`

### 4.1 Longevity–Healthspan Morbidity Gap & Healthy Life Share

$$\text{MorbidityGap}_{i,t} = \text{LE}_{i,t} - \text{HALE}_{i,t}, \qquad \text{HealthyLifeShare}_{i,t} = 100 \times \frac{\text{HALE}_{i,t}}{\text{LE}_{i,t}}$$

### 4.2 Real Per-Capita Output Growth & Harmonized Sovereign Debt

$$g_{i,t}^{\text{GDPpc}} = 100 \times \left( \frac{\text{GDPpc}_{i,t}^{\text{PPP}}}{\text{GDPpc}_{i,t-1}^{\text{PPP}}} - 1 \right)$$

$$\text{DebtGDP}_{i,t}^{\text{harm}} = \begin{cases} \text{DebtGDP}_{i,t}^{\text{IMF}} & \text{if } \text{DebtGDP}_{i,t}^{\text{IMF}} \text{ is observed} \\ \text{DebtGDP}_{i,t}^{\text{WB}} & \text{otherwise} \end{cases}$$

### 4.3 Output & Health Capital Two-Way Fixed-Effects Specifications (Models 1–3)

$$\ln\left(\text{GDPpc}_{i,t}^{\text{PPP}}\right) = \beta_1 \text{OldAgeDep}_{i,t} + \beta_2 \text{NCD}_{i,t}^{(30\text{–}70)} + \beta_3 \text{InfMort}_{i,t} + \beta_4 \text{SILC}_{i,t} + \beta_5 \ln\left(\text{Pop}_{i,t}\right) + \alpha_i + \gamma_t + \varepsilon_{i,t}$$

*Includes the population scale control $\ln(\text{Pop}_{i,t})$ in Models 1–3. Model 1 ($N = 1{,}032$) includes `OldAgeDep` and $\ln(\text{Pop})$; Model 2 ($N = 946$) adds `NCD` and `InfMort`; Model 3 ($N = 428$, EU-27) pairs `OldAgeDep`, `SILC`, and $\ln(\text{Pop})$.*

### 4.4 Sovereign Debt Sustainability & Mortality Interaction (Models 4–5)

$$\text{DebtGDP}_{i,t}^{\text{harm}} = \beta_1 \text{OldAgeDep}_{i,t} + \beta_2 g_{i,t}^{\text{GDPpc}} + \beta_3 \text{NCD}_{i,t}^{(30\text{–}70)} + \beta_4 \left(\text{OldAgeDep}_{i,t} \times \text{NCD}_{i,t}^{(30\text{–}70)}\right) + \alpha_i + \gamma_t + \varepsilon_{i,t}$$

*Model 4 ($N = 978$): $\hat{\beta}_1 = +2.690^{***}$, $\hat{\beta}_2 = -0.478^{*}$. Model 5 ($N = 892$): $\hat{\beta}_1 = +4.073^{***}$, $\hat{\beta}_2 = -0.681^{**}$, $\hat{\beta}_3 = +5.079^{***}$, $\hat{\beta}_4 = -0.141^{*}$.*

---

## 5. Chapter 4 Formulas: Sectoral & Cross-National Workforce Ageing

**Verified Source Scripts:**
* `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py`
* `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R`
* `03_models/ch4_workforce_ageing/02_ch4_workforce_ageing_visualizations_1.0.0.R`

### 5.1 Sectoral Mature (`55+`) & Senior (`65+`) Workforce Shares

$$\text{SectorMatureShare}_{i,s,t}^{(55+)} = 100 \times \frac{\text{Emp}_{i,s,t}^{(55\text{–}64)} + \text{Emp}_{i,s,t}^{(65+)}}{\text{Emp}_{i,s,t}^{(15\text{–}74)}}$$

$$\text{SectorSeniorShare}_{i,s,t}^{(65+)} = 100 \times \frac{\text{Emp}_{i,s,t}^{(65+)}}{\text{Emp}_{i,s,t}^{(15\text{–}74)}}$$

*Denominator is `emp_total_ths` fetched directly from Eurostat `lfsa_egan2` (`age_code = "Y15-74"`). Missing `emp_65plus_ths` values are treated as `0` via `.fillna(0)` in the `mature_workforce_share_pct` numerator.*

### 5.2 Senior (`65+`) vs. Mature (`55+`) Cohort Gap & Training Gap

$$\text{ShareGap}_{i,t}^{(55\text{–}64)} = \max\left(\text{MatureShare}_{i,t}^{(55+)} - \text{SeniorShare}_{i,t}^{(65+)},\, 0\right)$$

$$\text{TrainingGap}_{i,t} = \text{TrainRate}_{i,t}^{(25\text{–}54)} - \text{TrainRate}_{i,t}^{(55\text{–}64)}$$

*Note: Although `fig_ch4_cohort_exit_stepdown_60_64.png` carries `60_64` in its filename, the actual script plots `senior_65plus_share_pct` (`65+`) against `mature_workforce_share_pct` (`55+`) on the `TOTAL` panel (`2021–2024`).*

### 5.3 Country-Sector & Country-Year Fixed-Effects Models

$$Y_{i,s,t}^{\text{sector}} = \mathbf{X}_{i,s,t}'\boldsymbol{\beta} + \alpha_{i,s} + \gamma_t + \varepsilon_{i,s,t}, \qquad Y_{i,t}^{\text{country}} = \mathbf{Z}_{i,t}'\boldsymbol{\delta} + \alpha_i + \gamma_t + \varepsilon_{i,t}$$

*Models 1 ($N = 1{,}907$), 2 ($N = 1{,}907$), and 4 ($N = 1{,}806$) use `geo_code^nace_r2 + year` FE; Model 3 ($N = 273$, `TOTAL`) uses `geo_code + year` FE; all SEs clustered by `~geo_code`.*

---

## 6. Chapter 5 Formulas: Tech, Health Workforce & Fertility

**Verified Source Scripts:**
* `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py` *(Eurostat `isoc_sk_dskl_i21`, `hlth_rs_* / hlth_res`, `lfsi_emp_a`, `trng_lfse_01` + WDI `SH.MED.NUMW.P3`, `SH.MED.PHYS.ZS`, `SP.DYN.TFRT.IN` fallback)*
* `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R`
* `03_models/ch5_tech_health_workforce/02_ch5_tech_health_workforce_visualizations_1.0.0.R`

### 6.1 Health Workforce Density Standardization & Harmonization (per 100,000 Inhabitants)

$$\text{nurses\_per\_100k}_{i,t} = \begin{cases} \text{Eurostat}_{i,t}^{(\text{hlth\_rs\_prsns / hlth\_res})} & \text{if observed} \\ \text{SH.MED.NUMW.P3}_{i,t} \times 100 & \text{otherwise (WDI fallback)} \end{cases}$$

$$\text{doctors\_per\_100k}_{i,t} = \begin{cases} \text{Eurostat}_{i,t}^{(\text{hlth\_rs\_prsrg / hlth\_res})} & \text{if observed} \\ \text{SH.MED.PHYS.ZS}_{i,t} \times 100 & \text{otherwise (WDI fallback)} \end{cases}$$

$$\text{fertility\_rate\_tfr}_{i,t} = \begin{cases} \text{SP.DYN.TFRT.IN}_{i,t} & \text{if observed (WDI primary)} \\ \text{Eurostat}_{i,t}^{(\text{demo\_frate})} & \text{otherwise (Eurostat fallback)} \end{cases}$$

*Each harmonized column carries an explicit `*_source` provenance tag (e.g., `Eurostat:hlth_rs_prsns`, `WorldBank_WDI`, `Derived_EU27_Mean:*`, or `Derived_EU27_Mean_Mixed` for `EU27_AVG`). Focus-6 bar charts apply `common_year_slice()` for strict common-year alignment (`2020` for nurses, `2022` for physicians).*

### 6.2 Generational Digital Skills Gap (`25–54` vs. `55–74`) & DigComp 2.0 Break

$$\text{DigitalAgeGap}_{i,t} = \text{DigSkills}_{i,t}^{(25\text{–}54)} - \text{DigSkills}_{i,t}^{(55\text{–}74)}$$

*Filtered strictly on `ind_type == "Y25_54"` and `ind_type == "Y55_74"` from Eurostat `isoc_sk_dskl_i21` (`I_DSK2_BAB`, `PC_IND`). A `dig_skills_series_break` flag separates `pre_2021_legacy_break` (`year < 2021`) from `post_2021_digcomp_2_0` (`year >= 2021`). Off-survey biennial years remain `NA`.*

### 6.3 Technology, Training & Healthcare Capacity Two-Way Fixed-Effects Models

$$Y_{i,t}^{\text{Ch5}} = \mathbf{W}_{i,t}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{i,t}$$

*Estimated via `fixest::feols(..., cluster = ~geo_code)` excluding `EU27_AVG` aggregate rows:*
* **`Table 5.1` (Core):** Models (1)–(2) restrict to `dig_skills_series_break == "post_2021_digcomp_2_0"` ($N = 54$); Models (3)–(4) estimate healthcare capacity across `2010–2024` ($N = 313$).
* **`Table 5.2` (Supplementary):** `Doctors/100k` ($N = 373$) and `Fertility (TFR)` ($N = 407$) across `2010–2024`.

---

## 7. Chapter 6 Formulas: Cross-Pillar Benchmarking & Gap Synthesis

**Verified Source Scripts:**
* `05_scripts/ch6_conclusions/conclusions_synthesis.py`
* `03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R`

### 7.1 Multi-Tier Peer & Top-Quartile Structural Gap Formulas

$$\bar{X}_{k}^{\text{EU/OECD}} = \frac{1}{|G_{\text{EU/OECD}}|} \sum_{j \in G_{\text{EU/OECD}}} X_{j,k}, \qquad \bar{X}_{k}^{\text{Peers}} = \frac{1}{|G_{\text{Peers}}|} \sum_{j \in G_{\text{Peers}}} X_{j,k}$$

$$Q_{0.75,k} = \text{Quantile}_{0.75}\left(\{X_{j,k}\}_{j \in G_{\text{All}}}\right)$$

$$\Delta_{k}^{\text{Peer}} = X_{\text{ITA},k} - \bar{X}_{k}^{\text{Peers}}, \qquad \text{gap\_pp}_{k} = X_{\text{ITA},k} - \bar{X}_{k}^{\text{EU/OECD}}$$

* **Exact Set Definitions in Code (`conclusions_synthesis.py`):**
  * $G_{\text{EU/OECD}}$: Dual EU & OECD peer economies (`group_category == "EU & OECD"`).
  * $G_{\text{Peers}} = G_{\text{All}} \setminus \{\text{ITA}\}$: All non-Italy comparator countries (`geo_code != "IT"`).
  * $G_{\text{All}}$: Full synthesis sample including Italy, used to compute $Q_{0.75,k}$ (`synth[col].quantile(0.75)`).
  * `Table 6.1` exports $\Delta_k^{\text{Peer}}$ (`Italy − Peers`) and $Q_{0.75,k}$ (`Top Quartile (P75)`). Figure 6.2 plots $\text{gap\_pp}_k$ (`Italy − EU & OECD Mean`).