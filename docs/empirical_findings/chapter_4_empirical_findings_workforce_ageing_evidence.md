# Chapter 4 Empirical Findings: Workforce Challenges in Ageing Systems — Sectoral & Cross-National Labor Dynamics

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Repository & Verification Path:** `Thesis_Ageing_Analysis_R` (`02_data_processed/ch4_workforce_ageing/ch4_workforce_panel.csv`, `04_outputs/ch4_workforce_ageing/`)

---

## 1. Executive Synthesis & Thesis Alignment

Chapter 4 represents the central empirical pillar of the thesis (*Pillar 2: Workforce Challenges in Ageing Systems*), bridging the macro-fiscal urgency established in Chapter 3 with the technological and care-capacity adaptation analyzed in Chapter 5. Using harmonized Eurostat Labour Force Survey (`lfsa_egan2`, `lfsi_emp_a`) and Adult Learning (`trng_lfse_01`) data across **Italy, EU-27/EEA, and OECD comparators over 2005–2024**, this chapter investigates how demographic ageing reshapes sectoral employment structures (NACE Rev. 2), late-career labor retention (`55–64` and `65+`), and continuous human-capital investment.

### Core Empirical Takeaways

1. **Structural Workforce Greying Is Fastest in Contracting or Public-Service Sectors (`Table 4.1`, Models 1–2):** Within country-sector cells over time, log sectoral employment exhibits a strongly negative and statistically significant association with the mature (`55+`) workforce share ($\hat{\beta}_1 = -5.709^{***}$, $SE = 1.137$). Sectors experiencing employment contraction or hiring freezes age rapidly via cohort accumulation, whereas expanding sectors dilute age concentration through younger inflows. Simultaneously, higher national older-worker (`55–64`) employment rates raise sectoral mature shares ($\hat{\beta} = +0.284^{***}$ in Model 1; $+0.261^{***}$ in Model 2).
2. **Acute Sectoral Ageing Exposure in Italy's Essential Public & Care Services (`fig_ch4_sectoral_mature_share_italy.png`):** Between 2008 and 2024, every major Italian NACE Rev. 2 sector recorded a double-digit percentage-point surge in workers aged `55+`, led by **Education** ($34.9\%$, $+12.8\text{ pp}$), **Public Administration & Defence** ($34.0\%$, $+18.7\text{ pp}$), **Human Health & Social Work** ($27.2\%$, $+13.3\text{ pp}$), and **Construction** ($25.8\%$, $+15.4\text{ pp}$), compared to $17.9\%$ ($+11.5\text{ pp}$) in Information & Communication.
3. **Italy's Late-Career Retention Paradox (`fig_ch4_cross_country_older_emp_55_64.png` & `fig_ch4_cohort_exit_stepdown_60_64.png`):** Italy holds the **second-highest mature (`55+`) share of total national employment** among benchmark peers ($25.6\%$, trailing only Germany at $27.3\%$), yet ranks **14th out of 17 peers in older-worker (`55–64`) employment rate** ($60.1\%$, roughly $14\text{–}20\text{ pp}$ below Nordic and Central European leaders such as Sweden at $80.5\%$, Czechia at $77.8\%$, Denmark at $76.5\%$, Switzerland at $76.4\%$, Netherlands at $76.2\%$, and Germany at $75.9\%$) and experiences a steep exit cliff after age 65 (`65+` share drops to $\approx 3.3\%$ of national employment vs. $5.2\%\text{–}5.3\%$ in Sweden and Denmark).
4. **Continuous Adult Training Supports Senior (`65+`) Labor Extension (`Table 4.1`, Model 4 & `fig_ch4_older_worker_training_gap.png`):** While adult training participation (`55–64`) has an insignificant contemporaneous slope on aggregate `55–64` employment ($\hat{\beta} = 0.060$, $SE = 0.173$ in Model 3)—which is heavily governed by statutory pension eligibility—it exhibits a **positive, statistically significant within-sector association with senior (`65+`) workforce retention** ($\hat{\beta} = +0.032^{**}$, $SE = 0.012$ in Model 4). Cross-nationally, Italy's `55–64` adult training rate ($\approx 6.9\%$) lags far behind Nordic and Western leaders (Sweden $31.2\%$, Denmark $25.7\%$, Switzerland $19.4\%$, Netherlands $19.4\%$, Finland $18.8\%$).

