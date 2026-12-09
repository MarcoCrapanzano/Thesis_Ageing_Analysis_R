# Mathematical, Econometric & Statistical Formulas Reference

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository:** `Thesis_Ageing_Analysis_R`  

---

## 1. Master Letter & Symbol Decoder

Every formula in this thesis turns raw institutional data into **shares, ratios, cohort shifts, gaps, or panel regression specifications** so we can compare Italian regions, economic sectors, and countries consistently[cite: 21, 22, 23, 24, 27, 31]. Below is the complete letter-by-letter key to the mathematical notation used in this document:

### 1.1 Index Letters (Subscripts & Parentheticals — "Which Row or Cohort in the Panel?")

* $i$ (*Unit / Geographic index*): Identifies a specific geographic unit:
  * In **Chapter 1**, $i$ indexes each of the **51 study nations** (`unit_level = NATION`) or **21 Italian NUTS-2 regional/autonomous-province units** (`unit_level = NUTS2_REGION`, `2025` latest available wave)[cite: 21, 22, 24].
  * In **Chapter 2**, $i$ is one of Italy's $20$ NUTS-2 regions (`istat_code`)[cite: 27, 31].
  * In **Chapters 3–6**, $i$ is a specific country (`iso3` in Chapter 3; `geo_code` in Chapters 4–6)[cite: 27, 31].
* $s$ (*Sector index*): Identifies a NACE Rev. 2 economic sector in **Chapter 4** (`nace_r2`, covering `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`)[cite: 27, 31].
* $t$ (*Time / Year index*): Identifies a calendar year (`year`). Writing $X_{i,t}$ means *"the value of variable* $X$ *in unit* $i$ *during year* $t$*."*[cite: 31]
* $a$ (*Age-bracket index*): Identifies a specific age cohort (such as `Y25-34`, `Y35-44`, and `Y45-54` in Chapter 2, or 5-year demographic age brackets in Chapter 1)[cite: 21, 22, 31].
* $j$ (*Peer-country summation index*): Used in **Chapter 6** when summing over individual peer countries $j$ inside a benchmark group $G$ to compute group averages[cite: 27, 31].
* $k$ (*Indicator index*): Identifies each benchmark indicator evaluated in **Chapter 6**[cite: 27, 31].

### 1.2 Greek Letters (Parameters, Fixed Effects & Errors)

* $\beta$ (*Beta — Slope coefficient*): Measures how much the dependent variable changes when an explanatory variable increases by $1$ unit, holding all other regressors and fixed effects constant[cite: 31]. Numbered subscripts ($\beta_1, \beta_2, \beta_3, \beta_4$) distinguish the first, second, third, and fourth explanatory terms in a specification[cite: 31].
* $\delta$ (*Delta — Alternative slope coefficient*): Used when writing a second regression specification in the same chapter so its slope parameters ($\delta_1, \delta_2, \dots$) remain distinct from the first specification's slopes ($\beta_1, \beta_2, \dots$)[cite: 31].
* $\Delta$ (*Capital Delta — Difference / Shift / Gap*): Denotes a **difference between two quantities**, such as a 10-year cohort shift ($\Delta^{(10\text{y})}_t = X_{i,t} - X_{i,t-10}$) or a benchmark gap ($\Delta_k^{\text{Peer}} = X_{\text{ITA},k} - \bar{X}_k^{\text{All}}$)[cite: 21, 22, 31].
* $\alpha_i$ (*Alpha — Unit Fixed Effect*): A unit-specific baseline intercept estimated for each region or country $i$ (`istat_code`, `iso3`, or `geo_code`), absorbing time-invariant unobserved heterogeneity[cite: 31].
* $\alpha_{i,s}$ (*Alpha with two subscripts — Country-Sector Fixed Effect*): Used in **Chapter 4** (`geo_code^nace_r2`), assigning a distinct baseline intercept to each country-sector cell[cite: 27, 31].
* $\gamma_t$ (*Gamma — Year Fixed Effect*): A year-specific intercept estimated for each year $t$ (`year`), absorbing common shocks affecting all units simultaneously[cite: 31].
* $\varepsilon_{i,t}$ (*Epsilon — Residual / Error term*): Unexplained variation in unit $i$ and year $t$, with variance-covariance matrices clustered at the cross-sectional unit level (`~istat_code`, `~iso3`, or `~geo_code`)[cite: 31].
* $\sum$ (*Capital Sigma — Summation operator*): Instructs you to add together all terms indexed underneath[cite: 31].

