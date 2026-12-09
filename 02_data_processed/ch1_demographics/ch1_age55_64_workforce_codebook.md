# Chapter 1.1 (Age 55–64 Ageing Workforce Study) Variable & Provenance Codebook

- **Dataset:** `02_data_processed/ch1_demographics/ch1_age55_64_workforce_panel.csv`
- **Script:** `05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py`
- **Retrieval Timestamp (UTC):** `2026-12-09T10:32:54Z`

| Variable Name | Institution / Database | Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `unit_level` | Marco Crapanzano Classification | `NUTS2_REGION / NATION` | Analytical unit tier (regional vs. national) | Category |
| `unit_id` | Administrative Identifier | `nuts2_code / iso3` | Region code (IT*) or ISO-3 country code | Code |
| `unit_name` | Official Label | `region_name / country_name` | Region or country name | String |
| `group_label` | Macro Grouping | `macro_area / bloc_group` | Italian macro-area or institutional country bloc | Category |
| `year` | Panel Time Index | `year` | Calendar observation year | Year |
| `total_pop` | Derived (Pyramid Panel) | `sum(pop_count)` | Total population across harmonized cohorts | Persons |
| `pop_15_64` | Derived (Pyramid Panel) | `sum(ages 15-64)` | Working-age cohort population (15-64) | Persons |
| `pop_55_64` | Derived (Pyramid Panel) | `sum(Y55-59, Y60-64)` | Late-career workforce age population (55-64) | Persons |
| `male_55_64` | Derived (Pyramid Panel) | `sum(55-64, M)` | Male population aged 55-64 | Persons |
| `female_55_64` | Derived (Pyramid Panel) | `sum(55-64, F)` | Female population aged 55-64 | Persons |
| `share_55_64_total_pct` | Derived | `pop_55_64 / total_pop * 100` | Share of total population aged 55-64 | Percent (%) |
| `share_55_64_working_pct` | Derived | `pop_55_64 / pop_15_64 * 100` | Late-career share within working-age population (15-64) | Percent (%) |
| `female_to_male_ratio_55_64` | Derived | `female_55_64 / male_55_64` | Female-to-male sex ratio at ages 55-64 | Ratio |
| `delta_share_55_64_10y_pp` | Derived (Cohort Shift) | `share_55_64_total_pct - lag(10y)` | 10-year change in 55-64 share of total population | Percentage points |
| `delta_share_55_64_working_10y_pp` | Derived (Cohort Shift) | `share_55_64_working_pct - lag(10y)` | 10-year change in 55-64 share of working-age (15-64) | Percentage points |
| `delta_fm_ratio_55_64_10y` | Derived (Cohort Shift) | `fm_55_64 - lag(fm_55_64, 10y)` | 10-year change in female-to-male ratio at ages 55-64 | Ratio delta |
| `source_dataset` | Provenance Tag | `Upstream dataset ID` | Upstream pyramid dataset supplying the observations | String |
| `retrieved_utc` | Pipeline Audit Metadata | `ISO-8601 UTC` | Timestamp when age 55-64 workforce study was generated | Timestamp |