---

## 2. Data Provenance & Econometric Identification Framework

All figures and regressions in Chapter 4 are programmatically derived from Eurostat Labour Force Survey (`lfsa_egan2` across NACE Rev. 2 sectors `TOTAL`, `C`, `F`, `G`, `J`, `O`, `P`, `Q`, and `lfsi_emp_a`) and Adult Education/Training (`trng_lfse_01`), harmonized via `05_scripts/ch4_workforce_ageing/workforce_ageing_ingestion.py` (`3,200` rows in `ch4_workforce_panel.csv`) and estimated via `03_models/ch4_workforce_ageing/01_ch4_workforce_ageing_econometrics_1.0.0.R`.

### Multi-Dimensional Fixed-Effects & Inference Standards
* **Country-Sector Fixed Effects ($\alpha_{i,s} = \text{geo\_code} \times \text{nace\_r2}$):** Models (1), (2), and (4) in `Table 4.1` include interacted country-by-sector fixed effects alongside year fixed effects ($\gamma_t$), absorbing time-invariant national institutions as well as sector-specific physical demands, occupational licensing, and baseline age profiles within each country.
* **Country Fixed Effects ($\alpha_i = \text{geo\_code}$):** Model (3) estimates national older-worker (`55–64`) employment rates with country and year fixed effects ($N = 273$ country-years).
* **Cluster-Robust Inference & Identification Boundary:** Standard errors are clustered at the sovereign country level (`geo_code`) across all four specifications to account for arbitrary serial correlation and cross-sectoral correlation within countries. Consistent with the repository's methodological audit, all estimates represent *within-unit conditional associations* rather than structural causal parameters.

---

## 3. Econometric Evidence (`Table 4.1`: Sectoral & Cross-National Panel Regressions, 2005–2024)

