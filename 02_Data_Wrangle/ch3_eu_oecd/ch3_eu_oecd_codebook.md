# Chapter 3 Macro-Panel Variable & Source Provenance Codebook

- **Dataset:** `02_Data_Wrangle/ch3_eu_oecd/ch3_eu_oecd_macro_panel.csv`
- **Generator Script:** `05_Scripts/ch3_eu_oecd/01_ch3_eu_oecd_macro_ingestion_1.0.5.py`
- **Retrieval Timestamp (UTC):** `2026-12-05T18:53:41Z`
- **Coverage:** 43 EU-27 and OECD-38 economies, 2000–2024

| Variable Name | Institution / Database | Exact Indicator Code | Description | Unit |
| :--- | :--- | :--- | :--- | :--- |
| `iso3` | ISO 3166-1 alpha-3 | `ISO3` | Country identifier code | Identifier |
| `country_name` | World Bank Economy Metadata | `wb.economy.list()` | Official country name | String |
| `year` | Panel Time Index | `2000-2024` | Calendar observation year | Year |
| `bloc_group` | Marco Crapanzano Classification | `EU_27 / OECD_38` | Institutional membership category | Category |
| `is_eu27` | European Union | `EU-27` | Boolean indicator for EU-27 member state | Boolean |
| `is_oecd` | OECD | `OECD-38` | Boolean indicator for OECD member state | Boolean |
| `pop_total` | World Bank WDI | `SP.POP.TOTL` | Total population | Persons |
| `birth_rate_crude` | World Bank WDI | `SP.DYN.CBRT.IN` | Birth rate, crude | Per 1,000 people |
| `death_rate_crude` | World Bank WDI | `SP.DYN.CDRT.IN` | Death rate, crude | Per 1,000 people |
| `pop_working_age_pct` | World Bank WDI | `SP.POP.1564.TO.ZS` | Population ages 15-64 (% of total) | Percent (%) |
| `pop_retired_65plus_pct` | World Bank WDI | `SP.POP.65UP.TO.ZS` | Population ages 65 and above (% of total) | Percent (%) |
| `pop_under_work_age_pct` | World Bank WDI | `SP.POP.0014.TO.ZS` | Population ages 0-14 (% of total) | Percent (%) |
| `dependency_ratio_total` | World Bank WDI | `SP.POP.DPND` | Age dependency ratio (% of working-age population) | Percent (%) |
| `dependency_ratio_old_age` | World Bank WDI | `SP.POP.DPND.OL` | Age dependency ratio, old (% of working-age population) | Percent (%) |
| `gdp_current_usd` | World Bank WDI | `NY.GDP.MKTP.CD` | Gross Domestic Product (current US$) | Current USD |
| `gdp_per_capita_ppp_const` | World Bank WDI | `NY.GDP.PCAP.PP.KD` | GDP per capita, PPP (constant 2021 international $) | Constant 2021 Intl $ |
| `central_gov_debt_pct_gdp` | World Bank WDI | `GC.DOD.TOTL.GD.ZS` | Central government debt, total (% of GDP) | Percent of GDP (%) |
| `imf_gen_gov_debt_pct_gdp` | IMF World Economic Outlook (WEO) | `GGXWDG_NGDP` | General government gross debt (% of GDP) | Percent of GDP (%) |
| `debt_to_gdp_harmonized` | IMF WEO & World Bank WDI | `GGXWDG_NGDP / GC.DOD.TOTL.GD.ZS` | Harmonized sovereign debt (% of GDP; IMF primary, WB fallback) | Percent of GDP (%) |
| `debt_source_provenance` | Marco Crapanzano Audit Metadata | `Provenance Tag` | Exact institutional source for debt_to_gdp_harmonized per row | String |
| `life_expectancy_birth` | World Bank WDI | `SP.DYN.LE00.IN` | Life expectancy at birth, total | Years |
| `healthy_life_expectancy_hale` | WHO Global Health Observatory (GHO) | `WHOSIS_000002` | Healthy life expectancy (HALE) at birth, both sexes | Years |
| `infant_mortality_rate` | World Bank WDI | `SP.DYN.IMRT.IN` | Mortality rate, infant | Per 1,000 live births |
| `adult_mortality_male` | World Bank WDI | `SP.DYN.AMRT.MA` | Mortality rate, adult, male (ages 15-60) | Per 1,000 male adults |
| `adult_mortality_female` | World Bank WDI | `SP.DYN.AMRT.FE` | Mortality rate, adult, female (ages 15-60) | Per 1,000 female adults |
| `infant_low_birthweight_pct` | World Bank WDI | `SH.STA.BRTW.ZS` | Low-birthweight babies (% of births) | Percent (%) |
| `chronic_ncd_mortality_30_70_pct` | World Bank WDI / WHO | `SH.DYN.NCOM.ZS` | Mortality from CVD, cancer, diabetes or CRD between exact ages 30 and 70 | Percent (%) |
| `eu_chronic_morbidity_pct` | Eurostat EU-SILC | `hlth_silc_04` | People having a long-standing illness or health problem (16+, total) | Percent (%) |
| `eu_healthy_life_years_birth` | Eurostat Health Expectancy | `hlth_hlye (HLY_0)` | Healthy life years in absolute value at birth, total | Years |
| `years_lived_with_morbidity_proxy` | Derived (World Bank WDI & WHO GHO) | `SP.DYN.LE00.IN - WHOSIS_000002` | Expected years lived in suboptimal health (LE minus HALE) | Years |
| `healthy_life_share_pct` | Derived (WHO GHO & World Bank WDI) | `(WHOSIS_000002 / SP.DYN.LE00.IN) * 100` | Share of total life expectancy spent in full health | Percent (%) |
| `gdp_pc_growth_pct` | Derived (World Bank WDI) | `pct_change(NY.GDP.PCAP.PP.KD)` | Annual real GDP per capita growth rate (PPP constant) | Percent (%) |
