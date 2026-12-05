# Chapter 4 Workforce Ageing (Sectoral & Cross-National) Variable Codebook

- **Dataset:** `02_Data_Wrangle/ch4_workforce_ageing/ch4_workforce_panel.csv`
- **Generator Script:** `05_Scripts/ch4_workforce_ageing/01_ch4_workforce_ageing_ingestion_1.0.0.py`
- **Retrieval Timestamp (UTC):** `2026-12-05T18:54:26Z`
- **Coverage:** Italy, EU-27/EEA & OECD Comparators across NACE Rev. 2 Sectors, 2005–2024

| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `geo_code` | Eurostat / Master Registry | `ISO-2 / Eurostat geo` | 2-letter country / territory code | Identifier |
| `iso3_code` | Master Country Registry | `ISO-3166 alpha-3` | 3-letter country code | Identifier |
| `country_name` | Master Country Registry | `Country Name` | Standardized country name | String |
| `group_category` | Marco Crapanzano Classification | `Policy Cohort` | Country group (Italy, EU & OECD, OECD Only) | Category |
| `nace_r2` | Eurostat NACE Rev. 2 | `NACE_R2` | Economic activity code (TOTAL, C, F, G, J, O, P, Q) | Code |
| `sector_name` | Eurostat NACE Rev. 2 Label | `Sector Label` | Human-readable NACE Rev. 2 sector name | String |
| `year` | Panel Time Index | `2005–2024` | Calendar observation year | Year |
| `emp_total_ths` | Eurostat LFS | `lfsa_egan2 (TOTAL, Y15-74, THS_PER)` | Total employment in sector/country (ages 15–74) | Thousand persons |
| `emp_55_64_ths` | Eurostat LFS | `lfsa_egan2 (Y55-64, THS_PER)` | Older-worker employment aged 55–64 in sector/country | Thousand persons |
| `emp_65plus_ths` | Eurostat LFS | `lfsa_egan2 (Y_GE65, THS_PER)` | Senior employment aged 65+ in sector/country | Thousand persons |
| `mature_workforce_share_pct` | Derived (Eurostat LFS) | `((emp_55_64_ths + emp_65plus_ths) / emp_total_ths) * 100` | Share of sectoral/national employment aged 55 and older | Percent (%) |
| `senior_65plus_share_pct` | Derived (Eurostat LFS) | `(emp_65plus_ths / emp_total_ths) * 100` | Share of sectoral/national employment aged 65 and older | Percent (%) |
| `older_emp_rate_55_64_pct` | Eurostat LFS | `lfsi_emp_a (Y55-64, TOTAL, PC_POP)` | National employment rate of older workers aged 55–64 | Percent (%) |
| `older_emp_rate_60_64_pct` | Eurostat LFS | `lfsa_ergan (Y60-64, TOTAL, PC_POP)` | National employment rate of late-career workers aged 60–64 | Percent (%) |
| `training_rate_55_64_pct` | Eurostat Adult Learning | `trng_lfse_01 (Y55-64, TOTAL, PC)` | Participation rate in education & training (last 4 weeks), ages 55–64 | Percent (%) |
| `training_rate_25_54_pct` | Eurostat Adult Learning | `trng_lfse_01 (Y25-54, TOTAL, PC)` | Participation rate in education & training (last 4 weeks), ages 25–54 | Percent (%) |
| `older_training_gap_pp` | Derived (Eurostat) | `training_rate_25_54_pct - training_rate_55_64_pct` | Prime-age minus older-worker (55–64) training participation gap | Percentage points |