| Regressor / Diagnostic | Model (1): Mature Share `55+` (%) | Model (2): Mature & Training | Model (3): Emp. Rate `55–64` (%) | Model (4): Senior `65+` Share (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Log Sectoral Employment (Thousands)** | `-5.709***` `(1.137)` | — | — | — |
| **Older-Worker Employment Rate `55–64` (%)** | `0.284***` `(0.081)` | `0.261***` `(0.076)` | — | — |
| **Pre-Retirement Cohort Share `55–64` (%)** | — | — | — | `-0.005` `(0.015)` |
| **Adult Training Participation `55–64` (%)** | — | `-0.038` `(0.065)` | `0.060` `(0.173)` | `0.032**` `(0.012)` |
| **Mature Workforce Share `55+` (%)** | — | — | `1.074**` `(0.505)` | — |
| **Observations ($N$)** | `1907` | `1907` | `273` | `1806` |
| **$R^2$ (Total)** | `0.915` | `0.909` | `0.961` | `0.865` |
| **$R^2_{\text{Within}}$** | `0.193` | `0.128` | `0.151` | `0.029` |
| **Year FE (`year`)** | Yes | Yes | Yes | Yes |
| **Country × Sector FE (`geo_code^nace_r2`)** | Yes | Yes | — | Yes |
| **Country FE (`geo_code`)** | — | — | Yes | — |

*Notes:* Standard errors clustered by country in parentheses. $* p < 0.1$, $** p < 0.05$, $*** p < 0.01$. Sample covers Italy, EU-27/EEA, and OECD comparators across NACE Rev. 2 sectors (`C`, `F`, `G`, `J`, `O`, `P`, `Q`), 2005–2024. Source: `04_outputs/ch4_workforce_ageing/table_ch4_workforce_regressions.md`.

### Analytical Interpretation of Econometric Results

1. **Sectoral Contraction vs. Retention Mechanics (Models 1 & 2):**
   * **Model (1)** demonstrates two distinct drivers of sectoral workforce ageing ($R^2_{\text{Within}} = 0.193$):
     * **Denominator Contraction Effect:** A $10\%$ contraction in sectoral employment (`Log Sectoral Employment` $= -5.709^{***}$, $p < 0.01$) is associated with roughly a $+0.57\text{ pp}$ rise in the sectoral `55+` share. When sectors downsize or freeze entry-level recruitment, incumbent cohorts age in place without younger replacement inflows.
     * **Retention Expansion Effect:** A $1\text{ pp}$ increase in the national `55–64` employment rate raises the sectoral mature worker share by $+0.284\text{ pp}$ ($p < 0.01$; $+0.261\text{ pp}$ in Model 2), reflecting extended working lives across industries.
   * **Model (2)** shows that contemporaneous adult training (`55–64`) does not mechanically inflate the `55+` headcount share (`-0.038`, $SE = 0.065$), as training intensity varies substantially across expanding digital/service economies versus contracting industrial sectors.
2. **National Older-Worker Employment Dynamics (Model 3):**
   * At the national level ($N = 273$, $R^2 = 0.961$, $R^2_{\text{Within}} = 0.151$), the mature workforce share (`55+`) is strongly and positively associated with the `55–64` employment rate ($\hat{\beta} = 1.074^{**}$, $SE = 0.505$), whereas contemporaneous training participation (`55–64`) shows an imprecise positive point estimate (`0.060`, $SE = 0.173$), underscoring that statutory retirement ages and pension rules dominate aggregate `55–64` participation levels while training operates primarily on productivity and post-65 retention.
3. **Lifelong Learning and Senior (`65+`) Labor Extension (Model 4):**
   * Conditional on country-sector and year fixed effects ($N = 1,806$), higher adult education and training participation among `55–64` workers is positively and significantly associated with a higher senior (`65+`) employment share within sectors ($\hat{\beta} = 0.032^{**}$, $SE = 0.012$), even after controlling for the size of the preceding `55–64` pre-retirement cohort (`-0.005`, $SE = 0.015$). Workers whose human capital is updated in their late fifties and early sixties are significantly more likely to remain active past statutory retirement thresholds.

---

## 4. Visual & Comparative Evidence Across the 4 Workforce Figures

### 4.1 Sectoral Ageing Concentration Across Italy's Economy (2008–2024)

* **Sectoral Workforce Ageing Across Italy's Economy (`fig_ch4_sectoral_mature_share_italy.png`):**
  * Tracking the `55+` share of sectoral employment in Italy between 2008 and 2024 exposes a massive structural shift concentrated in public-mission and physically demanding sectors:
    * **Education (`P`):** Rose from $22.1\%$ in 2008 to **$34.9\%$** in 2024 ($+12.8\text{ pp}$)—meaning more than one in three education professionals is now aged $55$ or older.
    * **Public Administration & Defence (`O`):** Recorded the sharpest surge ($+18.7\text{ pp}$), jumping from $15.3\%$ to **$34.0\%$** following prolonged public-sector turnover freezes.
    * **Human Health & Social Work (`Q`):** Nearly doubled from $13.9\%$ to **$27.2\%$** ($+13.3\text{ pp}$), creating an imminent retirement wave among physicians, nurses, and care personnel precisely as elderly care demand expands.
    * **Construction (`F`) & Manufacturing (`C`):** Construction surged $+15.4\text{ pp}$ (from $10.4\%$ to **$25.8\%$**) and Manufacturing rose $+13.2\text{ pp}$ (from $8.9\%$ to **$22.1\%$**), raising acute ergonomic, occupational-health, and tacit-knowledge transfer risks.
    * **Wholesale & Retail Trade (`G`) & ICT (`J`):** Trade reached **$22.9\%$** ($+11.1\text{ pp}$), while Information & Communication (`J`) remained the youngest sector at **$17.9\%$** ($+11.5\text{ pp}$ from $6.4\%$ in 2008).

### 4.2 Cross-National Retention & Senior Exit Step-Downs (2021–2024)

* **Older-Worker Employment Rates Across Italy, EU & OECD Peers (`fig_ch4_cross_country_older_emp_55_64.png`):**
  * Across 17 European and OECD benchmark economies (`2021–2024`), older-worker (`55–64`) employment rates span more than $21\text{ pp}$, partitioning countries into three tiers:
    * **High-Retention Leaders (`74%–81%`):** Sweden ($80.5\%$), Czechia ($77.8\%$), Denmark ($76.5\%$), Switzerland ($76.4\%$), Netherlands ($76.2\%$), Germany ($75.9\%$), Finland ($74.7\%$), and Norway ($74.2\%$).
    * **Intermediate Performers (`64%–70%`):** Portugal ($69.5\%$), Ireland ($69.2\%$), and Spain ($64.7\%$).
    * **Low-Retention Lagging Cluster (`59%–62%`):** France ($62.0\%$), Belgium ($60.5\%$), **Italy ($60.1\%$)**, Austria ($60.0\%$), Poland ($59.6\%$), and Greece ($59.5\%$).
* **Senior (`65+`) vs. Total Mature (`55+`) Employment Share (`fig_ch4_cohort_exit_stepdown_60_64.png`):**
  * Comparing the total `55+` employment share against the `65+` employment share illustrates the abruptness of late-career labor-market exit.
  * **Italy exhibits the second-highest total `55+` workforce share ($25.6\%$, behind only Germany at $27.3\%$)** because its prime-age cohort (`25–54`) has shrunk faster than in peer countries. Yet Italy's **`65+` employment share drops sharply to $\approx 3.3\%$** (implying a $22.3\text{ pp}$ cliff between `55–64` and `65+`), trailing Sweden ($5.3\%$ `65+` share), Denmark ($5.2\%$), Norway ($4.9\%$), Netherlands ($4.6\%$), Portugal ($4.5\%$), Finland ($4.5\%$), and Ireland ($4.4\%$).

### 4.3 The Adult Upskilling & Lifelong Learning Divide (2021–2024)

* **Older-Worker Employment vs. Continuous Adult Training (`fig_ch4_older_worker_training_gap.png`):**
  * Cross-plotting `55–64` employment rates against `55–64` adult education and training participation (`trng_lfse_01`) reveals a clear structural clustering across Europe:
    * **High-Retention / High-Upskilling Regime:** Nordic economies and the Netherlands/Switzerland pair `74%–81%` older-worker employment with `13%–31%` continuous adult training (Sweden $31.2\%$, Denmark $25.7\%$, Netherlands $19.4\%$, Switzerland $19.4\%$, Finland $18.8\%$, Norway $13.5\%$).
    * **Low-Retention / Low-Upskilling Trap:** Southern and Central-Western peers cluster in the bottom-left quadrant, combining `59.5%–62.0%` employment with sub-$10\%$ adult training—including France ($9.8\%$), Austria ($9.6\%$), Belgium ($9.2\%$), **Italy ($6.9\%$)**, Poland ($5.1\%$), and Greece ($1.4\%$).
    * **Industrial Retention Outliers (`DEU`, `CZE`):** Germany ($75.9\%$ employment, $4.7\%$ training) and Czechia ($77.8\%$ employment, $7.2\%$ training) achieve high `55–64` retention through industrial labor demand and pension-age alignment despite modest formal training rates—making them vulnerable to skill obsolescence as automation and digital tools advance (examined directly in Chapter 5).

---

## 5. Strategic Synthesis & Bridge to Chapter 5

1. **Key Structural Diagnosis for Italy & European Firms:**
   * Italy's workforce challenge is **dual-edged**: its active labor force is already among the oldest in Europe ($25.6\%$ aged `55+`, rising above $34\%$ in Education and Public Administration and $27.2\%$ in Health & Social Work), yet its `55–64` employment rate ($60.1\%$) and `55–64` adult training rate ($6.9\%$) remain near the bottom of EU/OECD benchmarks.
   * Because `Table 4.1` (Model 4) shows that adult training (`55–64`) significantly supports post-65 labor continuation ($\hat{\beta} = +0.032^{**}$), under-investing in mid- and late-career upskilling accelerates premature labor exit and aggravates succession bottlenecks in public administration, healthcare, and manufacturing.
2. **Bridge to Chapter 5 (Technological Adaptation & Healthcare Capacity):**
   * Extending working lives and sustaining productivity in ageing sectors depends directly on **digital skill readiness** (`55–74` vs. `25–54`) and **healthcare system staffing** (`nurses` and `hospital beds` per 100k). Chapter 5 tests how intergenerational digital divides and healthcare workforce capacity interact with older-worker retention and upskilling across EU and OECD economies.

---

### Save, Commit & Push to `main`

```bash
git add docs/ch4_empirical_findings.md
git commit -m "docs: add Chapter 4 sectoral and cross-national workforce findings"
git push origin main
git status -s
```