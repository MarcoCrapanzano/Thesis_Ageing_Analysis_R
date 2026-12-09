# Chapter 1.1 (Italy NUTS-2 Pyramids) Variable & Provenance Codebook

- **Dataset:** `02_data_processed/ch1_demographics/ch1_italy_pyramid_panel.csv`
- **Ingestion Script:** `05_scripts/ch1_demographics/ch1_italy_pyramids_ingestion.py`
- **Retrieval Timestamp (UTC):** `2026-12-09T10:32:33Z`
- **Coverage:** Italian NUTS-2 regions (`1990–2025`)

| Variable Name | Institution / Database | Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `nuts2_code` | Eurostat / ISTAT NUTS 2021 | `geo` | NUTS-2 regional code for Italy | Code |
| `region_name` | Eurostat / ISTAT Metadata | `NUTS-2 Label` | Official Italian region / autonomous province name | String |
| `macro_area` | Marco Crapanzano Classification | `NUTS-1 Macro-Area` | North-West, North-East, Center, or South & Islands | Category |
| `year` | Panel Time Index | `TIME_PERIOD` | Reference year (1 January population stock) | Year |
| `sex_code` | Eurostat Dimension | `sex (M / F)` | Sex code (M = Male, F = Female) | Code |
| `sex_label` | Harmonized Label | `Male / Female` | Human-readable sex label | String |
| `age_code` | Eurostat Dimension | `age` | 5-year age bracket code (Y_LT5 through Y85_MAX) | Code |
| `age_label` | Harmonized Age Band | `0-4 ... 85+` | Display label for 5-year age bracket | String |
| `age_order` | Ordinal Cohort Index | `1..18` | Bottom-to-top cohort ordering index for pyramids | Integer |
| `pop_count` | Eurostat / ISTAT | `demo_r_pjangroup (NR)` | Population headcount by region, year, sex, and age band | Persons |
| `total_pop_region_year` | Derived (Eurostat) | `sum(pop_count)` | Total regional population across all age bands and sexes | Persons |
| `pop_share_pct` | Derived (Eurostat) | `(pop_count / total_pop_region_year) * 100` | Cohort share of total regional population | Percent (%) |
| `pyramid_share_pct` | Derived (Pyramid Axis) | `-pop_share_pct (M), +pop_share_pct (F)` | Signed percentage share for left/right pyramid plotting | Percent (%) |
| `share_65plus_pct` | Derived (Eurostat) | `pop_65plus / total_pop_region_year * 100` | Regional share aged 65 and older | Percent (%) |
| `share_80plus_pct` | Derived (Eurostat) | `pop_80plus / total_pop_region_year * 100` | Regional share aged 80 and older (oldest-old) | Percent (%) |
| `old_age_dependency_ratio` | Derived (Eurostat) | `(pop_65plus / pop_15_64) * 100` | Ratio of population 65+ to working-age 15-64 | Percent (%) |
| `female_to_male_ratio_65plus` | Derived (Eurostat) | `female_65plus / male_65plus` | Female-to-male ratio among population aged 65+ | Ratio |
| `source_dataset` | Eurostat Provenance | `Dataset ID` | Eurostat dataset queried for the observation | String |
| `retrieved_utc` | Pipeline Audit Metadata | `ISO-8601 UTC` | Timestamp when raw data were retrieved | Timestamp |
