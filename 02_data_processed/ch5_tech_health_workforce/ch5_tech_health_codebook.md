# Chapter 5 Technological & Healthcare Workforce Ageing Variable Codebook

- **Dataset:** `02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`
- **Generator Script:** `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py`
- **Retrieval Timestamp (UTC):** `2026-12-23T17:41:52Z`
- **Coverage:** Italy, Germany, United States, Japan, France, EU-27 Average & comparators, 2010–2024

| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `geo_code` | Eurostat / Master Registry | `ISO-2 / Eurostat geo` | 2-letter country / aggregate code | Identifier |
| `iso3_code` | Master Country Registry | `ISO-3166 alpha-3` | 3-letter country / aggregate code | Identifier |
| `country_name` | Master Country Registry | `Country Name` | Standardized country or benchmark name | String |
| `group_category` | Marco Crapanzano Classification | `Policy Cohort` | Focus Cohort, EU & OECD, OECD Only, EU Only, Benchmark Aggregate | Category |
| `is_eu27` | European Union | `EU-27` | Boolean flag for EU-27 member state | Boolean |
| `is_focus_6` | Thesis Benchmark Selection | `ITA/DEU/USA/JPN/FRA/EU27_AVG` | Boolean flag for Chapter 5 core 6-unit comparison | Boolean |
| `year` | Panel Time Index | `2010–2024` | Calendar observation year | Year |
| `dig_skills_series_break` | Eurostat Digital Society | `isoc_sk_dskl_i21 (2021+)` | Flags DigComp 2.0 break (pre_2021_legacy_break vs post_2021_digcomp_2_0) | Flag |
| `dig_skills_55_74_pct` | Eurostat Digital Society | `isoc_sk_dskl_i21 (Y55_74, I_DSK2_BAB, PC_IND)` | Individuals aged 55–74 with basic or above basic digital skills | Percent (%) |
| `dig_skills_25_54_pct` | Eurostat Digital Society | `isoc_sk_dskl_i21 (Y25_54, I_DSK2_BAB, PC_IND)` | Individuals aged 25–54 with basic or above basic digital skills | Percent (%) |
| `digital_age_gap_pp` | Derived (Eurostat Digital Society) | `dig_skills_25_54_pct - dig_skills_55_74_pct` | Prime-age minus older-adult (55–74) digital skills gap | Percentage points |
| `nurses_per_100k` | Eurostat / World Bank WDI | `hlth_rs_prsns / hlth_res / SH.MED.NUMW.P3*100` | Practicing nurses (or WDI fallback) per 100,000 pop. | Per 100,000 pop. |
| `doctors_per_100k` | Eurostat / World Bank WDI | `hlth_rs_prsrg / hlth_res / SH.MED.PHYS.ZS*100` | Practicing physicians / doctors per 100,000 inhabitants | Per 100,000 pop. |
| `fertility_rate_tfr` | World Bank WDI / Eurostat | `SP.DYN.TFRT.IN / demo_frate` | Total fertility rate (births per woman) | Births per woman |
| `hospital_beds_per_100k` | Eurostat Health Care Resources | `hlth_rs_bdsrg / hlth_res (P_HTHAB, HBEDT)` | Available hospital beds per 100,000 inhabitants | Per 100,000 pop. |
| `older_emp_rate_55_64_pct` | Eurostat LFS | `lfsi_emp_a (Y55-64, TOTAL, PC_POP)` | Employment rate of older workers aged 55–64 | Percent (%) |
| `training_rate_55_64_pct` | Eurostat Adult Learning | `trng_lfse_01 (Y55-64, TOTAL, PC)` | Participation rate in education & training (last 4 weeks), ages 55–64 | Percent (%) |