### 1.3 Mathematical Operators & Symbols

* $\ln(\cdot)$ (*Natural logarithm*): Transforms positive level variables (such as GDP per capita) into log-levels so small slope coefficients approximate relative proportional changes[cite: 31].
* $Q_{0.75}$ (*75th Percentile / Top-Quartile cutoff*): The value separating the top $25\%$ of observations from the lower $75\%$[cite: 31].
* $|G|$ (*Set cardinality — Group size*): Counts the number of countries in benchmark set $G$[cite: 31].
* $\in$ (*Element-of symbol*): Means *"belongs to"* (e.g., $j \in G$ means *"for every country* $j$ *in group* $G$*"*)[cite: 31].

---

## 2. Chapter 1 Formulas: Demographic Structure & Late-Career (`55–64`) Cohort Metrics

**Verified Source Scripts & Outputs:**
* `05_scripts/ch1_demographics/ch1_other_demographic_study.py` (`table_ch1_demographic_significance.csv`/`.md`, `fig_ch1_ageing_pace_vs_level.png` to `fig_ch1_sex_ratio_65plus_vs_share_65plus.png`)[cite: 22, 24]
* `05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py` (`table_ch1_age55_64_workforce.csv`/`.md`, `fig_ch1_55_64_*`)[cite: 21, 23]

### 2.1 Senior (`65+`) and Oldest-Old (`80+`) Population Shares

$$
\text{Share}_{i,t}^{(65+)} = 100 \times \frac{\text{Pop}_{i,t}^{(65+)}}{\text{Pop}_{i,t}^{(\text{Total})}}, \qquad \text{Share}_{i,t}^{(80+)} = 100 \times \frac{\text{Pop}_{i,t}^{(80+)}}{\text{Pop}_{i,t}^{(\text{Total})}}
$$

* **Real Case Use in Code:** Computes `share_65plus_pct` and `share_80plus_pct` (`2025` wave) across **51 study nations** and **21 Italian NUTS-2 regional/autonomous-province units** in `ch1_other_demographic_study.py`[cite: 22, 24].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{Pop}_{i,t}^{(65+)}$, $\text{Pop}_{i,t}^{(80+)}$, $\text{Pop}_{i,t}^{(\text{Total})}$: Population aged $65$ and over, aged $80$ and over, and total resident population in unit $i$, year $t$.

### 2.2 Old-Age Dependency Ratio & Potential Support Ratio

$$
\text{OAD}_{i,t} = 100 \times \frac{\text{Pop}_{i,t}^{(65+)}}{\text{Pop}_{i,t}^{(15\text{–}64)}}, \qquad \text{PSR}_{i,t}^{(15\text{–}64 / 65+)} = \frac{\text{Pop}_{i,t}^{(15\text{–}64)}}{\text{Pop}_{i,t}^{(65+)}}
$$

* **Real Case Use in Code:** Computes `old_age_dependency_ratio` and `potential_support_ratio_15_64_per_65plus` in `ch1_other_demographic_study.py`[cite: 22, 24].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{OAD}_{i,t}$: Old-age dependency ratio, measuring persons aged $65+$ per $100$ working-age persons aged $15\text{–}64$.
  * $\text{PSR}_{i,t}^{(15\text{–}64 / 65+)}$: Potential support ratio, measuring working-age persons ($15\text{–}64$) per person aged $65+$.

### 2.3 Late-Career (`55–64`) Total & Working-Age Cohort Shares

$$
\text{Share}_{i,t}^{(55\text{–}64, \text{Tot})} = 100 \times \frac{\text{Pop}_{i,t}^{(55\text{–}59)} + \text{Pop}_{i,t}^{(60\text{–}64)}}{\text{Pop}_{i,t}^{(\text{Total})}}, \qquad \text{Share}_{i,t}^{(55\text{–}64, \text{Work})} = 100 \times \frac{\text{Pop}_{i,t}^{(55\text{–}59)} + \text{Pop}_{i,t}^{(60\text{–}64)}}{\text{Pop}_{i,t}^{(15\text{–}64)}}
$$

