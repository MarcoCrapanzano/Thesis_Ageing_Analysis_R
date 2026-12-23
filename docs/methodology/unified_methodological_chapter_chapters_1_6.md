# Methodological Chapter: Empirical Pipeline, Data Architecture & Analytical Standards (Chapters 1–6)

**Author:** Marco Crapanzano

**Pipeline Root:** `01_data_raw/` (Raw Extracts) · `02_data_processed/` (Harmonized Panels & Codebooks) · `03_models/` (R/fixest Econometrics & R/ragg 600-DPI Visualization) · `04_outputs/` (Figures & Tables) · `05_scripts/` (Python Ingestion & Synthesis)

**Shared Theme Engine:** `03_models/wb_style_theme.R`

## 1. Overarching Thesis Architecture & Methodological Standards

This thesis investigates the macroeconomic, fiscal, regional, sectoral, technological, and healthcare dimensions of population ageing in Italy within an EU-27 and OECD comparative framework. Across all six chapters, the empirical pipeline adheres to four binding standards:

1. **No Synthetic Imputation of Missing Waves:** Unreported country-year or region-year observations are preserved as `NA` rather than interpolated or forward-filled across gaps.

2. **Auditability & Provenance Tagging:** Every ingestion script writes raw extracts to `01_data_raw/`, harmonized panels and variable codebooks to `02_data_processed/`, explicit indicator-level `*_source` provenance columns (including `Derived_EU27_Mean*` summaries for `EU27_AVG`), and UTC ISO-8601 retrieval timestamps (`retrieved_utc`).

3. **Econometric Identification Discipline:** All panel regressions are estimated via fixed effects (`fixest::feols`) with standard errors clustered at the cross-sectional unit (`iso3`, `istat_code`, or `geo_code`). All coefficients are interpreted strictly as *within-unit conditional associations*.

4. **Publication-Grade Visual Conformity:** Every figure is exported at **600 DPI** via `ragg` (`save_wb_plot()`) using `theme_wb(base_family = FONT_FAMILY, grid_axis = ...)`, `register_project_fonts_r(getwd())`, canonical `WB_COLORS` palettes, explicit structural-break and common-year alignment annotations, and dynamic `wb_source_caption()` provenance footers.

### Shared Color Palette (`WB_COLORS`)

| Analytical Category / Group | Color Token | Usage Across Chapters | 
| ----- | ----- | ----- | 
| **Italy (`ITA` / `IT`)** · **Female** · **South & Islands** · **Workforce Retention Pillar** | `WB_COLORS$italy` | High-Contrast Crimson | 
| **EU & OECD** · **North-West** · **Fiscal Stabilization Pillar** | `WB_COLORS$eu_oecd` | Deep Navy | 
| **OECD Only** · **Male** · **North-East** · **Age-Tech Scaling Pillar** | `WB_COLORS$oecd_only` | Cerulean Blue | 
| **EU Only (Non-OECD)** · **EU-27 Average** · **Center** | `WB_COLORS$eu_only` | Teal | 

## 2. Chapter 1: Demographic Scope & Significance (Subchapter 1.1)

**Pipeline:** `05_scripts/ch1_demographics/` · `03_models/ch1_demographics/` · **Outputs:** `04_outputs/ch1_demographics/`

### 2.1 Study Design & Analytical Scope

Subchapter 1.1 establishes the demographic baseline across two nested tiers:

* **Subnational Tier (`NUTS2_REGION`):** All 21 Italian NUTS-2 regions, classified into `North-West`, `North-East`, `Center`, and `South & Islands`.

* **National Tier (`NATION`):** EU-27 member states, OECD-38 member states, and 8 major global comparator economies (`CHN`, `IND`, `BRA`, `RUS`, `NGA`, `ZAF`, `IDN`, `ARG`), grouped into `EU & OECD`, `EU Only (Non-OECD)`, `OECD Only (Non-EU)`, and `Global Comparator`.

### 2.2 Data Sources & Harmonization

