# Chapter 2 Italy Regional & Workforce Ageing Variable Codebook

- **Dataset:** `02_Data_Wrangle/ch2_italy_regional/ch2_italy_regional_panel.csv`
- **Generator Script:** `05_Scripts/ch2_italy_regional/01_ch2_italy_regional_ingestion_1.0.1.py`
- **Retrieval Timestamp (UTC):** `2026-12-05T18:48:24Z`
- **Coverage:** 20 Italian Regions (`ISTAT 01–20` / `NUTS-2`), 2002–2024

| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `istat_code` | ISTAT Territorial Classification | `COD_REG (01–20)` | Official 2-digit ISTAT regional code | Identifier |
| `nuts2_code` | Eurostat NUTS-2 Classification | `NUTS 2021 (IT*)` | European NUTS-2 territorial code (Trentino-Alto Adige merged) | Identifier |
| `region_name` | ISTAT / Marco Crapanzano Registry | `REGIONE` | Official Italian region name | String |
| `macro_area` | ISTAT Geographical Ripartizione | `RIPARTIZIONE` | Macro-area (North-West, North-East, Center, South & Islands) | Category |
| `is_mezzogiorno` | Marco Crapanzano Classification | `Mezzogiorno Dummy` | Boolean indicator for Southern & Insular Italy (Regions 13–20) | Boolean |
| `year` | Panel Time Index | `2002–2024` | Calendar observation year | Year |
| `old_age_index` | Eurostat Regional / ISTAT Demo | `demo_r_pjanind2 (PC_Y65_MAX / PC_Y0_14)` | Population aged 65+ per 100 persons aged 0–14 (Indice di vecchiaia) | Ratio (per 100) |
| `old_age_dependency_pct` | Eurostat Regional / ISTAT Demo | `demo_r_pjanind2 (DEPRATIO3)` | Population aged 65+ as % of working-age population 15–64 | Percent (%) |
| `pop_65plus_share_pct` | Eurostat Regional / ISTAT Demo | `demo_r_pjanind2 (PC_Y65_MAX)` | Share of regional population aged 65 and over | Percent (%) |
| `median_age_years` | Eurostat Regional / ISTAT Demo | `demo_r_pjanind2 (MEDAGEPOP)` | Median age of regional population | Years |
| `life_expectancy_birth` | Eurostat Regional / ISTAT Demo | `demo_r_mlifexp (YR, T, Y_LT1)` | Regional life expectancy at birth, both sexes | Years |
| `lf_15_24_ths` | Eurostat Regional LFS / ISTAT | `lfst_r_lfp2act (Y15-24, T, THS_PER)` | Active labor force aged 15–24 (youth entry cohort) | Thousand persons |
| `lf_25_54_ths` | Derived (Eurostat Regional LFS / ISTAT) | `sum(lfst_r_lfp2act Y25-34, Y35-44, Y45-54; T, THS_PER)` | Active labor force aged 25–54 (prime-age cohort) | Thousand persons |
| `lf_55_64_ths` | Eurostat Regional LFS / ISTAT | `lfst_r_lfp2act (Y55-64, T, THS_PER)` | Active labor force aged 55–64 (pre-retirement cohort) | Thousand persons |
| `lf_65plus_ths` | Eurostat Regional LFS / ISTAT | `lfst_r_lfp2act (Y_GE65, T, THS_PER)` | Active labor force aged 65+ (post-retirement active cohort) | Thousand persons |
| `lf_total_15plus_ths` | Derived (Eurostat Regional LFS / ISTAT) | `sum(lf_15_24_ths:lf_65plus_ths)` | Total active labor force aged 15+ summed across disjoint cohorts | Thousand persons |
| `mature_workforce_share_55plus_pct` | Derived (Eurostat Regional LFS / ISTAT) | `((lf_55_64_ths + lf_65plus_ths) / lf_total_15plus_ths) * 100` | Share of total regional labor force aged 55 and older | Percent (%) |
| `workforce_replacement_ratio` | Derived (Eurostat Regional LFS / ISTAT) | `(lf_15_24_ths / lf_55_64_ths) * 100` | Youth labor-force entrants (15–24) per 100 pre-retirement workers (55–64) | Ratio (per 100) |
| `act_rate_55_64_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfp2actrt (Y55-64, T, PC)` | Labor force participation (activity) rate aged 55–64 | Percent (%) |
| `act_rate_65plus_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfp2actrt (Y_GE65, T, PC)` | Labor force participation (activity) rate aged 65+ | Percent (%) |
| `emp_rate_55_64_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfe2emprt (Y55-64, T, PC)` | Employment rate of older workers aged 55–64, total | Percent (%) |
| `emp_rate_55_64_male_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfe2emprt (Y55-64, M, PC)` | Employment rate of older male workers aged 55–64 | Percent (%) |
| `emp_rate_55_64_female_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfe2emprt (Y55-64, F, PC)` | Employment rate of older female workers aged 55–64 | Percent (%) |
| `emp_rate_65plus_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfe2emprt (Y_GE65, T, PC)` | Employment rate of seniors aged 65 and older | Percent (%) |
| `emp_rate_20_64_pct` | Eurostat Regional LFS / ISTAT | `lfst_r_lfe2emprt (Y20-64, T, PC)` | Headline regional employment rate aged 20–64 | Percent (%) |
| `older_worker_gender_gap_pct` | Derived (Eurostat Regional LFS / ISTAT) | `emp_rate_55_64_male_pct - emp_rate_55_64_female_pct` | Male minus female employment rate gap among older workers (55–64) | Percentage points |
| `older_worker_emp_gap_pct` | Derived (Eurostat Regional LFS / ISTAT) | `emp_rate_20_64_pct - emp_rate_55_64_pct` | Employment rate gap between core working age (20–64) and older cohort (55–64) | Percentage points |
| `lifelong_learning_25_64_pct` | Eurostat Regional Education / ISTAT | `trng_lfse_04 (Y25-64, T, PC)` | Participation rate in education and training (last 4 weeks), ages 25–64 | Percent (%) |
| `regional_gdp_pc_pps` | Eurostat Regional Accounts / ISTAT | `nama_10r_2gdp (PPS_EU27_2020_HAB)` | Regional GDP per capita in Purchasing Power Standards | PPS per inhabitant |
| `hospital_beds_per_100k` | Eurostat Health Regional / Min. Salute | `hlth_rs_bdsrg (P_HTHAB, HBEDT)` | Available hospital beds per 100,000 inhabitants | Per 100,000 pop. |