* **Real Case Use in Code:** Computes `share_55_64_total_pct` and `share_55_64_working_pct` in `ch1_age55_64_workforce_study.py` across all 72 study units (`51` nations + `21` Italian NUTS-2 units, `2025` wave)[cite: 21, 23].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{Pop}_{i,t}^{(55\text{–}59)} + \text{Pop}_{i,t}^{(60\text{–}64)}$: Combined `55–64` late-career population (`Y55-59 + Y60-64`).
  * $\text{Share}_{i,t}^{(55\text{–}64, \text{Tot})}$: Share ($\%$) of total population in the `55–64` bracket.
  * $\text{Share}_{i,t}^{(55\text{–}64, \text{Work})}$: Share ($\%$) of the `15–64` working-age population in the `55–64` bracket.

### 2.4 Older-Age Female-to-Male Sex Ratios & 10-Year Cohort Shifts

$$
\text{FM}_{i,t}^{(65+)} = \frac{\text{Pop}_{i,t,\text{Female}}^{(65+)}}{\text{Pop}_{i,t,\text{Male}}^{(65+)}}, \qquad \text{FM}_{i,t}^{(55\text{–}64)} = \frac{\text{Pop}_{i,t,\text{Female}}^{(55\text{–}64)}}{\text{Pop}_{i,t,\text{Male}}^{(55\text{–}64)}}, \qquad \Delta^{(10\text{y})}S_{i,t} = S_{i,t} - S_{i,t-10}
$$

* **Real Case Use in Code:** Computes `female_to_male_ratio_65plus`, `female_to_male_ratio_55_64`, `delta_share_65plus_10y_pp`, `delta_share_55_64_10y_pp`, and `delta_share_55_64_working_10y_pp` (`2025` minus `2015` when the 10-year horizon is available; `NA` otherwise without interpolation)[cite: 21, 22].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{FM}_{i,t}^{(65+)}$, $\text{FM}_{i,t}^{(55\text{–}64)}$: Female-to-male sex ratios for ages $65+$ and $55\text{–}64$.
  * $\Delta^{(10\text{y})}S_{i,t}$: Ten-year percentage-point change ($\text{pp}$) in share metric $S_{i,t}$ between $t-10$ and $t$.

---

## 3. Chapter 2 Formulas: Italy Regional Data Engineering & Panel Econometrics

**Verified Source Scripts:**
* `05_scripts/ch2_italy_regional/italy_regional_ingestion.py`[cite: 31]
* `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R`[cite: 31]

### 3.1 Prime-Age Labor Force Reconstruction ($25\text{–}54$)

$$
\text{LF}_{i,t}^{(25\text{–}54)} = \sum_{a \in \{\text{Y25-34},\, \text{Y35-44},\, \text{Y45-54}\}} \text{LF}_{i,t}^{(a)} = \text{LF}_{i,t}^{(\text{Y25-34})} + \text{LF}_{i,t}^{(\text{Y35-44})} + \text{LF}_{i,t}^{(\text{Y45-54})}
$$

* **Real Case Use in Code:** Implemented in `italy_regional_ingestion.py` to build `lf_25_54_ths` across Italy's 20 NUTS-2 regions (`2002–2024` panel; `2002–2023` econometric sample) from Eurostat `lfst_r_lfp2act`, which omits a combined `Y25-54` aggregate at NUTS-2 level[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{LF}$: Regional labor force headcount in thousands (`ths`).
  * $i$: Italian NUTS-2 region (`istat_code`).
  * $t$: Calendar year (`year`).
  * $a$: Eurostat age-group code (`Y25-34`, `Y35-44`, `Y45-54`).
  * **Implementation Detail:** Uses `.sum(axis=1, min_count=1)` so rows where all three cohorts are missing remain `NaN` rather than converting to `0`[cite: 31].

### 3.2 Mature Workforce Share ($55+$)

$$
\text{MatureShare}_{i,t}^{(55+)} = 100 \times \frac{\text{LF}_{i,t}^{(55\text{–}64)} + \text{LF}_{i,t}^{(65+)}}{\text{LF}_{i,t}^{(15+)}}
$$