| Upstream Source | Dataset / Series Code | Scope | Raw Artifact | 
| ----- | ----- | ----- | ----- | 
| **Eurostat / ISTAT** | `demo_r_pjangroup` | Italian NUTS-2 regions, 5-year age bands by sex | Regional pyramid raw extract | 
| **Eurostat** | `demo_pjan` | European & OECD nations, 5-year age bands (`Y_LT5`–`Y85_MAX`) by sex | `demo_pjan_nations_raw.csv` | 
| **World Bank WDI** | `SP.POP.*.MA.5Y`, `SP.POP.*.FE.5Y` (34 series) | Non-Eurostat study nations, 5-year age bands (`0–4` to `80+`) by sex | `wb_nations_pyramid_cohorts_raw.csv` | 

* **Source Priority:** Where both Eurostat (`demo_pjan`) and World Bank WDI exist for `(iso3, year)`, **Eurostat is retained** as primary; WDI fills remaining nations and years.

* **Derived Panels (`02_data_processed/ch1_demographics/`):** `ch1_italy_pyramid_panel.csv`, `ch1_nations_pyramid_panel.csv`, `ch1_demographic_significance_panel.csv`, and `ch1_age55_64_workforce_panel.csv`.

### 2.3 Indicator Definitions

For unit $i$ (region or nation) and calendar year $t$:

* **Cohort Share (Pyramid Axis):**
  

  $$
  \text{pop\_share\_pct}_{i,a,s,t} = \frac{\text{pop\_count}_{i,a,s,t}}{\text{total\_pop}_{i,t}} \times 100, \qquad \text{pyramid\_share\_pct}_{i,a,s,t} = \begin{cases} -\text{pop\_share\_pct} & \text{if } s = \text{M} \\ +\text{pop\_share\_pct} & \text{if } s = \text{F} \end{cases}
  $$

* **65+ and 80+ (Oldest-Old) Shares:**
  

  $$
  \text{share\_65plus\_pct}_{i,t} = \frac{\text{pop}_{65+,i,t}}{\text{total\_pop}_{i,t}} \times 100, \qquad \text{share\_80plus\_pct}_{i,t} = \frac{\text{pop}_{80+,i,t}}{\text{total\_pop}_{i,t}} \times 100
  $$

* **Oldest-Old Concentration within 65+:**
  

  $$
  \text{oldest\_old\_share\_of\_65plus\_pct}_{i,t} = \frac{\text{pop}_{80+,i,t}}{\text{pop}_{65+,i,t}} \times 100
  $$

* **Old-Age Dependency Ratio & Potential Support Ratio:**
  

  $$
  \text{OADR}_{i,t} = \frac{\text{pop}_{65+,i,t}}{\text{pop}_{15\text{--}64,i,t}} \times 100, \qquad \text{PSR}_{i,t} = \frac{\text{pop}_{15\text{--}64,i,t}}{\text{pop}_{65+,i,t}}
  $$

* **Older-Age & Late-Career Sex Ratios (F/M):**
  

  $$
  \text{F:M}_{c,i,t} = \frac{\text{female}_{c,i,t}}{\text{male}_{c,i,t}}, \quad c \in \{55\text{--}64,\ 65+,\ 80+\}
  $$

* **10-Year Cohort Shift (**$\Delta_{10\text{y}}$**):**
  

  $$
  \Delta_{10\text{y}} X_{i,t} = X_{i,t} - X_{i,t-10}
  $$

* **Late-Career (55–64) Shares:**
  

  $$
  \text{share\_55\_64\_total\_pct}_{i,t} = \frac{\text{pop}_{55\text{--}64,i,t}}{\text{total\_pop}_{i,t}} \times 100, \qquad \text{share\_55\_64\_working\_pct}_{i,t} = \frac{\text{pop}_{55\text{--}64,i,t}}{\text{pop}_{15\text{--}64,i,t}} \times 100
  $$

### 2.4 Figures & Summary Tables

* **Italy NUTS-2 Pyramids (`01_ch1_italy_pyramids_viz_1.0.0.R`):** 4 small-multiple grids ranked `#1`–`#21` by `share_65plus_pct` on a shared symmetric x-axis (`fig_ch1_italy_pyramids_part1_oldest.png` through `part4_youngest.png`).

* **Study Nations Pyramids (`02_ch1_nations_pyramids_viz_1.0.0.R`):** Top 6 oldest (`3x2`), bottom 6 youngest (`3x2`), and extended 18-nation transition spectrum (`3x6`).

