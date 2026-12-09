# Chapter 1 Empirical Findings: Late-Career Workforce Cohort (Ages 55–64) Across Nations and Italian Regions

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Degree Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch1_demographics/ch1_age55_64_workforce_panel.csv`, `04_outputs/ch1_demographics/table_ch1_age55_64_workforce.md`)

---

## 1. Executive Synthesis & Thesis Alignment

To anchor the thesis's workforce focus in Chapter 1, the `55–64` age bracket (`Y55-59` + `Y60-64`) is evaluated across **51 study nations** and **21 Italian NUTS-2 regional/autonomous-province units** in the `2025` latest wave[cite: 21]. In health economics, individuals aged `55–64` represent the critical pre-retirement late-career cohort: rising chronic morbidity, musculoskeletal/cognitive job strain, caregiving obligations, and skill/digital obsolescence interact directly with pension age rules, retention rates, and healthcare staffing capacity[cite: 21, 23].

* **Cross-National `55–64` Distribution (`N = 51` Nations, 2025):** Across all 51 study nations, the `55–64` share of total population averages `12.27%` (`median = 12.51%`, `SD = 2.30 pp`, range `4.19%` in Nigeria to `16.35%` in Korea, Rep.), and the `55–64` share of the `15–64` working-age population averages `18.93%` (`median = 19.24%`, `SD = 3.73 pp`, range `7.42%` in Nigeria to `25.44%` in Germany). The highest `55–64` total-population shares appear in the Republic of Korea (`KOR`, `16.3%`, `23.5%` of `15–64`), Germany (`DEU`, `15.9%`, `25.4%` of `15–64`), Italy (`ITA`, `15.8%`, `24.9%` of `15–64`), Austria (`AUT`, `15.3%`, `23.6%` of `15–64`), Spain (`ESP`, `14.9%`, `22.6%` of `15–64`), and China (`CHN`, `14.9%`, `21.3%` of `15–64`).
* **10-Year `55–64` Cohort Shifts Across Nations:** Across the 51 nations, the 10-year change in the `55–64` total-population share averages `+0.68 pp` (`median = +0.83 pp`, `SD = 1.43 pp`, range `-2.56 pp` in Poland to `+3.69 pp` in China), while the 10-year change in the `55–64` share of the `15–64` working-age cohort averages `+1.47 pp` (`median = +1.48 pp`, `SD = 2.04 pp`, range `-3.42 pp` in Malta to `+5.83 pp` in Korea, Rep.). Italy (`+3.0 pp` of total population; `+5.1 pp` of `15–64`) experiences one of the steepest late-career workforce expansions among advanced economies, trailed or matched only by fast-shifting cohorts in China (`+3.7 pp` total; `+5.7 pp` working-age), Korea, Rep. (`+3.4 pp` total; `+5.8 pp` working-age), and Austria (`+2.9 pp` total; `+5.2 pp` working-age), whereas several Central/Eastern European and older-cohort economies (such as Poland at `-2.6 pp` total / `-2.5 pp` working-age, Hungary at `-1.8 pp` / `-1.8 pp`, and Russia at `-1.5 pp` / `-1.0 pp`) see smaller or negative 10-year `55–64` shifts as larger prior cohorts move past age `64`.
* **Italian NUTS-2 Late-Career Concentration (`N = 21` Regions, 2025):** Across all 21 Italian regional/autonomous-province units, the `55–64` share of total population averages `15.90%` (`median = 15.94%`, `SD = 0.51 pp`, range `15.17%` in Campania and `15.17%` in Sicilia to `16.87%` in Sardegna), and the `55–64` share of the `15–64` working-age population averages `25.29%` (`median = 25.55%`, `SD = 1.11 pp`, range `23.21%` in Campania to `27.72%` in Liguria). Every Italian region records a substantial 10-year increase in the `55–64` share of working-age population (`mean = +5.36 pp`, `median = +5.25 pp`, range `+4.62 pp` in Emilia-Romagna to `+6.47 pp` in P.A. Bolzano).
* **Late-Career Sex Ratio (`55–64` F:M):** Unlike the `65+` cohort where female longevity produces pronounced female majorities (`mean = 1.27` across nations), the `55–64` cohort is close to sex balance across most study nations (`mean = 1.02`, `median = 1.01`, `SD = 0.04`, range `0.93` in Japan to `1.20` in South Africa; Italy at `1.00`) and across Italian NUTS-2 regions (`mean = 1.05`, `median = 1.04`, `SD = 0.03`, range `1.00` in P.A. Bolzano to `1.09` in Calabria)[cite: 21].

---

## 2. Data Provenance, Methodology & Indicator Definitions

Generated via `05_scripts/ch1_demographics/ch1_age55_64_workforce_study.py` and rendered via R/`ragg` (`03_models/ch1_demographics/04_ch1_age55_64_workforce_1.0.0.R`) from the Chapter 1 harmonized age-sex panels (`ch1_age55_64_workforce_panel.csv` and `ch1_age55_64_workforce_latest.csv`)[cite: 21].

* **Cohort Construction:** Combines the 5-year late-career age brackets (`55–59` and `60–64`) relative to total population and to the `15–64` working-age population[cite: 21].
* **Indicator Definitions:**
  * `share_55_64_total_pct`: Population aged `55–64` as a percentage of total population (`%`)[cite: 21]
  * `share_55_64_working_pct`: Population aged `55–64` as a percentage of working-age population aged `15–64` (`%`)[cite: 21]
  * `female_to_male_ratio_55_64`: Ratio of female to male population aged `55–64`[cite: 21]
  * `delta_share_55_64_10y_pp`: 10-year change in `share_55_64_total_pct` measured in percentage points (`pp`)[cite: 21]
  * `delta_share_55_64_working_10y_pp`: 10-year change in `share_55_64_working_pct` measured in percentage points (`pp`)[cite: 21]
* **Reproducibility & Missingness:** Missing waves or horizons are preserved as `NA` without interpolation, and all charts are rendered at 600 DPI via `ragg`[cite: 21].

---

## 3. Group Summaries & Complete Reference Tables (`Table 1.2`, 2025 Wave)

### 3.1 Summary by Analytical Country Group (`N = 51` Nations, 2025)

| Analytical Group | $n$ | Mean `55–64 / Total` (%) | Mean `55–64 / 15–64` (%) | Mean F:M `55–64` | Mean 10y $\Delta$ Total (pp) | Mean 10y $\Delta$ Working (pp) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **EU & OECD** | `22` | `13.47` | `21.12` | `1.00` | `0.61` | `1.63` |
| **EU Only (Non-OECD)** | `5` | `12.65` | `19.48` | `1.02` | `-0.48` | `-0.00` |
| **OECD Only (Non-EU)** | `16` | `11.83` | `18.08` | `1.03` | `0.92` | `1.63` |
| **Global Comparator** | `8` | `9.58` | `14.27` | `1.08` | `1.11` | `1.63` |
| **All Study Nations** | **`51`** | **`12.27`** | **`18.93`** | **`1.02`** | **`0.68`** | **`1.47`** |

*Source:* Elaboration on `04_outputs/ch1_demographics/table_ch1_age55_64_workforce.csv` and `table_ch1_age55_64_workforce.md` (`2025` wave)[cite: 21].

### 3.2 Summary by Italian Macro-Area (`N = 21` NUTS-2 Units, 2025)

| Italian Macro-Area | $n$ | Mean `55–64 / Total` (%) | Mean `55–64 / 15–64` (%) | Mean F:M `55–64` | Mean 10y $\Delta$ Total (pp) | Mean 10y $\Delta$ Working (pp) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **North-West** | `4` | `16.24` | `26.10` | `1.03` | `3.30` | `5.40` |
| **Center** | `4` | `15.86` | `25.37` | `1.06` | `3.16` | `5.26` |
| **South & Islands** | `8` | `15.81` | `25.00` | `1.06` | `2.90` | `5.32` |
| **North-East** | `5` | `15.78` | `25.03` | `1.02` | `3.33` | `5.47` |
| **All Italian NUTS-2 Units** | **`21`** | **`15.90`** | **`25.29`** | **`1.05`** | **`3.13`** | **`5.36`** |

*Source:* Elaboration on `04_outputs/ch1_demographics/table_ch1_age55_64_workforce.csv` and `table_ch1_age55_64_workforce.md` (`2025` wave)[cite: 21].

### 3.3 Complete 51-Nation Late-Career Workforce Table (`2025`, Ordered by `55–64 / Total` Share)

| Rank | Code | Country Name | Analytical Group | `55–64 / Total` (%) | `55–64 / 15–64` (%) | F:M `55–64` | 10y $\Delta$ Total (pp) | 10y $\Delta$ Working (pp) |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `1` | `KOR` | Korea, Rep. | OECD Only (Non-EU) | `16.3` | `23.5` | `1.01` | `3.4` | `5.8` |
| `2` | `DEU` | Germany | EU & OECD | `15.9` | `25.4` | `0.98` | `2.3` | `4.8` |
| `3` | `ITA` | Italy | EU & OECD | `15.8` | `24.9` | `1.00` | `3.0` | `5.1` |
| `4` | `AUT` | Austria | EU & OECD | `15.3` | `23.6` | `0.98` | `2.9` | `5.2` |
| `5` | `ESP` | Spain | EU & OECD | `14.9` | `22.6` | `0.99` | `2.9` | `4.6` |
| `6` | `CHN` | China | Global Comparator | `14.9` | `21.3` | `1.06` | `3.7` | `5.7` |
| `7` | `GRC` | Greece | EU & OECD | `14.5` | `23.1` | `1.05` | `2.0` | `3.7` |
| `8` | `CHE` | Switzerland | OECD Only (Non-EU) | `14.4` | `22.3` | `0.98` | `2.1` | `4.0` |
| `9` | `HRV` | Croatia | EU Only (Non-OECD) | `14.3` | `22.7` | `1.01` | `-0.2` | `0.9` |
| `10` | `PRT` | Portugal | EU & OECD | `14.2` | `22.7` | `1.04` | `1.1` | `2.7` |
| `11` | `LTU` | Lithuania | EU & OECD | `14.1` | `21.6` | `1.06` | `0.9` | `1.9` |
| `12` | `SVN` | Slovenia | EU & OECD | `14.0` | `22.1` | `1.00` | `-0.3` | `0.9` |
| `13` | `NLD` | Netherlands | EU & OECD | `13.9` | `21.7` | `0.99` | `0.9` | `1.9` |
| `14` | `LVA` | Latvia | EU & OECD | `13.6` | `21.7` | `1.05` | `0.3` | `1.4` |
| `15` | `BGR` | Bulgaria | EU Only (Non-OECD) | `13.5` | `21.3` | `0.99` | `-0.4` | `0.2` |
| `16` | `BEL` | Belgium | EU & OECD | `13.4` | `21.2` | `0.97` | `0.7` | `1.6` |
| `17` | `JPN` | Japan | OECD Only (Non-EU) | `13.2` | `22.4` | `0.93` | `0.5` | `1.3` |
| `18` | `DNK` | Denmark | EU & OECD | `13.2` | `20.8` | `0.99` | `1.0` | `1.9` |
| `19` | `LUX` | Luxembourg | EU & OECD | `13.1` | `19.2` | `0.96` | `1.6` | `2.6` |
| `20` | `ROU` | Romania | EU Only (Non-OECD) | `13.1` | `20.4` | `1.01` | `-0.3` | `0.4` |
| `21` | `CAN` | Canada | OECD Only (Non-EU) | `12.9` | `19.9` | `1.01` | `-0.7` | `-0.2` |
| `22` | `FIN` | Finland | EU & OECD | `12.8` | `20.7` | `0.99` | `-0.8` | `-0.6` |
| `23` | `GBR` | United Kingdom | OECD Only (Non-EU) | `12.7` | `20.0` | `1.05` | `1.1` | `2.1` |
| `24` | `FRA` | France | EU & OECD | `12.6` | `20.6` | `1.01` | `0.0` | `0.6` |
| `25` | `EST` | Estonia | EU & OECD | `12.6` | `20.0` | `1.01` | `-0.4` | `0.1` |
| `26` | `NOR` | Norway | OECD Only (Non-EU) | `12.5` | `19.2` | `0.98` | `0.8` | `1.5` |
| `27` | `SVK` | Slovak Republic | EU & OECD | `12.5` | `19.1` | `1.01` | `-1.1` | `-0.2` |
| `28` | `HUN` | Hungary | EU & OECD | `12.3` | `19.1` | `1.01` | `-1.8` | `-1.8` |
| `29` | `RUS` | Russian Federation | Global Comparator | `12.3` | `18.8` | `1.10` | `-1.5` | `-1.0` |
| `30` | `CZE` | Czechia | EU & OECD | `12.2` | `19.2` | `0.97` | `-1.0` | `-0.6` |
| `31` | `NZL` | New Zealand | OECD Only (Non-EU) | `12.2` | `18.9` | `1.05` | `0.5` | `1.0` |
| `32` | `USA` | United States | OECD Only (Non-EU) | `12.2` | `18.9` | `1.01` | `-0.4` | `-0.1` |
| `33` | `SWE` | Sweden | EU & OECD | `12.1` | `19.5` | `1.00` | `0.5` | `1.0` |
| `34` | `POL` | Poland | EU & OECD | `11.7` | `18.1` | `1.00` | `-2.6` | `-2.5` |
| `35` | `CHL` | Chile | OECD Only (Non-EU) | `11.7` | `16.9` | `1.03` | `1.3` | `1.9` |
| `36` | `IRL` | Ireland | EU & OECD | `11.6` | `17.7` | `1.01` | `1.1` | `1.7` |
| `37` | `AUS` | Australia | OECD Only (Non-EU) | `11.5` | `17.9` | `1.03` | `0.0` | `0.6` |
| `38` | `CYP` | Cyprus | EU Only (Non-OECD) | `11.4` | `16.5` | `1.07` | `1.0` | `1.9` |
| `39` | `CRI` | Costa Rica | OECD Only (Non-EU) | `11.0` | `16.0` | `1.07` | `2.0` | `2.8` |
| `40` | `MLT` | Malta | EU Only (Non-OECD) | `11.0` | `16.5` | `1.01` | `-2.5` | `-3.4` |
| `41` | `ISL` | Iceland | OECD Only (Non-EU) | `10.9` | `16.4` | `1.05` | `-0.7` | `-1.2` |
| `42` | `BRA` | Brazil | Global Comparator | `10.8` | `15.6` | `1.06` | `1.7` | `2.6` |
| `43` | `COL` | Colombia | OECD Only (Non-EU) | `10.4` | `14.8` | `1.06` | `1.8` | `2.3` |
| `44` | `TUR` | Turkiye | OECD Only (Non-EU) | `10.3` | `15.1` | `1.02` | `1.9` | `2.8` |
| `45` | `IDN` | Indonesia | Global Comparator | `9.7` | `14.2` | `1.06` | `2.3` | `3.1` |
| `46` | `ARG` | Argentina | Global Comparator | `9.3` | `14.0` | `1.03` | `0.3` | `-0.0` |
| `47` | `MEX` | Mexico | OECD Only (Non-EU) | `8.9` | `13.2` | `1.12` | `1.8` | `2.4` |
| `48` | `ISR` | Israel | OECD Only (Non-EU) | `8.3` | `13.7` | `1.05` | `-0.7` | `-1.0` |
| `49` | `IND` | India | Global Comparator | `8.2` | `11.9` | `1.05` | `1.0` | `1.0` |
| `50` | `ZAF` | South Africa | Global Comparator | `7.4` | `11.0` | `1.20` | `1.2` | `1.7` |
| `51` | `NGA` | Nigeria | Global Comparator | `4.2` | `7.4` | `1.05` | `0.2` | `-0.1` |

*Source:* `04_outputs/ch1_demographics/table_ch1_age55_64_workforce.md` (all 51 `NATION` rows, `2025` wave)[cite: 21].

### 3.4 Complete 21-Region Italian NUTS-2 Late-Career Workforce Table (`2025`, Ordered by `55–64 / Total` Share)

| Rank | Code | Region / Unit Name | Macro-Area | `55–64 / Total` (%) | `55–64 / 15–64` (%) | F:M `55–64` | 10y $\Delta$ Total (pp) | 10y $\Delta$ Working (pp) |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `1` | `ITG2` | Sardegna | South & Islands | `16.9` | `26.8` | `1.04` | `2.9` | `5.8` |
| `2` | `ITC3` | Liguria | North-West | `16.8` | `27.7` | `1.06` | `3.5` | `5.7` |
| `3` | `ITC2` | Valle d'Aosta | North-West | `16.7` | `26.5` | `1.02` | `3.6` | `6.0` |
| `4` | `ITH4` | Friuli-Venezia Giulia | North-East | `16.3` | `26.5` | `1.02` | `3.2` | `5.4` |
| `5` | `ITH3` | Veneto | North-East | `16.3` | `25.7` | `1.01` | `3.6` | `6.0` |
| `6` | `ITF5` | Basilicata | South & Islands | `16.2` | `25.7` | `1.05` | `3.1` | `5.6` |
| `7` | `ITF2` | Molise | South & Islands | `16.2` | `26.0` | `1.04` | `2.8` | `5.2` |
| `8` | `ITI4` | Lazio | Center | `16.1` | `25.0` | `1.08` | `3.6` | `5.8` |
| `9` | `ITF1` | Abruzzo | South & Islands | `16.0` | `25.5` | `1.05` | `3.0` | `5.4` |
| `10` | `ITC1` | Piemonte | North-West | `16.0` | `25.8` | `1.04` | `2.8` | `4.7` |
| `11` | `ITI1` | Toscana | Center | `15.9` | `25.6` | `1.05` | `3.2` | `5.1` |
| `12` | `ITI2` | Umbria | Center | `15.8` | `25.6` | `1.08` | `3.0` | `5.2` |
| `13` | `ITI3` | Marche | Center | `15.7` | `25.3` | `1.04` | `2.9` | `4.9` |
| `14` | `ITC4` | Lombardia | North-West | `15.6` | `24.4` | `1.01` | `3.2` | `5.1` |
| `15` | `ITH5` | Emilia-Romagna | North-East | `15.5` | `24.5` | `1.04` | `3.0` | `4.6` |
| `16` | `ITF4` | Puglia | South & Islands | `15.5` | `24.5` | `1.08` | `3.0` | `5.3` |
| `17` | `ITH2` | P.A. Trento | North-East | `15.5` | `24.6` | `1.01` | `2.8` | `4.8` |
| `18` | `ITF6` | Calabria | South & Islands | `15.4` | `24.4` | `1.09` | `2.6` | `5.0` |
| `19` | `ITH1` | P.A. Bolzano | North-East | `15.3` | `23.9` | `1.00` | `4.0` | `6.5` |
| `20` | `ITG1` | Sicilia | South & Islands | `15.2` | `23.9` | `1.08` | `2.8` | `5.0` |
| `21` | `ITF3` | Campania | South & Islands | `15.2` | `23.2` | `1.08` | `3.1` | `5.2` |

*Source:* `04_outputs/ch1_demographics/table_ch1_age55_64_workforce.md` (all 21 `NUTS2_REGION` rows, `2025` wave)[cite: 21].

---

## 4. Visual & Comparative Evidence Across All Six `55–64` Figures

* **Cross-National `55–64` Figures (`fig_ch1_55_64_nations_pace_vs_level.png`, `fig_ch1_55_64_nations_working_age_share.png`, `fig_ch1_55_64_nations_sex_ratio_vs_share.png`):** Place `KOR` (`16.3%` total), `DEU` (`15.9%` total; `25.4%` of `15–64`), and `ITA` (`15.8%` total; `24.9%` of `15–64`) at the forefront of late-career demographic weight, show `CHN` (`+3.7 pp` total; `+5.7 pp` working-age) and `KOR` (`+3.4 pp` total; `+5.8 pp` working-age) leading 10-year `55–64` expansion, and confirm that `55–64` female-to-male ratios cluster tightly around `1.00` across most economies (`0.93` in `JPN` to `1.20` in `ZAF`; `1.00` in `ITA`)[cite: 21].
* **Italian Regional `55–64` Figures (`fig_ch1_55_64_italy_regions_pace_vs_level.png`, `fig_ch1_55_64_italy_working_age_share.png`, `fig_ch1_55_64_sex_ratio_vs_share.png`):** Highlight `Liguria` (`27.7%` of `15–64`), `Sardegna` (`26.8%` of `15–64`), `Valle d'Aosta` (`26.5%`), and `Friuli-Venezia Giulia` (`26.5%`) as having the heaviest late-career working-age shares, `P.A. Bolzano` (`+4.0 pp` total; `+6.5 pp` working-age) as exhibiting the sharpest 10-year `55–64` rise, and regional `55–64` sex ratios spanning `1.00` (`P.A. Bolzano`) to `1.09` (`Calabria`)[cite: 21].

---

## 5. Strategic Synthesis & Bridge to Subsequent Thesis Chapters

Because nearly a quarter of Italy's `15–64` working-age population (`24.9%` nationally; `23.2%–27.7%` across NUTS-2 units) already sits in the `55–64` late-career bracket, sustaining economic output and healthcare delivery under demographic ageing requires supporting health capital, extending healthy working lives, and investing in adult skills and digital adaptation—themes developed further in Chapters 3, 4, and 5[cite: 21, 23, 24].