* **Real Case Use in Code:** Computes `mature_workforce_share_55plus_pct` in `italy_regional_ingestion.py`, plotted in `fig_ch2_italy_mature_workforce_trajectory.png` and `fig_ch2_italy_upskilling_vs_mature_workforce.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{MatureShare}_{i,t}^{(55+)}$: Share ($\%$) of region $i$'s total labor force aged $55$ and over in year $t$.
  * $100$: Multiplier converting the proportion into percentage units.
  * $\text{LF}_{i,t}^{(55\text{–}64)}$: Regional labor force aged $55\text{–}64$ (`lf_55_64_ths`, thousands).
  * $\text{LF}_{i,t}^{(65+)}$: Regional labor force aged $65+$ (`lf_65plus_ths`, thousands).
  * $\text{LF}_{i,t}^{(15+)}$: Total regional labor force aged $15+$ (`lf_total_15plus_ths`, Eurostat `Y_GE15`, thousands).

### 3.3 Workforce Replacement Ratio

$$
\text{ReplacementRatio}_{i,t} = 100 \times \frac{\text{LF}_{i,t}^{(15\text{–}24)}}{\text{LF}_{i,t}^{(55\text{–}64)}}
$$

* **Real Case Use in Code:** Computes `workforce_replacement_ratio` in `italy_regional_ingestion.py` and plots regional trends in `fig_ch2_italy_workforce_replacement_ratio.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{ReplacementRatio}_{i,t}$: Number of young labor-force participants (`15–24`) per $100$ older labor-force participants (`55–64`) in region $i$, year $t$.
  * $\text{LF}_{i,t}^{(15\text{–}24)}$: Young labor force aged $15\text{–}24$ (`lf_15_24_ths`, thousands).
  * $\text{LF}_{i,t}^{(55\text{–}64)}$: Pre-retirement labor force aged $55\text{–}64$ (`lf_55_64_ths`, thousands).

### 3.4 Older-Worker Gender Employment Gap ($55\text{–}64$)

$$
\text{GenderGap}_{i,t}^{(55\text{–}64)} = \text{EmpRate}_{i,t,\text{Male}}^{(55\text{–}64)} - \text{EmpRate}_{i,t,\text{Female}}^{(55\text{–}64)}
$$

* **Real Case Use in Code:** Computes `older_worker_gender_gap_pct` in `italy_regional_ingestion.py` and maps regional convergence in `fig_ch2_italy_older_worker_gender_gap.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{GenderGap}_{i,t}^{(55\text{–}64)}$: Male-minus-female difference in $55\text{–}64$ employment rates (percentage points) in region $i$, year $t$.
  * $\text{EmpRate}_{i,t,\text{Male}}^{(55\text{–}64)}$, $\text{EmpRate}_{i,t,\text{Female}}^{(55\text{–}64)}$: Male and female employment rates ($\%$) for age group $55\text{–}64$ in region $i$, year $t$.

### 3.5 Regional Two-Way Fixed-Effects Econometrics

$$
Y_{i,t} = \mathbf{X}_{i,t}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{i,t}
$$

* **Real Case Use in Code:** Estimated in `03_models/ch2_italy_regional/01_ch2_italy_regional_econometrics_1.0.0.R` via `fixest::feols(..., cluster = ~istat_code)` (`2002–2023`, $N = 434$ in Models 1–3 and $N = 380$ in Model 4) and exported to `table_ch2_regional_regressions.md` and `.tex`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $Y_{i,t}$: Regional outcome variable in region $i$, year $t$ (such as older-worker `55–64` employment rate).
  * $\mathbf{X}_{i,t}'\boldsymbol{\beta}$: Vector of time-varying regional regressors and interaction terms (including old-age dependency, Mezzogiorno interaction terms, regional GDP per capita in PPS, and hospital beds per $100{,}000$ inhabitants) multiplied by their slope vector $\boldsymbol{\beta}$. Time-invariant macro-area main effects (`mezzogiorno_num`) are absorbed by $\alpha_i$.
  * $\alpha_i$: Region fixed effect (`istat_code`).
  * $\gamma_t$: Year fixed effect (`year`).
  * $\varepsilon_{i,t}$: Residual error term with standard errors clustered by `istat_code`.

---

## 4. Chapter 3 Formulas: Cross-National Macro-Fiscal & Epidemiological Models

**Verified Source Scripts:**
* `05_scripts/ch3_eu_oecd/eu_oecd_macro_ingestion.py`[cite: 31]
* `03_models/ch3_eu_oecd/02_ch3_eu_oecd_panel_econometrics_1.0.3.R`[cite: 31]

### 4.1 Longevity–Healthspan Morbidity Gap & Healthy Life Share

$$
\text{MorbidityGap}_{i,t} = \text{LE}_{i,t} - \text{HALE}_{i,t}
$$

$$
\text{HealthyLifeShare}_{i,t} = 100 \times \frac{\text{HALE}_{i,t}}{\text{LE}_{i,t}}
$$

* **Real Case Use in Code:** Computed in `eu_oecd_macro_ingestion.py` across 43 EU-27 and OECD economies (`2000–2024` ingestion / `2000–2023` econometric panel, $32$ variables) and plotted in `fig_ch3_le_vs_hale_gap.png` and `fig_ch3_ncd_vs_healthy_share.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $i$: Country (`iso3`).
  * $t$: Calendar year (`year`).
  * $\text{LE}_{i,t}$: Life expectancy at birth in years (`SP.DYN.LE00.IN`, World Bank WDI).
  * $\text{HALE}_{i,t}$: Healthy Life Expectancy at birth in years (`WHOSIS_000002`, WHO GHO).
  * $\text{MorbidityGap}_{i,t}$: Difference in years between total life expectancy and healthy life expectancy.
  * $\text{HealthyLifeShare}_{i,t}$: Percentage ($\%$) of total life expectancy lived in good health.