* **Structural Ageing (`03_ch1_other_demographic_study_1.0.0.R`):** Level-vs-pace quadrants for nations and Italian regions, oldest-old (`80+`) lollipop chart, and `F:M 65+` sex-ratio scatter. **Table 1.1:** `table_ch1_demographic_significance.{csv,md}`.

* **Late-Career 55–64 Cohort (`04_ch1_age55_64_workforce_1.0.0.R`):** Level-vs-pace quadrants, working-age share (`55–64 / 15–64`) lollipop charts, and `F:M 55–64` sex-ratio scatters for nations and regions. **Table 1.2:** `table_ch1_age55_64_workforce.{csv,md}`.

## 3. Chapter 2: Ageing Population in Italy — A Micro Perspective (20 Regions)

**Pipeline:** `05_scripts/ch2_italy_regional/` · `03_models/ch2_italy_regional/` · **Outputs:** `04_outputs/ch2_italy_regional/`

### 3.1 Study Design & Analytical Scope

Chapter 2 analyzes **all 20 Italian regions** (`ISTAT 01–20` / Eurostat `NUTS-2`) over **2002–2024** (econometric window: **2002–2023**), grouped into four ISTAT macro-areas:

* **North-West:** Piemonte (`01`), Valle d'Aosta (`02`), Lombardia (`03`), Liguria (`07`).

* **North-East:** Trentino-Alto Adige (`04`, aggregated across Bolzano `ITH1` and Trento `ITH2`), Veneto (`05`), Friuli-Venezia Giulia (`06`), Emilia-Romagna (`08`).

* **Center:** Toscana (`09`), Umbria (`10`), Marche (`11`), Lazio (`12`).

* **South & Islands (`is_mezzogiorno = TRUE`):** Abruzzo (`13`), Molise (`14`), Campania (`15`), Puglia (`16`), Basilicata (`17`), Calabria (`18`), Sicilia (`19`), Sardegna (`20`).

### 3.2 Data Sources & Harmonization (`italy_regional_ingestion.py`)

| Upstream Source | Dataset Code | Key Filters / Units | Processed Variables | 
| ----- | ----- | ----- | ----- | 
| **Eurostat / ISTAT** | `demo_r_pjanind2` | `sex = T`; `PC_Y65_MAX`, `PC_Y0_14`, `DEPRATIO3`, `MEDAGEPOP` | `pop_65plus_share_pct`, `old_age_index`, `old_age_dependency_pct`, `median_age_years` | 
| **Eurostat / ISTAT** | `demo_r_mlifexp` | `sex = T`, `age = Y_LT1`, `unit = YR` | `life_expectancy_birth` | 
| **Eurostat Regional LFS** | `lfst_r_lfp2act` | `sex = T`, `unit = THS_PER`; `Y15-24` to `Y_GE65` | `lf_15_24_ths`, `lf_25_54_ths`, `lf_55_64_ths`, `lf_65plus_ths`, `lf_total_15plus_ths` | 
| **Eurostat Regional LFS** | `lfst_r_lfp2actrt` | `sex = T`, `unit = PC`; `Y55-64`, `Y_GE65` | `act_rate_55_64_pct`, `act_rate_65plus_pct` | 
| **Eurostat Regional LFS** | `lfst_r_lfe2emprt` | `unit = PC`; `Y55-64` (`T`/`M`/`F`), `Y_GE65`, `Y20-64` | `emp_rate_55_64_pct`, `emp_rate_55_64_male_pct`, `emp_rate_55_64_female_pct`, `emp_rate_65plus_pct`, `emp_rate_20_64_pct` | 
| **Eurostat Education** | `trng_lfse_04` | `sex = T`, `age = Y25-64`, `unit = PC` | `lifelong_learning_25_64_pct` | 
| **Eurostat Regional Accounts** | `nama_10r_2gdp` | `unit = PPS_EU27_2020_HAB` | `regional_gdp_pc_pps` | 
| **Eurostat Health / Min. Salute** | `hlth_rs_bdsrg` | `unit = P_HTHAB`, `facility = HBEDT` | `hospital_beds_per_100k` | 

* **Trentino-Alto Adige Aggregation:** `ITH1` and `ITH2` are combined under `istat_code = "04"` (mean for rates/indices; sum for `THS_PER` headcounts).

* **Disjoint Cohort Summation:** `lf_total_15plus_ths` sums disjoint brackets (`15–24`, `25–54`, `55–64`, `65+`).

