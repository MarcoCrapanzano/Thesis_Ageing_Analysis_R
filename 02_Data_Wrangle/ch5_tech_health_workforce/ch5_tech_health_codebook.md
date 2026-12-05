# Chapter 5 Technological & Healthcare Workforce Ageing Variable Codebook

- **Dataset:** `02_Data_Wrangle/ch5_tech_health_workforce/ch5_tech_health_panel.csv`
- **Generator Script:** `05_Scripts/ch5_tech_health_workforce/01_ch5_tech_health_workforce_ingestion_1.0.0.py`
- **Retrieval Timestamp (UTC):** `2026-12-05T15:14:24Z`
- **Coverage:** Italy, EU-27/EEA & OECD Comparators, 2010–2024

| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `geo_code` | Eurostat / Master Registry | `ISO-2 / Eurostat geo` | 2-letter country / territory code | Identifier |
| `iso3_code` | Master Country Registry | `ISO-3166 alpha-3` | 3-letter country code | Identifier |
| `country_name` | Master Country Registry | `Country Name` | Standardized country name | String |
| `group_category` | Marco Crapanzano Classification | `Policy Cohort` | Country group (Italy, EU & OECD, OECD Only) | Category |
| `year` | Panel Time Index | `2010–2024` | Calendar observation year | Year |
| `dig_skills_55_74_pct` | Eurostat Digital Society | `isoc_sk_dskl_i21 (Y55_74, I_DSK2_BAB, PC_IND)` | Individuals aged 55–74 with basic or above basic digital skills | Percent (%) |
| `dig_skills_25_54_pct` | Eurostat Digital Society | `isoc_sk_dskl_i21 (Y25_54, I_DSK2_BAB, PC_IND)` | Individuals aged 25–54 with basic or above basic digital skills | Percent (%) |
| `digital_age_gap_pp` | Derived (Eurostat Digital Society) | `dig_skills_25_54_pct - dig_skills_55_74_pct` | Prime-age minus older-adult (55–74) digital skills gap | Percentage points |
| `nurses_per_100k` | Eurostat Health Care Resources | `hlth_rs_prsns (P_HTHAB)` | Practicing nurses per 100,000 inhabitants | Per 100,000 pop. |
| `hospital_beds_per_100k` | Eurostat Health Care Resources | `hlth_rs_bdsrg (P_HTHAB, HBEDT)` | Available hospital beds per 100,000 inhabitants | Per 100,000 pop. |
| `older_emp_rate_55_64_pct` | Eurostat LFS | `lfsi_emp_a (Y55-64, TOTAL, PC_POP)` | Employment rate of older workers aged 55–64 | Percent (%) |
| `training_rate_55_64_pct` | Eurostat Adult Learning | `trng_lfse_01 (Y55-64, TOTAL, PC)` | Participation rate in education & training (last 4 weeks), ages 55–64 | Percent (%) |