### 4.2 Real Per-Capita Output Growth & Harmonized Sovereign Debt

$$
g_{i,t}^{\text{GDPpc}} = 100 \times \left( \frac{\text{GDPpc}_{i,t}^{\text{PPP}}}{\text{GDPpc}_{i,t-1}^{\text{PPP}}} - 1 \right)
$$

$$
\text{DebtGDP}_{i,t}^{\text{harm}} = \begin{cases} \text{DebtGDP}_{i,t}^{\text{IMF}} & \text{if } \text{DebtGDP}_{i,t}^{\text{IMF}} \text{ is observed} \\ \text{DebtGDP}_{i,t}^{\text{WB}} & \text{otherwise} \end{cases}
$$

* **Real Case Use in Code:** Computes `gdp_pc_growth_pct` and `debt_to_gdp_harmonized` (recording source selection in `debt_source_provenance`) in `eu_oecd_macro_ingestion.py`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $g_{i,t}^{\text{GDPpc}}$: Annual real per-capita GDP growth rate ($\%$) in country $i$, year $t$.
  * $\text{GDPpc}_{i,t}^{\text{PPP}}$: Constant 2021 PPP GDP per capita (`NY.GDP.PCAP.PP.KD`, World Bank WDI) in year $t$, and $\text{GDPpc}_{i,t-1}^{\text{PPP}}$ is its one-year lag.
  * $\text{DebtGDP}_{i,t}^{\text{harm}}$: Harmonized public debt-to-GDP ratio ($\%$), prioritizing IMF WEO general government gross debt (`GGXWDG_NGDP`) with World Bank central government debt (`GC.DOD.TOTL.GD.ZS`) fallback.

### 4.3 Output & Health Capital Two-Way Fixed-Effects Specifications (Models 1–3)

$$
\ln\left(\text{GDPpc}_{i,t}^{\text{PPP}}\right) = \beta_1 \text{OldAgeDep}_{i,t} + \beta_2 \text{NCD}_{i,t}^{(30\text{–}70)} + \beta_3 \text{InfMort}_{i,t} + \beta_4 \text{SILC}_{i,t} + \alpha_i + \gamma_t + \varepsilon_{i,t}
$$