### 3.3 Indicator Definitions

For region $i \in \{01, \dots, 20\}$ and year $t$:

* **Old-Age Index:** $\text{old\_age\_index}_{i,t} = \frac{\text{pop\_65plus\_share\_pct}_{i,t}}{\text{pop\_0\_14\_share\_pct}_{i,t}} \times 100$

* **Mature Workforce Share (55+):** $\text{mature\_workforce\_share\_55plus\_pct}_{i,t} = \frac{\text{lf\_55\_64\_ths}_{i,t} + \text{lf\_65plus\_ths}_{i,t}}{\text{lf\_total\_15plus\_ths}_{i,t}} \times 100$

* **Workforce Replacement Ratio:** $\text{workforce\_replacement\_ratio}_{i,t} = \frac{\text{lf\_15\_24\_ths}_{i,t}}{\text{lf\_55\_64\_ths}_{i,t}} \times 100$

* **Older-Worker Gender Gap (pp):** $\text{older\_worker\_gender\_gap\_pct}_{i,t} = \text{emp\_rate\_55\_64\_male\_pct}_{i,t} - \text{emp\_rate\_55\_64\_female\_pct}_{i,t}$

* **Core vs. Older-Worker Employment Gap (pp):** $\text{older\_worker\_emp\_gap\_pct}_{i,t} = \text{emp\_rate\_20\_64\_pct}_{i,t} - \text{emp\_rate\_55\_64\_pct}_{i,t}$

* **Log Regional GDP per Capita (PPS):** $\text{log\_reg\_gdp\_pc}_{i,t} = \ln(\text{regional\_gdp\_pc\_pps}_{i,t})$

### 3.4 Econometric Specification (`01_ch2_italy_regional_econometrics_1.0.0.R`)

Two-way fixed effects (`fixest::feols`) with **Region (`istat_code`) and Year (`year`) FE**, **2002–2023**, clustered by region (20 clusters):

1. **Model 1 — Older-Worker Employment (Baseline,** $N = 434$**):**
   

   $$
   \text{Emp55--64}_{i,t} = \beta_1 \text{OADR}_{i,t} + \beta_2 \ln(\text{GDPpc}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}
   $$

2. **Model 2 — North–South Dualism (**$N = 434$**):**
   

   $$
   \text{Emp55--64}_{i,t} = \beta_1 \text{OADR}_{i,t} + \beta_2 (\text{OADR}_{i,t} \times \text{Mezzogiorno}_i) + \beta_3 \ln(\text{GDPpc}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}
   $$

3. **Model 3 — Regional Output per Capita (**$N = 434$**):**
   

   $$
   \ln(\text{GDPpc}_{i,t}) = \beta_1 \text{OADR}_{i,t} + \beta_2 \text{Emp55--64}_{i,t} + \beta_3 \text{LifeExp}_{i,t} + \alpha_i + \gamma_t + \varepsilon_{i,t}
   $$

4. **Model 4 — Hospital Bed Capacity (**$N = 380$**):**
   

   $$
   \text{HospitalBeds100k}_{i,t} = \beta_1 \text{OADR}_{i,t} + \beta_2 \ln(\text{GDPpc}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}
   $$

**Outputs:** `table_ch2_regional_regressions.{md,tex}`.

### 3.5 Figures (`02_ch2_italy_regional_visualizations_1.0.0.R` & `03_ch2_italy_workforce_ageing_viz_1.0.0.R`)

* **Demographic & Infrastructure (Figs. 2.1–2.4):** `fig_ch2_italy_regional_old_age_index.png`, `fig_ch2_italy_regional_emp_vs_dependency.png`, `fig_ch2_italy_macro_area_trajectories.png`, `fig_ch2_italy_hospital_beds_vs_ageing.png`.

* **Workforce-Ageing Bridge (Figs. W1–W4):** `fig_ch2_italy_mature_workforce_trajectory.png`, `fig_ch2_italy_workforce_replacement_ratio.png`, `fig_ch2_italy_older_worker_gender_gap.png`, `fig_ch2_italy_upskilling_vs_mature_workforce.png`.

## 4. Chapter 3: Ageing Populations — Regional and Global Perspectives (EU-27 & OECD)

