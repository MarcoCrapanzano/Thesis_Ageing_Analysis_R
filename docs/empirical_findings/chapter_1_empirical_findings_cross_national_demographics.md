# Chapter 1 Empirical Findings: Cross-National Demographic Structure & Ageing Significance

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch1_demographics/ch1_nations_pyramid_panel.csv`, `02_data_processed/ch1_demographics/ch1_demographic_significance_panel.csv`, `04_outputs/ch1_demographics/table_ch1_demographic_significance.md`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 1 establishes the baseline demographic scope and health-economic significance of population ageing across **51 study nations** in the `2025` latest available wave, spanning **22 EU & OECD** economies, **5 EU Only (Non-OECD)** economies, **16 OECD Only (Non-EU)** economies, and **8 Global Comparator** economies[cite: 22]. From a health-economics perspective, cross-national variation in chronological ageing (`65+`), oldest-old density (`80+`), old-age dependency, working-age support capacity, older-age sex ratios, and 10-year cohort shifts frames the fiscal, healthcare-delivery, and labor-supply pressures examined throughout the thesis[cite: 22].

Across all 51 nations in `2025`, the share of the population aged `65+` averages `18.08%` (`median = 20.30%`, `SD = 5.53 pp`, `IQR = 14.90%–21.80%`, range `3.1%` in Nigeria to `29.9%` in Japan), while the oldest-old (`80+`) share averages `4.59%` (`median = 4.90%`, `SD = 2.03 pp`, range `0.3%` in Nigeria to `10.6%` in Japan)[cite: 22]. Old-age dependency averages `28.07%` (`median = 31.10%`, `SD = 9.24 pp`, range `5.4%` in Nigeria to `50.9%` in Japan), corresponding to a median potential support ratio (`15–64 / 65+`) of `3.22` (`mean = 4.29`, `SD = 2.70`, range `1.97` in Japan to `18.36` in Nigeria)[cite: 22].

* **Extreme Ageing at the Top (`JPN`, `ITA`, `PRT`, `GRC`, `FIN`, `DEU`):** Japan (`JPN`, `29.9%` aged `65+`, `10.6%` aged `80+`, old-age dependency `50.9%`, support ratio `1.97`) and Italy (`ITA`, `25.0%` aged `65+`, `7.9%` aged `80+`, old-age dependency `39.6%`, support ratio `2.53`) rank first and second in overall `65+` and `80+` shares among all 51 study nations, followed by Portugal (`PRT`, `24.8%` `65+`, `7.2%` `80+`), Greece (`GRC`, `24.3%` `65+`, `7.6%` `80+`), Finland (`FIN`, `24.2%` `65+`, `6.3%` `80+`), and Germany (`DEU`, `23.7%` `65+`, `7.5%` `80+`)
* **Rapid 10-Year Pace in Late-Transition Economies (`KOR`, `POL`, `CHN`, `SVK`, `HRV`, `PRT`, `CAN`):** Over the 10-year `65+` shift window (`delta_share_65plus_10y_pp`, 51-nation `mean = +3.03 pp`, `median = +3.10 pp`, `SD = 1.22 pp`), Italy (`+3.1 pp`) and Japan (`+3.1 pp`) sit right at the cross-national median pace from already high starting levels, whereas the Republic of Korea (`KOR`, `+7.4 pp` to `20.3%` `65+`), Poland (`POL`, `+5.4 pp` to `20.7%`), China (`CHN`, `+4.9 pp` to `14.9%`), Slovak Republic (`SVK`, `+4.9 pp` to `19.0%`), Croatia (`HRV`, `+4.4 pp` to `23.5%`), Portugal (`PRT`, `+4.4 pp` to `24.8%`), and Canada (`CAN`, `+4.3 pp` to `20.3%`) experience much steeper decade-long expansions in the `65+` share
* **Demographic Dividend & Late-Stage Transition Comparators (`NGA`, `ZAF`, `IND`, `IDN`, `MEX`, `COL`):** Younger comparator economies retain broad working-age support ratios—such as Nigeria (`NGA`, `3.1%` `65+`, `0.3%` `80+`, dependency `5.4%`, support ratio `18.36`, 10y shift `+0.1 pp`), South Africa (`ZAF`, `6.8%` `65+`, dependency `10.2%`, support ratio `9.84`), India (`IND`, `7.4%` `65+`, dependency `10.8%`, support ratio `9.25`), Indonesia (`IDN`, `7.5%` `65+`, dependency `11.1%`, support ratio `9.04`), Mexico (`MEX`, `8.5%` `65+`, dependency `12.6%`, support ratio `7.93`), and Colombia (`COL`, `10.2%` `65+`, dependency `14.6%`, support ratio `6.85`)
* **Older-Age Sex Imbalance (`65+` F:M Ratio):** Across all 51 nations in `2025`, the `65+` female-to-male ratio averages `1.27` (`median = 1.22`, `SD = 0.15`, range `1.11` in Ireland to `1.68` in Lithuania and the Russian Federation), with Italy at `1.21` (equal to Japan and Portugal), reflecting female longevity advantages, historical male mortality differentials, and long-term-care demand skewed toward older women[cite: 22]

---

## 2. Data Provenance, Methodology & Indicator Framework

The cross-national empirical evidence is produced by the Chapter 1 demographic pipeline (`05_scripts/ch1_demographics/ch1_nations_pyramids_ingestion.py`, `ch1_other_demographic_study.py`) and visualized in R/`ragg` (`03_models/ch1_demographics/02_ch1_nations_pyramids_viz_1.0.0.R`, `03_ch1_other_demographic_study_1.0.0.R`) using Eurostat (`demo_pjan`) and World Bank WDI 5-year age-sex cohort series[cite: 22].

* **Analytical Unit & Coverage:** 51 sovereign/study nations (`NATION` tier) in the `2025` latest available wave, classified into four analytical macro-groups: `EU & OECD` (`n = 22`), `EU Only (Non-OECD)` (`n = 5`), `OECD Only (Non-EU)` (`n = 16`), and `Global Comparator` (`n = 8`)
* **Indicator Definitions:**
  * `share_65plus_pct`: Population aged `65+` as a percentage of total national population (`%`)
  * `share_80plus_pct`: Population aged `80+` (oldest-old) as a percentage of total national population (`%`)
  * `old_age_dependency_ratio`: Ratio of population aged `65+` to working-age population aged `15–64`, expressed as a percentage (`%`)
  * `potential_support_ratio_15_64_per_65plus`: Number of working-age persons (`15–64`) per older adult aged `65+` (`= 100 / old_age_dependency_ratio`)
  * `female_to_male_ratio_65plus`: Ratio of female to male population among individuals aged `65+`
  * `delta_share_65plus_10y_pp`: 10-year change in `share_65plus_pct` measured in percentage points (`pp`)
* **Missing-Data & Reproducibility Rule:** Missing waves or horizons are preserved as `NA` without silent interpolation, and all figures are exported at 600 DPI via `ragg` under a unified visual theme[cite: 22]

---

## 3. Macro-Group Summary & Complete 51-Nation Reference (`Table 1.1`, 2025 Wave)

### 3.1 Summary by Analytical Country Group (`2025`)

| Analytical Group | $n$ | Mean `65+` (%) | Median `65+` (%) | Mean `80+` (%) | Mean Old-Age Dep. (%) | Mean Support Ratio (`15–64 / 65+`) | Mean F:M `65+` | Mean 10y $\Delta$ `65+` (pp) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **EU & OECD** | `22` | `21.40` | `21.10` | `5.81` | `33.60` | `3.03` | `1.30` | `3.15` |
| **EU Only (Non-OECD)** | `5` | `20.22` | `20.60` | `4.74` | `31.20` | `3.32` | `1.33` | `2.80` |
| **OECD Only (Non-EU)** | `16` | `16.82` | `17.85` | `4.24` | `25.94` | `4.34` | `1.18` | `3.23` |
| **Global Comparator** | `8` | `10.16` | `9.50` | `1.81` | `15.16` | `8.27` | `1.33` | `2.40` |
| **All Study Nations** | **`51`** | **`18.08`** | **`20.30`** | **`4.59`** | **`28.07`** | **`4.29`** | **`1.27`** | **`3.03`** |

*Source:* Elaboration on `04_outputs/ch1_demographics/table_ch1_demographic_significance.md` (51 `NATION` rows, `2025` wave)[cite: 22].

### 3.2 Complete 51-Nation Demographic Significance Table (`2025`, Ordered by `65+` Share)

| Rank | Code | Country Name | Analytical Group | `65+` (%) | `80+` (%) | Old-Age Dep. (%) | Support Ratio (`15–64 / 65+`) | F:M `65+` | 10y $\Delta$ `65+` (pp) |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `1` | `JPN` | Japan | OECD Only (Non-EU) | `29.9` | `10.6` | `50.9` | `1.97` | `1.21` | `3.1` |
| `2` | `ITA` | Italy | EU & OECD | `25.0` | `7.9` | `39.6` | `2.53` | `1.21` | `3.1` |
| `3` | `PRT` | Portugal | EU & OECD | `24.8` | `7.2` | `39.8` | `2.51` | `1.21` | `4.4` |
| `4` | `GRC` | Greece | EU & OECD | `24.3` | `7.6` | `38.7` | `2.58` | `1.23` | `3.3` |
| `5` | `FIN` | Finland | EU & OECD | `24.2` | `6.3` | `39.3` | `2.54` | `1.23` | `4.0` |
| `6` | `DEU` | Germany | EU & OECD | `23.7` | `7.5` | `37.9` | `2.64` | `1.22` | `2.7` |
| `7` | `HRV` | Croatia | EU Only (Non-OECD) | `23.5` | `5.6` | `37.4` | `2.67` | `1.34` | `4.4` |
| `8` | `FRA` | France | EU & OECD | `22.5` | `6.3` | `36.7` | `2.73` | `1.22` | `3.7` |
| `9` | `SVN` | Slovenia | EU & OECD | `22.2` | `5.6` | `35.1` | `2.85` | `1.28` | `4.2` |
| `10` | `BGR` | Bulgaria | EU Only (Non-OECD) | `22.1` | `5.0` | `34.8` | `2.87` | `1.42` | `2.0` |
| `11` | `LVA` | Latvia | EU & OECD | `21.8` | `6.0` | `34.7` | `2.88` | `1.66` | `2.7` |
| `12` | `ESP` | Spain | EU & OECD | `21.6` | `6.5` | `32.8` | `3.04` | `1.24` | `3.1` |
| `13` | `EST` | Estonia | EU & OECD | `21.6` | `6.0` | `34.1` | `2.93` | `1.62` | `3.0` |
| `14` | `CZE` | Czechia | EU & OECD | `21.1` | `5.0` | `33.2` | `3.02` | `1.32` | `3.1` |
| `15` | `DNK` | Denmark | EU & OECD | `21.1` | `5.8` | `33.3` | `3.00` | `1.15` | `2.4` |
| `16` | `AUT` | Austria | EU & OECD | `21.1` | `6.3` | `32.5` | `3.08` | `1.23` | `2.6` |
| `17` | `HUN` | Hungary | EU & OECD | `21.0` | `4.9` | `32.5` | `3.08` | `1.48` | `3.1` |
| `18` | `BEL` | Belgium | EU & OECD | `20.9` | `5.7` | `33.0` | `3.03` | `1.19` | `2.8` |
| `19` | `SWE` | Sweden | EU & OECD | `20.9` | `6.3` | `33.5` | `2.98` | `1.15` | `1.2` |
| `20` | `NLD` | Netherlands | EU & OECD | `20.9` | `5.2` | `32.5` | `3.08` | `1.13` | `3.1` |
| `21` | `POL` | Poland | EU & OECD | `20.7` | `4.3` | `31.8` | `3.14` | `1.38` | `5.4` |
| `22` | `MLT` | Malta | EU Only (Non-OECD) | `20.6` | `5.2` | `31.0` | `3.22` | `1.26` | `2.3` |
| `23` | `LTU` | Lithuania | EU & OECD | `20.4` | `5.6` | `31.4` | `3.18` | `1.68` | `1.9` |
| `24` | `CHE` | Switzerland | OECD Only (Non-EU) | `20.4` | `6.0` | `31.6` | `3.17` | `1.18` | `2.6` |
| `25` | `KOR` | Korea, Rep. | OECD Only (Non-EU) | `20.3` | `4.9` | `29.3` | `3.42` | `1.27` | `7.4` |
| `26` | `CAN` | Canada | OECD Only (Non-EU) | `20.3` | `5.0` | `31.3` | `3.20` | `1.15` | `4.3` |
| `27` | `ROU` | Romania | EU Only (Non-OECD) | `20.0` | `4.4` | `31.1` | `3.21` | `1.43` | `2.9` |
| `28` | `GBR` | United Kingdom | OECD Only (Non-EU) | `19.7` | `5.4` | `31.1` | `3.22` | `1.16` | `1.9` |
| `29` | `NOR` | Norway | OECD Only (Non-EU) | `19.1` | `4.9` | `29.4` | `3.40` | `1.13` | `2.8` |
| `30` | `SVK` | Slovak Republic | EU & OECD | `19.0` | `3.8` | `29.0` | `3.45` | `1.39` | `4.9` |
| `31` | `USA` | United States | OECD Only (Non-EU) | `18.4` | `4.2` | `28.5` | `3.51` | `1.19` | `4.1` |
| `32` | `AUS` | Australia | OECD Only (Non-EU) | `18.1` | `4.7` | `28.2` | `3.55` | `1.13` | `3.2` |
| `33` | `NZL` | New Zealand | OECD Only (Non-EU) | `17.6` | `4.2` | `27.3` | `3.66` | `1.12` | `3.1` |
| `34` | `RUS` | Russian Federation | Global Comparator | `17.5` | `3.2` | `26.7` | `3.74` | `1.68` | `4.2` |
| `35` | `IRL` | Ireland | EU & OECD | `16.2` | `4.0` | `24.7` | `4.06` | `1.11` | `3.1` |
| `36` | `ISL` | Iceland | OECD Only (Non-EU) | `16.0` | `3.7` | `24.1` | `4.16` | `1.12` | `2.3` |
| `37` | `LUX` | Luxembourg | EU & OECD | `15.8` | `4.0` | `23.1` | `4.33` | `1.18` | `1.6` |
| `38` | `CHN` | China | Global Comparator | `14.9` | `2.6` | `21.5` | `4.66` | `1.27` | `4.9` |
| `39` | `CYP` | Cyprus | EU Only (Non-OECD) | `14.9` | `3.5` | `21.7` | `4.62` | `1.18` | `2.4` |
| `40` | `CHL` | Chile | OECD Only (Non-EU) | `14.6` | `3.4` | `21.2` | `4.72` | `1.17` | `3.3` |
| `41` | `CRI` | Costa Rica | OECD Only (Non-EU) | `12.7` | `2.7` | `18.5` | `5.41` | `1.19` | `4.0` |
| `42` | `ISR` | Israel | OECD Only (Non-EU) | `12.7` | `3.0` | `21.1` | `4.74` | `1.23` | `1.7` |
| `43` | `ARG` | Argentina | Global Comparator | `12.6` | `3.0` | `19.0` | `5.26` | `1.33` | `1.6` |
| `44` | `BRA` | Brazil | Global Comparator | `11.5` | `2.0` | `16.6` | `6.03` | `1.23` | `3.5` |
| `45` | `TUR` | Turkiye | OECD Only (Non-EU) | `10.6` | `1.9` | `15.4` | `6.47` | `1.27` | `2.9` |
| `46` | `COL` | Colombia | OECD Only (Non-EU) | `10.2` | `1.7` | `14.6` | `6.85` | `1.22` | `3.1` |
| `47` | `MEX` | Mexico | OECD Only (Non-EU) | `8.5` | `1.6` | `12.6` | `7.93` | `1.17` | `1.9` |
| `48` | `IDN` | Indonesia | Global Comparator | `7.5` | `1.1` | `11.1` | `9.04` | `1.32` | `1.5` |
| `49` | `IND` | India | Global Comparator | `7.4` | `1.1` | `10.8` | `9.25` | `1.17` | `1.9` |
| `50` | `ZAF` | South Africa | Global Comparator | `6.8` | `1.2` | `10.2` | `9.84` | `1.50` | `1.5` |
| `51` | `NGA` | Nigeria | Global Comparator | `3.1` | `0.3` | `5.4` | `18.36` | `1.13` | `0.1` |

*Source:* `04_outputs/ch1_demographics/table_ch1_demographic_significance.md` (all 51 `NATION` rows, `2025` wave)[cite: 22].

---

## 4. Visual & Comparative Evidence Across Cross-National Figures

* **Oldest Demographic Profiles (`fig_ch1_nations_oldest_profiles_pyramids.png`):** Highlights the six highest-`65+` study nations (`JPN` at `29.9%`, `ITA` at `25.0%`, `PRT` at `24.8%`, `GRC` at `24.3%`, `FIN` at `24.2%`, `DEU` at `23.7%`), showing contracted youth bases (`0–14`), large mid-to-older cohorts (`50–74`), and substantial oldest-old (`80+`) shares—especially in Japan (`10.6%`) and Italy (`7.9%`)
* **Youngest Demographic Profiles (`fig_ch1_nations_youngest_profiles_pyramids.png`):** Contrasts the six lowest-`65+` nations (`NGA` at `3.1%`, `ZAF` at `6.8%`, `IND` at `7.4%`, `IDN` at `7.5%`, `MEX` at `8.5%`, `COL` at `10.2%`), characterized by wide child/youth and young-adult cohorts and narrow `65+` crowns
* **Extended 18-Nation Transition Grid (`fig_ch1_nations_extended_18_pyramids.png`):** Orders 18 major EU, OECD, and global economies from `JPN` (`29.9%`) and `ITA` (`25.0%`) through intermediate/fast-aging economies (`KOR` at `20.3%`, `USA` at `18.4%`, `CHN` at `14.9%`, `BRA` at `11.5%`) down to `IND` (`7.4%`), illustrating staged demographic transitions across economies[cite: 15, 22]
* **Ageing Level vs. 10-Year Shift (`fig_ch1_ageing_pace_vs_level.png`):** Maps `share_65plus_pct` against `delta_share_65plus_10y_pp` across all 51 nations, distinguishing high-stock/steady-pace economies (`JPN`, `ITA`, `DEU`, `SWE`) from high-pace/mid-stock risers (`KOR` at `+7.4 pp`, `POL` at `+5.4 pp`, `CHN` and `SVK` at `+4.9 pp`) and low-stock/low-pace nations (`NGA` at `+0.1 pp`, `IDN` and `ZAF` at `+1.5 pp`)[cite: 13, 22]

---

## 5. Strategic Synthesis & Bridge to Regional & Workforce Evidence

Cross-national evidence shows that Italy's `25.0%` `65+` share and `7.9%` `80+` share already place heavy structural pressure on its working-age support ratio (`2.53`), while fast-aging peers such as Korea (`+7.4 pp`) and Poland (`+5.4 pp`) illustrate how quickly dependency burdens can shift[cite: 22]. These national benchmarks set up the sub-national regional analysis across Italian NUTS-2 territories and the `55–64` late-career workforce study[cite: 22].