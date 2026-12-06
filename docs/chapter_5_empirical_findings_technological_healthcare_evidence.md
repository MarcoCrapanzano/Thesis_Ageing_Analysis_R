# Chapter 5 Empirical Findings: Economic and Technological Innovations for Ageing Systems — Digital Readiness & Healthcare Capacity

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch5_tech_health_workforce/ch5_tech_health_panel.csv`, `04_outputs/ch5_tech_health_workforce/`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 5 operationalizes Pillar 3 (*Economic and Technological Innovations for Ageing Systems*) by testing whether technological readiness—measured through basic-or-above digital competencies across age cohorts—and healthcare system infrastructure (`practicing nurses` and `hospital beds` per $100{,}000$ inhabitants) mitigate the labor-supply and care-delivery pressures documented in Chapters 2 through 4. Using harmonized Eurostat Digital Society (`isoc_sk_dskl_i21`), Health Care Resources (`hlth_rs_prsns`, `hlth_rs_bdsrg`), Labour Force Survey (`lfsi_emp_a`), and Adult Learning (`trng_lfse_01`) series across **Italy, EU-27/EEA, and OECD comparators over 2010–2024**, this chapter evaluates the readiness of mature cohorts and health systems to absorb demographic ageing.

### Core Empirical Takeaways

1. **Severe Older-Adult Digital Skills Deficit in Italy (`fig_ch5_older_worker_digital_skills.png`):** Across 17 European and OECD benchmark economies (`2021–2023`), only **$30.1\%$ of Italian adults aged `55–74`** possess basic or above-basic digital skills—ranking **14th out of 17 peers** (ahead only of Portugal at $28.2\%$, Greece at $24.2\%$, and Poland at $18.4\%$) and trailing Nordic and Western benchmarks by $21\text{–}42\text{ pp}$ (Netherlands $72.2\%$, Norway $68.4\%$, Switzerland $65.0\%$, Finland $62.2\%$, Denmark $55.4\%$, Sweden $51.1\%$).
2. **A Society-Wide Digital Readiness Gap, Not Merely an Age Divide (`fig_ch5_digital_skills_age_gap.png`):** Disaggregating Eurostat `isoc_sk_dskl_i21` explicitly by `ind_type` (`Y55_74` vs. `Y25_54`) demonstrates that Italy's generational digital gap ($+23.7\text{ pp}$, comparing $53.8\%$ for ages `25–54` against $30.1\%$ for ages `55–74`) is virtually identical to Sweden's ($+23.7\text{ pp}$) and Austria's ($+23.2\text{ pp}$), and far narrower than in Portugal ($+39.6\text{ pp}$), Greece ($+40.4\text{ pp}$), Poland ($+38.3\text{ pp}$), Ireland ($+38.2\text{ pp}$), or Czechia ($+37.6\text{ pp}$). Italy's low older-adult digital proficiency therefore reflects a **structural baseline deficit across both prime-age and older cohorts**, rather than an isolated generational drop-off.
3. **Positive Cross-National Coupling Between Digital Readiness and Late-Career Employment (`fig_ch5_older_workforce_vs_digital_skills.png`):** Cross-sectionally, countries with high `55–74` digital readiness systematically sustain higher `55–64` employment rates—led by the Netherlands ($72.2\%$ digital skills, $76.2\%$ employment), Norway ($68.4\%$, $74.2\%$), Switzerland ($65.0\%$, $76.4\%$), Finland ($62.2\%$, $74.7\%$), Denmark ($55.4\%$, $76.5\%$), and Sweden ($51.1\%$, $80.5\%$). By contrast, Italy ($30.1\%$ digital skills, $60.1\%$ employment), Greece ($24.2\%$, $59.5\%$), and Poland ($18.4\%$, $59.6\%$) cluster in a low-digital, low-retention quadrant, while Germany ($39.5\%$ digital skills, $75.9\%$ employment) and Czechia ($42.1\%$, $77.8\%$) remain exposed to skill-biased technological change.
4. **Methodological Precision Under Biennial Survey Wave Constraints (`Table 5.1`, Models 1–4):** Because Eurostat's revised digital skills framework (`isoc_sk_dskl_i21`, introduced in 2021) is collected biennially (`2021` and `2023`), the balanced two-way fixed-effects digital skills panel comprises $N = 34$ country-year observations across 17 countries. Preserving missing off-survey years as `NA` rather than fabricating artificial linear interpolations reveals that short-run two-year within-country shifts in digital skills are absorbed by country and year fixed effects ($R^2 = 0.984\text{–}0.995$), while longer health-capacity panels ($N = 181$, `2010–2021`) confirm structural rigidity in nursing density and hospital beds alongside Italy's low practicing nurse density ($481$ per $100{,}000$ inhabitants vs. $1{,}017$ in Ireland, $1{,}311$ in Belgium, and $1{,}822$ in Norway).

---

## 2. Data Provenance & Econometric Identification Framework

All figures and regressions in Chapter 5 are programmatically generated from Eurostat Digital Society (`isoc_sk_dskl_i21`), Health Care Resources (`hlth_rs_prsns`, `hlth_rs_bdsrg`), Labour Force Survey (`lfsi_emp_a`), and Adult Learning (`trng_lfse_01`) series, harmonized via `05_scripts/ch5_tech_health_workforce/tech_health_workforce_ingestion.py` and estimated via `03_models/ch5_tech_health_workforce/01_ch5_tech_health_workforce_econometrics_1.0.0.R` and `02_ch5_tech_health_workforce_visualizations_1.0.0.R`.

### Data Hygiene, Survey Cadence & Specification Standards

* **Explicit Cohort Disaggregation (`ind_type`):** In `tech_health_workforce_ingestion.py`, basic-or-above digital skills (`indic_is = I_DSK2_BAB`, `unit = PC_IND`) are filtered explicitly on `ind_type == "Y55_74"` and `ind_type == "Y25_54"` before computing `digital_age_gap_pp`. This prevents cross-cohort row averaging and guarantees exact alignment with Eurostat Digital Economy and Society releases.
* **No Artificial Interpolation of Biennial Survey Waves:** Off-survey calendar years (`2022`, `2024`) in `isoc_sk_dskl_i21` are preserved as `NA`. Consequently, Models (1) and (2) in `Table 5.1` estimate strictly on observed survey waves ($N = 34$ across 17 countries), avoiding spurious precision from interpolated observations.
* **Health Workforce Reporting Harmonization (`hlth_rs_prsns`):** Consistent with Eurostat metadata, practicing nurse density (`2010–2021`) is restricted to countries reporting standardized `PRACT` (practicing) headcounts per $100{,}000$ inhabitants (`Norway`, `Belgium`, `Ireland`, `Italy`, `Austria`), avoiding non-comparable "licensed to practice" or "professionally active" definitions. (Note: the output file `fig_ch5_practicing_physicians_per_100k.png` retains its pipeline filename for path continuity while explicitly plotting and labeling *Practicing Nurses per 100,000 Inhabitants*.)
* **Two-Way Fixed Effects & Cluster-Robust Inference:** All four specifications in `Table 5.1` include country fixed effects (`geo_code`) and year fixed effects (`year`), with standard errors clustered by country (`geo_code`). Consistent with the repository's methodological audit, estimates represent *within-country conditional associations* rather than causal parameters.

---

## 3. Econometric Evidence (`Table 5.1`: Digital Skills, Workforce & Healthcare Capacity, 2010–2024)

| Regressor / Diagnostic | Model (1): Dig. Skills `55–74` (%) | Model (2): Emp. Rate `55–64` (%) | Model (3): Nurses / 100k | Model (4): Beds / 100k |
| :--- | :---: | :---: | :---: | :---: |
| **Older-Worker Employment Rate `55–64` (%)** | `-0.354` `(0.695)` | — | `-3.359` `(4.248)` | `1.027` `(1.501)` |
| **Older-Adult Digital Skills `55–74` (%)** | — | `-0.033` `(0.066)` | — | — |
| **Adult Training Participation `55–64` (%)** | `0.029` `(0.301)` | `-0.289***` `(0.083)` | — | — |
| **Practicing Nurses per 100,000 Inhabitants** | — | — | — | `0.011` `(0.035)` |
| **Hospital Beds per 100,000 Inhabitants** | — | — | `0.055` `(0.159)` | — |
| **Observations ($N$)** | `34` | `34` | `181` | `181` |
| **$R^2$ (Total)** | `0.984` | `0.995` | `0.974` | `0.973` |
| **$R^2_{\text{Within}}$** | `0.019` | `0.290` | `0.010` | `0.005` |
| **Country (`geo_code`) & Year (`year`) FE** | Yes | Yes | Yes | Yes |

*Notes:* Standard errors clustered by country in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Sample covers Italy, EU-27/EEA, and OECD comparators over 2010–2024 (2021 and 2023 waves for `isoc_sk_dskl_i21`). Source: `04_outputs/ch5_tech_health_workforce/table_ch5_tech_health_regressions.md`.

### Analytical Interpretation of Econometric Results

1. **Structural Persistence of Digital Competencies Across Biennial Waves (Models 1 & 2):**
   * In **Model (1)** ($N = 34$, $R^2 = 0.984$, $R^2_{\text{Within}} = 0.019$), short-run two-year changes in `55–64` employment (`-0.354`, $SE = 0.695$) and contemporaneous training (`0.029`, $SE = 0.301$) do not generate immediate jumps in population-wide `55–74` digital skills once country and year fixed effects are absorbed. Digital competence behaves as a cumulative stock shaped by multi-year educational, workplace, and infrastructure investments rather than two-year fluctuations.
   * In **Model (2)** ($N = 34$, $R^2 = 0.995$, $R^2_{\text{Within}} = 0.290$), within-country variation between 2021 and 2023 reflects post-COVID labor-market normalization: countries rebounding from pandemic disruptions recorded recovering `55–64` employment alongside lower formal training participation (`-0.289***`, $SE = 0.083$), while biennial digital-skill shifts remain statistically indistinguishable from zero (`-0.033`, $SE = 0.066$) over a single two-year interval.
2. **Institutional Rigidity of Healthcare Workforce & Bed Capacity (Models 3 & 4):**
   * Across the 2010–2021 health-resources panel ($N = 181$), neither practicing nurse density (`Model 3`, $R^2_{\text{Within}} = 0.010$) nor hospital bed density (`Model 4`, $R^2_{\text{Within}} = 0.005$) exhibits statistically significant short-run responsiveness to within-country shifts in `55–64` employment (`-3.359` and `1.027`) or cross-input adjustment (`0.055` and `0.011`). Because nursing pipelines require multi-year tertiary training and hospital bed stocks reflect long-term capital budgeting, healthcare capacity adjusts slowly unless driven by deliberate multi-year workforce and investment reforms.

---

## 4. Visual & Comparative Evidence Across the 4 Technological & Healthcare Figures

### 4.1 Older-Adult Digital Skills & Intergenerational Digital Divides (2021–2023)

* **Older-Adult Digital Skills Across Italy, EU & OECD Peers (`fig_ch5_older_worker_digital_skills.png`):**
  * Ranking 17 European and OECD economies on basic or above-basic digital skills among individuals aged `55–74` (`2021–2023`) highlights a sharp Northern–Southern divide:
    * **Digital Vanguard (`> 50%`):** Netherlands ($72.2\%$), Norway ($68.4\%$), Switzerland ($65.0\%$), Finland ($62.2\%$), Denmark ($55.4\%$), and Sweden ($51.1\%$).
    * **Intermediate Tier (`39%–49%`):** Austria ($48.9\%$), Ireland ($47.0\%$), Spain ($45.0\%$), Belgium ($44.6\%$), Czechia ($42.1\%$), France ($41.8\%$), and Germany ($39.5\%$).
    * **Lagging Digital Readiness (`< 31%`):** **Italy ($30.1\%$)**, Portugal ($28.2\%$), Greece ($24.2\%$), and Poland ($18.4\%$).
* **Generational Digital Skills Gap: Older Adults (`55–74`) vs. Prime Age (`25–54`) (`fig_ch5_digital_skills_age_gap.png`):**
  * Comparing prime-age (`25–54`) and older-adult (`55–74`) proficiency exposes two distinct policy challenges across Europe:
    * **Narrow-Gap / High-Baseline Leaders:** Netherlands ($87.0\%$ prime-age vs. $72.2\%$ older-adult; $+14.8\text{ pp}$ gap), Switzerland ($82.4\%$ vs. $65.0\%$; $+17.4\text{ pp}$), Norway ($86.6\%$ vs. $68.4\%$; $+18.2\text{ pp}$), and Denmark ($75.7\%$ vs. $55.4\%$; $+20.3\text{ pp}$).
    * **Steep Generational Cliff Countries:** Greece ($64.6\%$ vs. $24.2\%$; $+40.4\text{ pp}$ gap), Portugal ($67.8\%$ vs. $28.2\%$; $+39.6\text{ pp}$), Poland ($56.7\%$ vs. $18.4\%$; $+38.3\text{ pp}$), Ireland ($85.2\%$ vs. $47.0\%$; $+38.2\text{ pp}$), and Czechia ($79.7\%$ vs. $42.1\%$; $+37.6\text{ pp}$), where rapid youth digitalization has left older cohorts behind.
    * **Italy's Structural Baseline Deficit:** Italy records a moderate generational gap of $+23.7\text{ pp}$—identical to Sweden's $+23.7\text{ pp}$ ($74.8\%$ vs. $51.1\%$)—because Italy's **prime-age (`25–54`) digital proficiency is itself only $53.8\%$** (the lowest among all 17 comparators, below Poland's $56.7\%$ and Germany's $60.2\%$). Consequently, Italy requires digital upskilling across *all* adult working cohorts, not solely pre-retirement workers.

### 4.2 Digital Readiness vs. Late-Career Labor Retention & Healthcare Staffing

* **Older-Worker Employment (`55–64`) vs. Older-Adult Digital Skills (`55–74`) (`fig_ch5_older_workforce_vs_digital_skills.png`):**
  * Cross-plotting `55–64` employment rates (`2010–2024` latest) against `55–74` digital skills (`2021–2023`) confirms a strong positive cross-country association:
    * **Digital-Enabled High Retention (Top-Right Quadrant):** Netherlands, Norway, Switzerland, Finland, Denmark, and Sweden pair $>51\%$ older-adult digital proficiency with $74\%\text{–}81\%$ older-worker employment.
    * **Low-Digital / Low-Retention Vulnerability (Bottom-Left Quadrant):** Italy ($60.1\%$ employment, $30.1\%$ digital skills), Greece ($59.5\%$, $24.2\%$), and Poland ($59.6\%$, $18.4\%$) lag on both dimensions simultaneously.
    * **Industrial Exposure Without Digital Buffer (Bottom-Right Quadrant):** Germany ($75.9\%$ employment, $39.5\%$ digital skills), Czechia ($77.8\%$, $42.1\%$), and Portugal ($69.5\%$, $28.2\%$) sustain elevated late-career employment in traditional sectors despite sub-$43\%$ older-adult digital readiness, creating vulnerability to AI and automation displacement.
* **Practicing Nurse Density Across Italy, EU & OECD Peers (`fig_ch5_practicing_physicians_per_100k.png`):**
  * Benchmarking standardized practicing nurse headcounts per $100{,}000$ inhabitants (`hlth_rs_prsns`, latest available `2010–2021`) underscores Italy's acute care-workforce bottleneck: **Italy records $481$ practicing nurses per $100{,}000$ inhabitants**, less than half of Ireland ($1{,}017$), roughly one-third of Belgium ($1{,}311$), and nearly one-quarter of Norway ($1{,}822$). Paired with Chapter 4's finding that $27.2\%$ of Italy's Health & Social Work workforce is already aged `55+`, nursing shortages represent a binding physical constraint on ageing-care delivery and age-tech deployment.

---

## 5. Strategic Synthesis & Bridge to Chapter 6

1. **Why Age-Tech & Digital Health Require Human-Capital & Care-Staffing Complementarities:** Chapter 5 demonstrates that technological innovations (telemedicine, remote chronic-care monitoring, workplace automation, and AI decision support) cannot substitute for missing human capital on their own. In Italy, low basic digital proficiency among both older (`30.1%`) and prime-age (`53.8%`) adults, combined with low practicing nurse density ($481$ per $100{,}000$), creates a dual adoption bottleneck on both the patient/worker side and the clinical-delivery side.
2. **Bridge to Chapter 6 (Conclusions, Draghi Competitiveness Parallel & Policy Roadmap):** Chapter 6 synthesizes the empirical evidence from Chapters 2 through 5 into an integrated benchmark matrix across 18 EU and OECD economies, linking Italy's retention, training, digital-skills, and healthcare-capacity gaps directly to Mario Draghi's 2024 EU competitiveness diagnosis and a sequenced Short-, Medium-, and Long-Term policy roadmap.