**Pipeline:** `05_scripts/ch3_eu_oecd/` · `03_models/ch3_eu_oecd/` · **Outputs:** `04_outputs/ch3_eu_oecd/`

### 4.1 Study Design & Analytical Scope

Chapter 3 studies **43 advanced economies** (union of **EU-27** and **OECD-38**) over **2000–2024** (econometric window: **2000–2023**), grouped into:

* **EU & OECD (`bloc_group = "EU & OECD"`):** 22 member states.

* **OECD Only (`bloc_group = "OECD Only (Non-EU)"`):** Non-EU OECD peers.

* **EU Only (`bloc_group = "EU Only (Non-OECD)"`):** Bulgaria, Croatia, Cyprus, Malta, Romania.

### 4.2 Data Sources & Harmonization (`eu_oecd_macro_ingestion.py`)

* **World Bank WDI:** Population/age shares (`SP.POP.*`), GDP (`NY.GDP.MKTP.CD`, `NY.GDP.PCAP.PP.KD`), central government debt (`GC.DOD.TOTL.GD.ZS`), mortality/NCD (`SP.DYN.LE00.IN`, `SP.DYN.IMRT.IN`, `SP.DYN.AMRT.{MA,FE}`, `SH.STA.BRTW.ZS`, `SH.DYN.NCOM.ZS`).

* **IMF WEO:** General government gross debt (`GGXWDG_NGDP`).

* **WHO GHO:** Healthy life expectancy (`WHOSIS_000002`, `SEX_BTSX`).

* **Eurostat:** Chronic morbidity (`hlth_silc_04`) and healthy life years (`hlth_hlye`).

* **Sovereign Debt Waterfall:** `debt_to_gdp_harmonized` prioritizes **IMF WEO (`GGXWDG_NGDP`)**, falling back to **World Bank WDI (`GC.DOD.TOTL.GD.ZS`)** when IMF is missing, tracked via `debt_source_provenance`.

### 4.3 Indicator Definitions

For country $i \in \{1, \dots, 43\}$ and year $t$:

* **Morbidity Gap:** $\text{years\_lived\_with\_morbidity\_proxy}_{i,t} = \text{LE}_{i,t} - \text{HALE}_{i,t}$

* **Healthy Life Share:** $\text{healthy\_life\_share\_pct}_{i,t} = \frac{\text{HALE}_{i,t}}{\text{LE}_{i,t}} \times 100$

* **Real GDP per Capita Growth:** $\text{gdp\_pc\_growth\_pct}_{i,t} = \left(\frac{\text{GDPpc}_{i,t}}{\text{GDPpc}_{i,t-1}} - 1\right) \times 100$

* **OADR Annual Change:** $\text{old\_age\_dep\_change}_{i,t} = \text{OADR}_{i,t} - \text{OADR}_{i,t-1}$

### 4.4 Econometric Specification (`02_ch3_eu_oecd_panel_econometrics_1.0.3.R`)

Two-way fixed effects (`fixest::feols`) with **Country (`iso3`) and Year (`year`) FE**, **2000–2023**, clustered by `iso3`:

1. **Model 1 — Baseline Output (**$N = 1{,}032$**):** $\ln(\text{GDPpc}_{i,t}) = \beta_1 \text{OADR}_{i,t} + \beta_2 \ln(\text{Pop}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}$

2. **Model 2 — Health & Mortality Controls (**$N = 946$**):** $\ln(\text{GDPpc}_{i,t}) = \beta_1 \text{OADR}_{i,t} + \beta_2 \text{NCD}_{i,t} + \beta_3 \text{IMR}_{i,t} + \beta_4 \ln(\text{Pop}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}$

3. **Model 3 — EU-27 Chronic Morbidity (**$N = 428$**):** $\ln(\text{GDPpc}_{i,t}) = \beta_1 \text{OADR}_{i,t} + \beta_2 \text{EU\_Morb}_{i,t} + \beta_3 \ln(\text{Pop}_{i,t}) + \alpha_i + \gamma_t + \varepsilon_{i,t}$

4. **Model 4 — Sovereign Debt Baseline (**$N = 978$**):** $\text{DebtGDP}_{i,t} = \beta_1 \text{OADR}_{i,t} + \beta_2 g_{i,t} + \alpha_i + \gamma_t + \varepsilon_{i,t}$

