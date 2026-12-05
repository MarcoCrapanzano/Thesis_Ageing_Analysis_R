
---

### Master Thesis Figure Roadmap (`Working Index 3.0`)

#### Chapter 1: Introduction *(Macro Framing & Conceptual Architecture)*

* **1.1 & 1.2 — Global Demographic Shift & The Three-Pillar Challenge:**
* `fig_ch1_global_demographic_transition.png` *(Scheduled — UN Population Division / World Bank WDI, 1960–2050 projections)*: Dual-series longitudinal trajectory comparing global vs. high-income old-age dependency ratios and working-age population share (`15–64`), establishing the structural urgency of the thesis.
* `fig_ch1_three_pillar_conceptual_framework.png` *(Scheduled — Author's elaboration)*: Clean vector-crisp architectural diagram rendered via `ggplot2` linking **Economic/Fiscal Pressure**, **Workforce Shrinkage & Burnout**, and **Technological Innovation** to empirical chapters 2–5.



---

#### Chapter 2: Ageing Population in Italy – A Micro Perspective *(20 Italian Regions / NUTS-2 — Next Milestone)*

* **2.1 — Italy's Demographic Realities & Regional Dualism:**
* `fig_ch2_italy_regional_old_age_index.png` *(Scheduled — ISTAT Demo, 2002–2024)*: Ranked Cleveland dumbbell / horizontal dot plot across all 20 Italian regions showing the regional Old-Age Index (`Indice di vecchiaia`) and working-age contraction, highlighting the North–South convergence gap (`Liguria` vs. `Campania`).
* `fig_ch2_italy_regional_morbidity_vs_participation.png` *(Scheduled — ISTAT & ISS Sistema PASSI, latest available)*: Regional cross-sectional scatter (`20 regions`, bubble size = 65+ share) plotting regional chronic multi-morbidity prevalence (`50–69` cohort) against older-worker labor force participation (`55–64`).


* **2.2 — Fiscal Pressures: Healthcare & Pension Sustainability:**
* `fig_ch2_italy_health_spend_vs_dependency.png` *(Scheduled — Ministry of Health / MEF RGS & ISTAT)*: Regional scatter and fitted trend comparing per-capita regional health expenditure (`Spesa sanitaria pro capite` / LEA deficit risk) against regional old-age dependency ratio.
* `fig_ch2_italy_age_related_fiscal_trajectory.png` *(Scheduled — MEF Ragioneria Generale dello Stato / Eurostat)*: Longitudinal trajectory (`2000–2040` actual + RGS baseline) of Italian public pension and healthcare expenditure as `% of GDP`.


* **2.3 — Policy Innovations for a Resilient Elderly Care System:**
* `fig_ch2_italy_adi_long_term_care_coverage.png` *(Scheduled — Ministry of Health / ISTAT BES)*: Ranked regional comparison of Integrated Home Care (`Assistenza Domiciliare Integrata — ADI`) coverage among the 65+ population vs. residential LTC bed density across Italy's 20 regions.



---

#### Chapter 3: Ageing Populations: Regional and Global Perspectives *(EU-27 & OECD-38 — Completed & Verified)*

* **3.1 — Comparative Insights: Ageing Trends Across Regions:**
* `fig_ch3_old_age_dependency_trajectory.png` *(Completed — World Bank WDI `SP.POP.DPND.OL`, 2000–2023)*: Longitudinal trajectory benchmarking Italy (`ITA`) against G7 peers (`JPN`, `DEU`, `FRA`, `USA`) and the `EU-27 Average`.
* `fig_ch3_le_vs_hale_gap.png` *(Completed — WHO GHO `WHOSIS_000002` & World Bank WDI `SP.DYN.LE00.IN`, latest 2020–2023)*: Ranked 43-economy dumbbell chart comparing Total Life Expectancy (`LE`) vs. Healthy Life Expectancy (`HALE`) with `+XX.Xy` morbidity-gap annotations on every country.


* **3.2 — Economic & Fiscal Impact on Global and Regional Systems:**
* `fig_ch3_dependency_vs_debt.png` *(Completed — World Bank WDI & IMF WEO `GGXWDG_NGDP`, latest 2020–2023)*: Cross-sectional bubble scatter across 20 major economies linking total age dependency, general government gross debt (`% GDP`), and `65+` population share.
* `fig_ch3_sovereign_debt_trajectory.png` *(Completed — IMF WEO & World Bank WDI, 2000–2023)*: Longitudinal sovereign debt-to-GDP trajectory across Italy, G7 peers, and the `EU-27 Average`.
* `fig_ch3_ncd_vs_healthy_share.png` *(Completed — World Bank WDI `SH.DYN.NCOM.ZS` & WHO GHO, latest 2020–2023)*: Major-economies scatter illustrating the health-capital channel—linking premature chronic NCD mortality (`ages 30–70`) to healthy longevity share (`HALE / LE %`).


* **3.3 & 3.4 — Cross-Border Collaboration & Global Knowledge Base:**
* `fig_ch3_coef_forest_models.png` *(Optional Enhancement — `fixest` Models 1–5)*: Standardized coefficient forest plot (`95% CI`) visually summarizing the divergence between chronological dependency and working-age NCD mortality across growth and debt regressions.



---

#### Chapter 4: Workforce Challenges in Ageing Systems *(Central Focus — Micro & Sectoral Labor Analysis)*

* **4.1 & 4.2 — Workforce Shrinkage & Adaptive Structures:**
* `fig_ch4_sector_age_profile_shrinking_supply.png` *(Scheduled — Eurostat LFS `lfsa_egan2` & ISTAT)*: Grouped dot/bar comparison of the `55–64` worker share across critical sectors (Healthcare & Long-Term Care, Manufacturing, Public Administration, Agriculture) in Italy vs. EU-27.


* **4.3 — Education, Training & Skill Gaps:**
* `fig_ch4_lifelong_learning_by_age_cohort.png` *(Scheduled — Eurostat `trng_lfse_01`)*: Dumbbell/slope chart comparing adult participation in education and training (`ages 25–34` vs. `55–64`) across EU-27 and OECD economies, highlighting Italy's older-worker upskilling deficit.


* **4.4 — Addressing Burnout & Psychological Wellbeing in Care/Ageing Roles:**
* `fig_ch4_inail_occupational_risk_by_age.png` *(Scheduled — INAIL Open Data & EU-OSHA ESENER)*: Regional/sectoral chart of occupational injury, musculoskeletal/psychosocial claim incidence, and burn-out risk across age brackets (`<35`, `35–49`, `50–64`, `65+`) in health and social care sectors.


* **4.5 — Cross-Border Workforce Mobility & Retention:**
* `fig_ch4_health_workforce_migration_balance.png` *(Scheduled — OECD Health Statistics & WHO NHWA)*: Diverging bar / scatter chart of foreign-trained vs. emigrating physicians and nurses across OECD countries, showing Italy's net health-human-capital outflow vs. destination economies (`CHE`, `DEU`, `GBR`).


* **4.6 & 4.7 — Data-Driven HR & Predictive Analytics:**
* `fig_ch4_ai_hr_adoption_vs_shortage.png` *(Scheduled — Eurostat ICT Usage in Enterprises `isoc_eb_ai` & Cedefop)*: Cross-country scatter correlating enterprise AI/predictive-analytics adoption in HR/operations with sectoral labor shortage indices.



---

#### Chapter 5: Economic and Technological Innovations for Ageing Systems *(HealthTech & Efficiency)*

* **5.1 & 5.2 — Economic Efficiency & Predictive Analytics / AI:**
* `fig_ch5_preventive_healthtech_cost_effectiveness.png` *(Scheduled — OECD Health at a Glance / Literature Meta-Synthesis)*: Cost-effectiveness plane (`Incremental Cost` vs. `QALYs / Avoided Hospitalizations`) comparing reactive acute care vs. predictive chronic-disease management and AI triage.


* **5.3 & 5.4 — Telemedicine, Rural Coverage & Remote/Wearable Monitoring:**
* `fig_ch5_telemedicine_uptake_vs_rural_access.png` *(Scheduled — Eurostat Digital Economy `isoc_ci_ac_i` & AGENAS / ISTAT)*: Regional/cross-national comparison of e-health/teleconsultation adoption against rural hospital travel-time or specialist scarcity.


* **5.5 & 5.6 — Data Security & Digital Divide Among Older Cohorts:**
* `fig_ch5_digital_skills_gap_65plus.png` *(Scheduled — Eurostat `isoc_sk_dskl_i21` & ISTAT Aspetti della Vita Quotidiana)*: Ranked dumbbell chart showing basic digital skills (`ages 25–54` vs. `65–74`) across EU-27 and Italian macro-areas, quantifying the senior adoption barrier.



---

#### Chapter 6: Conclusion *(Synthesis & Policy Roadmap)*

* **6.1–6.3 — Integrated Policy & Implementation Matrix:**
* `fig_ch6_integrated_policy_roadmap.png` *(Scheduled — Author's synthesis)*: Structured World Bank-style multi-horizon policy timeline (`Short-Term 1–2y`, `Medium-Term 3–5y`, `Long-Term 5–10y`) aligning **Fiscal Stabilization**, **Workforce Retention & Wellbeing**, and **Age-Tech Scaling**.



---

### Execution Summary by Chapter

| Chapter | Target Figures | Completed (600-DPI R/`ragg`) | Next Action |
| --- | --- | --- | --- |
| **Chapter 1** *(Introduction)* | 2 | 0 | Build after Ch. 2 & Ch. 4 empirical anchors are finalized |
| **Chapter 2** *(Italy Micro-Perspective)* | 5 | 0 | **Immediate Next Step:** `05_Scripts/03_ch2_italy_regional_ingestion_1.0.0.py` |
| **Chapter 3** *(EU-27 & OECD Macro)* | 5 (+1 opt.) | **5 (100%)** | Complete & archived (`04_Outputs/ch3_eu_oecd/`) |
| **Chapter 4** *(Workforce — Central Focus)* | 5 | 0 | Scheduled immediately following Chapter 2 |
| **Chapter 5** *(Tech & AI Innovations)* | 3 | 0 | Scheduled following Chapter 4 |
| **Chapter 6** *(Conclusion)* | 1 | 0 | Final thesis synthesis visual |
