# Chapter 1.1 (Demographic Significance & Cohort Study) Codebook

- **Dataset:** `02_data_processed/ch1_demographics/ch1_demographic_significance_panel.csv`
- **Script:** `05_scripts/ch1_demographics/ch1_other_demographic_study.py`
- **Retrieval Timestamp (UTC):** `2026-12-09T10:32:54Z`

| Variable Name | Institution / Database | Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `unit_level` | Marco Crapanzano Classification | `NUTS2_REGION / NATION` | Analytical unit tier (regional vs. national) | Category |
| `unit_id` | Administrative Identifier | `nuts2_code / iso3` | Region code (IT*) or ISO-3 country code | Code |
| `unit_name` | Official Label | `region_name / country_name` | Region or country name | String |
| `group_label` | Macro Grouping | `macro_area / bloc_group` | Italian macro-area or institutional country bloc | Category |
| `year` | Panel Time Index | `year` | Calendar observation year | Year |
| `total_pop` | Derived (Pyramid Panel) | `sum(pop_count)` | Total population across cohorts | Persons |
| `pop_15_64` | Derived (Pyramid Panel) | `sum(ages 15-64)` | Working-age cohort population (15-64) | Persons |
| `pop_65plus` | Derived (Pyramid Panel) | `sum(ages 65+)` | Older-adult cohort population (65+) | Persons |
| `pop_80plus` | Derived (Pyramid Panel) | `sum(ages 80+)` | Oldest-old cohort population (80+) | Persons |
| `share_65plus_pct` | Derived | `pop_65plus / total_pop * 100` | Share of population aged 65+ | Percent (%) |
| `share_80plus_pct` | Derived | `pop_80plus / total_pop * 100` | Share of population aged 80+ (oldest-old) | Percent (%) |
| `oldest_old_share_of_65plus_pct` | Derived | `pop_80plus / pop_65plus * 100` | Share of the 65+ population aged 80 and older | Percent (%) |
| `old_age_dependency_ratio` | Derived | `pop_65plus / pop_15_64 * 100` | Old-age dependency ratio (65+ per 100 aged 15-64) | Percent (%) |
| `potential_support_ratio_15_64_per_65plus` | Derived | `pop_15_64 / pop_65plus` | Working-age persons (15-64) per older adult (65+) | Ratio |
| `female_to_male_ratio_65plus` | Derived | `female_65plus / male_65plus` | Female-to-male sex ratio at ages 65+ | Ratio |
| `female_to_male_ratio_80plus` | Derived | `female_80plus / male_80plus` | Female-to-male sex ratio at ages 80+ | Ratio |
| `delta_share_65plus_10y_pp` | Derived (Cohort Shift) | `share_65plus_pct - lag(share_65plus_pct, 10y)` | 10-year change in 65+ population share | Percentage points |
| `delta_share_80plus_10y_pp` | Derived (Cohort Shift) | `share_80plus_pct - lag(share_80plus_pct, 10y)` | 10-year change in 80+ population share | Percentage points |
| `delta_support_ratio_10y` | Derived (Cohort Shift) | `support_ratio - lag(support_ratio, 10y)` | 10-year change in potential support ratio (15-64 / 65+) | Ratio delta |
| `source_dataset` | Provenance Tag | `Upstream dataset ID` | Upstream pyramid dataset(s) used | String |
| `retrieved_utc` | Pipeline Audit Metadata | `ISO-8601 UTC` | Timestamp when derived study was generated | Timestamp |