5. **Model 5 — Ageing × Chronic Disease Interaction (**$N = 892$**):** $\text{DebtGDP}_{i,t} = \beta_1 \text{OADR}_{i,t} + \beta_2 \text{NCD}_{i,t} + \beta_3 (\text{OADR}_{i,t} \times \text{NCD}_{i,t}) + \beta_4 g_{i,t} + \alpha_i + \gamma_t + \varepsilon_{i,t}$

**Outputs:** `table_ch3_panel_regressions.{md,tex}`.

### 4.5 Figures (`03_ch3_eu_oecd_visualizations_1.0.0.R`)

`fig_ch3_dependency_vs_debt.png`, `fig_ch3_old_age_dependency_trajectory.png`, `fig_ch3_sovereign_debt_trajectory.png`, `fig_ch3_le_vs_hale_gap.png`, and `fig_ch3_ncd_vs_healthy_share.png`.

## 5. Chapter 4: Workforce Ageing — Sectoral & Cross-National Dynamics

**Pipeline:** `05_scripts/ch4_workforce_ageing/` · `03_models/ch4_workforce_ageing/` · **Outputs:** `04_outputs/ch4_workforce_ageing/`

### 5.1 Study Design & Analytical Scope

Chapter 4 covers **20 European and OECD economies** (`IT`, 14 `EU & OECD`, 5 `OECD Only`) over **2005–2024** across **8 NACE Rev. 2 categories**: `TOTAL`, `C` (Manufacturing), `F` (Construction), `G` (Wholesale & Retail Trade), `J` (Information & Communication), `O` (Public Administration & Defence), `P` (Education), and `Q` (Human Health & Social Work).

### 5.2 Data Sources & Harmonization (`workforce_ageing_ingestion.py`)

* **Eurostat LFS (Sectoral):** `lfsa_egan2` (`emp_total_ths`, `emp_55_64_ths`, `emp_65plus_ths`).

* **Eurostat LFS (National):** `lfsi_emp_a` (`older_emp_rate_55_64_pct`), `lfsa_ergan` (`older_emp_rate_60_64_pct`).

* **Eurostat Adult Learning:** `trng_lfse_01` (`training_rate_55_64_pct`, `training_rate_25_54_pct`).

### 5.3 Indicator Definitions

* $\text{mature\_workforce\_share\_pct}_{i,s,t} = \frac{\text{emp\_55\_64\_ths}_{i,s,t} + \text{emp\_65plus\_ths}_{i,s,t}}{\text{emp\_total\_ths}_{i,s,t}} \times 100$

* $\text{senior\_65plus\_share\_pct}_{i,s,t} = \frac{\text{emp\_65plus\_ths}_{i,s,t}}{\text{emp\_total\_ths}_{i,s,t}} \times 100$

* $\text{cohort\_55\_64\_share\_pct}_{i,s,t} = \frac{\text{emp\_55\_64\_ths}_{i,s,t}}{\text{emp\_total\_ths}_{i,s,t}} \times 100$

* $\text{older\_training\_gap\_pp}_{i,t} = \text{training\_rate\_25\_54\_pct}_{i,t} - \text{training\_rate\_55\_64\_pct}_{i,t}$

### 5.4 Econometric Specification (`01_ch4_workforce_ageing_econometrics_1.0.0.R`)

Fixed effects (`fixest::feols`), **2005–2024**, clustered by `geo_code`. Models (1), (2), and (4) use sector panels with `geo_code^nace_r2 + year` FE; Model (3) uses `TOTAL` with `geo_code + year` FE:

1. **Model 1 (**$N = 1{,}907$**):** $\text{Mature55+}_{i,s,t} = \beta_1 \ln(\text{Emp}_{i,s,t}) + \beta_2 \text{EmpRate55--64}_{i,t} + \alpha_{i,s} + \gamma_t + \varepsilon_{i,s,t}$

2. **Model 2 (**$N = 1{,}907$**):** $\text{Mature55+}_{i,s,t} = \beta_1 \text{Training55--64}_{i,t} + \beta_2 \text{EmpRate55--64}_{i,t} + \alpha_{i,s} + \gamma_t + \varepsilon_{i,s,t}$

