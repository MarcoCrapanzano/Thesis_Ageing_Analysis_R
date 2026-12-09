# Chapter 1.1 (Study Nations Pyramids) Variable & Provenance Codebook

- **Dataset:** `02_data_processed/ch1_demographics/ch1_nations_pyramid_panel.csv`
- **Ingestion Script:** `05_scripts/ch1_demographics/ch1_nations_pyramids_ingestion.py`
- **Retrieval Timestamp (UTC):** `2026-12-09T10:32:36Z`
- **Coverage:** Study nations (`2000–2025`)

| Variable Name | Institution / Database | Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `iso3` | ISO 3166-1 alpha-3 | `ISO3` | Country identifier code | Code |
| `country_name` | World Bank Economy Metadata | `wb.economy.list()` | Official country or economy name | String |
| `bloc_group` | Marco Crapanzano Classification | `EU_27 / OECD_38 / Global` | Institutional membership grouping | Category |
| `is_eu27` | European Union | `EU-27` | Boolean indicator for EU-27 member state | Boolean |
| `is_oecd` | OECD | `OECD-38` | Boolean indicator for OECD member state | Boolean |
| `year` | Panel Time Index | `TIME_PERIOD / time` | Calendar observation year | Year |
| `sex_code` | Demographic Dimension | `M / F` | Sex code (M = Male, F = Female) | Code |
| `sex_label` | Harmonized Label | `Male / Female` | Human-readable sex label | String |
| `age_code` | Demographic Dimension | `age / WDI 5Y` | Age bracket code (Y_LT5 through Y85_MAX or Y80_MAX) | Code |
| `age_label` | Harmonized Age Band | `0-4 ... 85+` | Display label for age bracket | String |
| `age_order` | Ordinal Cohort Index | `1..18` | Bottom-to-top cohort ordering index for pyramid plots | Integer |
| `pop_count` | Eurostat / World Bank WDI | `demo_pjan / SP.POP.*.5Y` | Cohort population headcount by country, year, sex, and age | Persons |
| `total_pop_country_year` | Derived | `sum(pop_count)` | Total country population across harmonized age bands and sexes | Persons |
| `pop_share_pct` | Derived | `(pop_count / total_pop_country_year) * 100` | Cohort share of total country population | Percent (%) |
| `pyramid_share_pct` | Derived (Pyramid Axis) | `-pop_share_pct (M), +pop_share_pct (F)` | Signed share for left/right demographic pyramid plotting | Percent (%) |
| `share_65plus_pct` | Derived | `pop_65plus / total_pop_country_year * 100` | Share of population aged 65 and older | Percent (%) |
| `share_80plus_pct` | Derived | `pop_80plus / total_pop_country_year * 100` | Share of population aged 80 and older (oldest-old) | Percent (%) |
| `old_age_dependency_ratio` | Derived | `(pop_65plus / pop_15_64) * 100` | Ratio of population 65+ to working-age population 15-64 | Percent (%) |
| `female_to_male_ratio_65plus` | Derived | `female_65plus / male_65plus` | Female-to-male ratio among population aged 65+ | Ratio |
| `source_dataset` | Provenance Tag | `Eurostat / WB WDI` | Primary source dataset supplying the observation | String |
| `retrieved_utc` | Pipeline Audit Metadata | `ISO-8601 UTC` | Timestamp when raw data were retrieved | Timestamp |