* **Real Case Use in Code:** Estimated in `02_ch3_eu_oecd_panel_econometrics_1.0.3.R` (`Models 1–3`, exported to `table_ch3_panel_regressions.md` and `.tex`). Note that `SILC` enters the EU-27 specification (Model 3, $N = 428$) where EU-SILC coverage is available[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\ln(\text{GDPpc}_{i,t}^{\text{PPP}})$: Natural log of constant 2021 PPP GDP per capita (`log_gdp_pc`).
  * $\text{OldAgeDep}_{i,t}$: Old-age dependency ratio (`SP.POP.DPND.OL`).
  * $\text{NCD}_{i,t}^{(30\text{–}70)}$: Premature mortality ($\%$) from non-communicable diseases between ages $30$ and $70$ (`SH.DYN.NCOM.ZS`).
  * $\text{InfMort}_{i,t}$: Infant mortality rate per $1{,}000$ live births (`SP.DYN.IMRT.IN`).
  * $\text{SILC}_{i,t}$: Self-reported chronic morbidity share ($\%$) from Eurostat EU-SILC (`hlth_silc_04`).
  * $\alpha_i + \gamma_t + \varepsilon_{i,t}$: Country fixed effects (`iso3`), year fixed effects (`year`), and country-clustered residual error.

### 4.4 Sovereign Debt Sustainability & Mortality Interaction Specifications (Models 4–5)

$$
\text{DebtGDP}_{i,t}^{\text{harm}} = \beta_1 \text{OldAgeDep}_{i,t} + \beta_2 g_{i,t}^{\text{GDPpc}} + \beta_3 \text{NCD}_{i,t}^{(30\text{–}70)} + \beta_4 \left(\text{OldAgeDep}_{i,t} \times \text{NCD}_{i,t}^{(30\text{–}70)}\right) + \alpha_i + \gamma_t + \varepsilon_{i,t}
$$

* **Real Case Use in Code:** Estimated in `02_ch3_eu_oecd_panel_econometrics_1.0.3.R` (`Models 4–5`, exported to `table_ch3_panel_regressions.md` and `.tex`)[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{DebtGDP}_{i,t}^{\text{harm}}$: Harmonized general/central government debt ($\%$ of GDP).
  * $\beta_1$: Slope on old-age dependency ($\hat{\beta}_1 = +2.690^{***}$ in Model 4; $+4.073^{***}$ in Model 5).
  * $\beta_2$: Slope on real per-capita GDP growth $g_{i,t}^{\text{GDPpc}}$ ($\hat{\beta}_2 = -0.478^{*}$ in Model 4; $-0.681^{**}$ in Model 5).
  * $\beta_3$: Direct slope on premature NCD mortality $\text{NCD}_{i,t}^{(30\text{–}70)}$ ($\hat{\beta}_3 = +5.079^{***}$ in Model 5).
  * $\beta_4$: Interaction slope ($\hat{\beta}_4 = -0.141^{*}$ in Model 5) on $(\text{OldAgeDep}_{i,t} \times \text{NCD}_{i,t}^{(30\text{–}70)})$, capturing mortality selection dynamics.
  * $\alpha_i + \gamma_t + \varepsilon_{i,t}$: Country fixed effects (`iso3`), year fixed effects (`year`), and country-clustered residual error.

---

## 5. Chapter 4 Formulas: Sectoral & Cross-National Workforce Ageing

**Verified Source Scripts:**
* `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py`[cite: 31]
* `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R`[cite: 31]

### 5.1 Sectoral Mature ($55+$) & Senior ($65+$) Workforce Shares

$$
\text{SectorMatureShare}_{i,s,t}^{(55+)} = 100 \times \frac{\text{Emp}_{i,s,t}^{(55\text{–}64)} + \text{Emp}_{i,s,t}^{(65+)}}{\text{Emp}_{i,s,t}^{(15\text{–}64)} + \text{Emp}_{i,s,t}^{(65+)}}
$$

$$
\text{SectorSeniorShare}_{i,s,t}^{(65+)} = 100 \times \frac{\text{Emp}_{i,s,t}^{(65+)}}{\text{Emp}_{i,s,t}^{(15\text{–}64)} + \text{Emp}_{i,s,t}^{(65+)}}
$$

* **Real Case Use in Code:** Computed in `workforce_ageing_ingestion.py` (`02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv`, `2005–2024`) from Eurostat `lfsa_egan2` across NACE Rev. 2 sectors (`TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`), visualized in `fig_ch4_sectoral_mature_share_italy.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $i$: Country (`geo_code`).
  * $s$: NACE Rev. 2 sector (`nace_r2`).
  * $t$: Calendar year (`year`, $2005\text{–}2024$).
  * $\text{Emp}_{i,s,t}^{(55\text{–}64)}$, $\text{Emp}_{i,s,t}^{(65+)}$, $\text{Emp}_{i,s,t}^{(15\text{–}64)}$: Sectoral employment counts for ages $55\text{–}64$, $65+$, and $15\text{–}64$.

### 5.2 Cohort Exit Step-Down ($55\text{–}59 \rightarrow 60\text{–}64$) & Training Gap

$$
\text{ExitStepDown}_{i,t} = \text{EmpRate}_{i,t}^{(55\text{–}59)} - \text{EmpRate}_{i,t}^{(60\text{–}64)}
$$

$$
\text{TrainingGap}_{i,t} = \text{TrainRate}_{i,t}^{(25\text{–}54)} - \text{TrainRate}_{i,t}^{(55\text{–}64)}
$$

* **Real Case Use in Code:** Computed in `workforce_ageing_ingestion.py` from Eurostat `lfsi_emp_a` and `trng_lfse_01`, plotted in `fig_ch4_cohort_exit_stepdown_60_64.png` and `fig_ch4_older_worker_training_gap.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{EmpRate}_{i,t}^{(55\text{–}59)}$, $\text{EmpRate}_{i,t}^{(60\text{–}64)}$: Employment rates ($\%$) for cohorts aged $55\text{–}59$ and $60\text{–}64$.
  * $\text{TrainRate}_{i,t}^{(25\text{–}54)}$, $\text{TrainRate}_{i,t}^{(55\text{–}64)}$: Adult education/training participation rates ($\%$) for ages $25\text{–}54$ and $55\text{–}64$.

### 5.3 Country-Sector & Country-Year Fixed-Effects Models

$$
Y_{i,s,t}^{\text{sector}} = \mathbf{X}_{i,s,t}'\boldsymbol{\beta} + \alpha_{i,s} + \gamma_t + \varepsilon_{i,s,t}
$$

$$
Y_{i,t}^{\text{country}} = \mathbf{Z}_{i,t}'\boldsymbol{\delta} + \alpha_i + \gamma_t + \varepsilon_{i,t}
$$

* **Real Case Use in Code:** Estimated in `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R` via `fixest::feols` with standard errors clustered by country (`~geo_code`), exported to `table_ch4_workforce_regressions.md` and `.tex`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $Y_{i,s,t}^{\text{sector}}$: Sectoral outcome (mature `55+` or senior `65+` share) in country $i$, sector $s$, year $t$, with country-sector fixed effects $\alpha_{i,s}$ (`geo_code^nace_r2`) and year fixed effects $\gamma_t$.
  * $Y_{i,t}^{\text{country}}$: Country-level workforce outcome (such as `55–64` employment rate) in country $i$, year $t$, with country fixed effects $\alpha_i$ (`geo_code`) and year fixed effects $\gamma_t$.
  * $\mathbf{X}_{i,s,t}'\boldsymbol{\beta}$, $\mathbf{Z}_{i,t}'\boldsymbol{\delta}$: Time-varying explanatory variable vectors and corresponding slope parameter vectors.

---

## 6. Chapter 5 Formulas: Generational Digital Divide & Healthcare Capacity

**Verified Source Scripts:**
* `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`[cite: 31]
* `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R`[cite: 31]

### 6.1 Generational Digital Skills Gap ($25\text{–}54$ vs. $55\text{–}74$)

$$
\text{DigitalAgeGap}_{i,t} = \text{DigSkills}_{i,t}^{(25\text{–}54)} - \text{DigSkills}_{i,t}^{(55\text{–}74)}
$$

* **Real Case Use in Code:** Computed in `tech_health_workforce_ingestion.py` (`02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`, `2010–2024`) from Eurostat `isoc_sk_dskl_i21` (`indic_is = I_DSK2_BAB`, `unit = PC_IND`) after filtering exact `ind_type` codes (`Y25_54` and `Y55_74`), plotted in `fig_ch5_older_worker_digital_skills.png` and `fig_ch5_digital_skills_age_gap.png`[cite: 31]. Off-survey years remain `NA` without interpolation[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $\text{DigSkills}_{i,t}^{(25\text{–}54)}$, $\text{DigSkills}_{i,t}^{(55\text{–}74)}$: Share ($\%$) of individuals aged $25\text{–}54$ and $55\text{–}74$ with basic or above basic digital skills in country $i$, year $t$.
  * $\text{DigitalAgeGap}_{i,t}$: Prime-age minus older-adult digital skills gap (`digital_age_gap_pp`, in percentage points).

### 6.2 Technology, Training & Healthcare Capacity Two-Way Fixed-Effects Models

$$
Y_{i,t}^{\text{Ch5}} = \mathbf{W}_{i,t}'\boldsymbol{\beta} + \alpha_i + \gamma_t + \varepsilon_{i,t}
$$

* **Real Case Use in Code:** Estimated in `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R` via `fixest::feols(..., cluster = ~geo_code)` and exported to `table_ch5_tech_health_regressions.md` and `.tex`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $Y_{i,t}^{\text{Ch5}}$: Country-year outcome in country $i$, year $t$ (evaluating older-adult digital skills `55–74`, older-worker employment `55–64`, training participation `55–64`, practicing nurses per $100{,}000$ from `hlth_rs_prsns`, and hospital beds per $100{,}000$ from `hlth_rs_bdsrg`).
  * $\mathbf{W}_{i,t}'\boldsymbol{\beta}$: Vector of time-varying regressors and corresponding slope parameters $\boldsymbol{\beta}$.
  * $\alpha_i + \gamma_t + \varepsilon_{i,t}$: Country fixed effect (`geo_code`), year fixed effect (`year`), and country-clustered residual error.

---

## 7. Chapter 6 Formulas: Cross-Pillar Benchmarking & Gap Synthesis

**Verified Source Scripts:**
* `05_scripts/ch6_conclusions/conclusions_synthesis.py`[cite: 31]
* `03_models/ch6_conclusions/01_ch6_conclusions_visualizations_1.0.0.R`[cite: 31]

### 7.1 Multi-Tier Peer & Top-Quartile Structural Gap Formulas

$$
\bar{X}_{k}^{\text{EU/OECD}} = \frac{1}{|G_{\text{EU/OECD}}|} \sum_{j \in G_{\text{EU/OECD}}} X_{j,k}, \qquad \bar{X}_{k}^{\text{All}} = \frac{1}{|G_{\text{All}}|} \sum_{j \in G_{\text{All}}} X_{j,k}
$$

$$
Q_{0.75,k} = \text{Quantile}_{0.75}\left(\{X_{j,k}\}_{j \in G_{\text{All}}}\right)
$$

$$
\Delta_{k}^{\text{Peer}} = X_{\text{ITA},k} - \bar{X}_{k}^{\text{All}}, \qquad \Delta_{k}^{\text{TopQ}} = X_{\text{ITA},k} - Q_{0.75,k}
$$

* **Real Case Use in Code:** Computed in `conclusions_synthesis.py` (`02_data_processed/ch6_conclusions/ch6_draghi_thesis_panel.csv` and `04_outputs/ch6_conclusions/table_ch6_draghi_thesis_synthesis.csv`/`.md`), visualized in `fig_ch6_italy_benchmark_gaps.png` and `fig_ch6_policy_quadrant_retention_digital.png`[cite: 31].
* **Explicit Meaning of Every Letter & Symbol:**
  * $k$: Benchmark indicator index across the consolidated Chapter 4 and Chapter 5 indicators.
  * $j$: Summation index over peer countries in group $G$.
  * $X_{j,k}$: Value of indicator $k$ for country $j$, and $X_{\text{ITA},k}$ is Italy's value.
  * $G_{\text{EU/OECD}}$: Subset of dual EU & OECD peer economies; $G_{\text{All}}$ is the full $18$-country synthesis sample ($|G_{\text{All}}| = 18$).
  * $\bar{X}_{k}^{\text{EU/OECD}}$, $\bar{X}_{k}^{\text{All}}$: Arithmetic means across dual EU/OECD peers and all $18$ countries.
  * $Q_{0.75,k}$: $75\text{th}$ percentile (top-quartile cutoff) across all $18$ countries.
  * $\Delta_{k}^{\text{Peer}}$, $\Delta_{k}^{\text{TopQ}}$: Italy's benchmark gap relative to the all-peers mean (`Italy − Peers` in `Table 6.1`) and relative to the top-quartile threshold (`P75`).