3. **Model 3 (**$N = 273$**, `TOTAL`):** $\text{EmpRate55--64}_{i,t} = \beta_1 \text{Training55--64}_{i,t} + \beta_2 \text{Mature55+}_{i,t} + \alpha_i + \gamma_t + \varepsilon_{i,t}$

4. **Model 4 (**$N = 1{,}806$**):** $\text{Senior65+}_{i,s,t} = \beta_1 \text{Cohort55--64}_{i,s,t} + \beta_2 \text{Training55--64}_{i,t} + \alpha_{i,s} + \gamma_t + \varepsilon_{i,s,t}$

**Outputs:** `table_ch4_workforce_regressions.{md,tex}`.

### 5.5 Figures (`02_ch4_workforce_ageing_visualizations_1.0.0.R`)

`fig_ch4_sectoral_mature_share_italy.png`, `fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`, and `fig_ch4_older_worker_training_gap.png`.

## 6. Chapter 5: Technology, Health Workforce & Fertility

**Pipeline:** `05_scripts/ch5_tech_health_workforce/` · `03_models/ch5_tech_health_workforce/` · **Outputs:** `04_outputs/ch5_tech_health_workforce/`

### 6.1 Study Design & Analytical Scope

Chapter 5 anchors around the thesis-wide **G7 + EU-27 canonical Focus-6 peer group** (`ITA`, `DEU`, `FRA`, `JPN`, `USA`, and derived `EU27_AVG`), embedded within the broader 32-unit European/OECD panel (`ch5_tech_health_panel.csv`, **2010–2024**).

### 6.2 Data Sources, Harmonization & Series-Break Governance (`tech_health_workforce_ingestion.py`)

* **Eurostat Digital Society (`isoc_sk_dskl_i21`):** Basic or above basic digital skills (`I_DSK2_BAB`, `PC_IND`) for `Y55_74` and `Y25_54`, tagged with `dig_skills_series_break` (`pre_2021_legacy_break` vs. `post_2021_digcomp_2_0`).

* **Eurostat Health Resources (`hlth_rs_*` / `hlth_res` fallback) + World Bank WDI (`× 100.0`):**

  * `nurses_per_100k`: Eurostat (`hlth_rs_prsns` / `hlth_res`, `P_HTHAB`) primary; WDI `SH.MED.NUMW.P3` fallback (`× 100.0`).

  * `doctors_per_100k`: Eurostat (`hlth_rs_prsrg` / `hlth_res`, `P_HTHAB`) primary; WDI `SH.MED.PHYS.ZS` fallback (`× 100.0`).

  * `hospital_beds_per_100k`: Eurostat (`hlth_rs_bdsrg` / `hlth_res`, `P_HTHAB`, `HBEDT`).

* **Total Fertility Rate (`fertility_rate_tfr`):** World Bank WDI `SP.DYN.TFRT.IN` primary; Eurostat `demo_frate` (`age = TOTAL`) fallback.

* **Eurostat LFS & Adult Learning:** `lfsi_emp_a` (`older_emp_rate_55_64_pct`) and `trng_lfse_01` (`training_rate_55_64_pct`).

* **Provenance Tracking:** Every harmonized indicator emits an explicit `*_source` column (`Eurostat:<dataset>`, `WorldBank_WDI`, or `Missing`). `EU27_AVG` rows summarize member-state provenance via `Derived_EU27_Mean:<source>` or `Derived_EU27_Mean_Mixed`.

### 6.3 Econometric Specifications (`01_ch5_tech_health_workforce_econometrics_1.0.0.R`)

Two-way fixed effects (`fixest::feols`) with **Country (`geo_code`) and Year (`year`) FE**, excluding `EU27_AVG`, clustered by `geo_code`:

* **`Table 5.1` (Core):** Models (1)–(2) restrict to `dig_skills_series_break == "post_2021_digcomp_2_0"` ($N = 54$); Models (3)–(4) estimate healthcare capacity across `2010–2024` ($N = 313$).

* **`Table 5.2` (Supplementary):** `Doctors/100k` ($N = 373$) and `Fertility (TFR)` ($N = 407$) across `2010–2024`.

### 6.4 Figures (`02_ch5_tech_health_workforce_visualizations_1.0.0.R`)

Six **600-DPI** figures (`ragg`):

* **Digital Skills (guarded on `post_2021_digcomp_2_0`):** `fig_ch5_older_worker_digital_skills.png`, `fig_ch5_digital_skills_age_gap.png`, `fig_ch5_older_workforce_vs_digital_skills.png`.

* **Focus-6 Health & Fertility (common-year aligned via `common_year_slice()`):** `fig_ch5_practicing_nurses_per_100k.png` (`2020`), `fig_ch5_doctors_per_100k.png` (`2022`), `fig_ch5_fertility_rate_trajectory.png` (`2010–2024`).

## 7. Chapter 6: Conclusions, Draghi Parallel & Integrated Policy Roadmap

**Pipeline:** `05_scripts/ch6_conclusions/` · `03_models/ch6_conclusions/` · **Outputs:** `04_outputs/ch6_conclusions/`

### 7.1 Synthesis Pipeline (`conclusions_synthesis.py`)

Aggregates the latest non-missing country-level observations (**2021–2024**) from Chapter 4 (`nace_r2 == "TOTAL"`) and Chapter 5 to benchmark Italy against the **EU & OECD Mean**, **All Peers Mean**, and **Top Quartile (**$P_{75}$**)** across the pillars of **Mario Draghi (2024), *The Future of European Competitiveness***:

* **Labor Mobilization:** `older_emp_rate_55_64_pct`

* **Human Capital & Reskilling:** `training_rate_55_64_pct`

* **Demographic Composition:** `mature_workforce_share_pct`

* **Digital & AI Readiness:** `dig_skills_55_74_pct`

* **Skills Mismatch / SBTC Risk:** `digital_age_gap_pp`

* **Strategic Care Capacity:** `nurses_per_100k`, `hospital_beds_per_100k`

### 7.2 Benchmark Formulas

* **Italy vs. All Peers Gap (Table 6.1):** $\Delta_{\text{Italy}-\text{Peers}, k} = x_{\text{IT}, k} - \bar{x}_{i \neq \text{IT}, k}$

* **Italy vs. EU & OECD Mean Gap (Figure 6.2):** $\text{gap\_pp}_k = x_{\text{IT}, k} - \bar{x}_{i \in \text{EU \& OECD}, k}$

### 7.3 Outputs & Figures

* **Table 6.1:** `table_ch6_draghi_thesis_synthesis.{csv,md}`

* **`fig_ch6_policy_quadrant_retention_digital.png` (Figure 6.1):** Quadrant scatter of `older_emp_rate_55_64_pct` vs. `dig_skills_55_74_pct` with median crosshairs.

* **`fig_ch6_italy_benchmark_gaps.png` (Figure 6.2):** Dumbbell chart comparing Italy vs. `EU & OECD Mean` across retention, training, and digital skills (`2021–2024`).

* **`fig_ch6_integrated_policy_roadmap.png` (Figure 6.3):** $3 \times 3$ multi-horizon matrix (`Short-Term: 1–2 Years`, `Medium-Term: 3–5 Years`, `Long-Term: 5–10 Years`) across **Fiscal Stabilization**, **Workforce Retention & Wellbeing**, and **Age-Tech Scaling**.

## 8. Cross-Chapter Adherence Audit Summary

| Check | Status | Notes | 
| ----- | ----- | ----- | 
| **Ch. 5 Pipeline Reconciliation** | ✅ Verified | `dig_skills_series_break`, `hlth_rs_* / hlth_res` + WDI fallback provenance, `Derived_EU27_Mean*` tags, `Table 5.1` (`N = 54, 313`), `Table 5.2` (`N = 373, 407`), and `common_year_slice()` (`2020` nurses / `2022` doctors) are all synchronized. | 
| **LaTeX Math & Symbols** | ✅ Verified | All formulas use LaTeX syntax (`$` / `$$`) with no raw Unicode math characters. | 
| **Econometric Clustering & FE** | ✅ Verified | Ch. 2 (`istat_code + year`, 20 clusters), Ch. 3 (`iso3 + year`, 43 economies), Ch. 4 (`geo_code^nace_r2 + year` & `geo_code + year`), Ch. 5 (`geo_code + year`, `EU27_AVG` excluded). | 
| **Visual Theme & 600-DPI Export** | ✅ Verified | All chapters share `wb_style_theme.R`, `WB_COLORS`, `register_project_fonts_r(getwd())`, `save_wb_plot()`, and `wb_source_caption()` across all **43 figures**. | 
