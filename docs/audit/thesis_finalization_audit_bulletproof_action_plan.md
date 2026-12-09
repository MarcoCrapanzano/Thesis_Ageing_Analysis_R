# Thesis Finalization Audit, Technical Watch-Outs & Bulletproof Action Plan

**Dissertation Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Target Directory:** `docs/audit/thesis_finalization_audit_and_action_plan.md`  

---

## 1. Multi-Disciplinary Evaluation of Current Work

Based on the verified pipeline outputs, summary and econometric tables (`Tables 1.1–1.2` and `Tables 2.1–6.1`), and 41 600-DPI figures (`fig_ch1_*` through `fig_ch6_*`), the dissertation represents a **strong, cohesive MSc Health Economics study**. Its core strength lies in combining cross-national and sub-national demographic/late-career (`55–64`) baselines (`51` nations and `21` Italian NUTS-2 units in the `2025` wave), longitudinal regional panels (`NUTS-2`), macro-fiscal cross-country panels (`43 EU-27/OECD economies`), sectoral decompositions (`NACE Rev. 2`), and digital/healthcare capacity benchmarks (`18 peer economies`) under a transparent, reproducible workflow.

### 1.1. Scientific & Reproducibility Standpoint
* **Strengths:** Multi-level empirical triangulation across independent official repositories (`ISTAT`, `Eurostat`, `WHO GHO`, `World Bank WDI`, `IMF WEO`); explicit cohort filtering (`ind_type` in `isoc_sk_dskl_i21`); refusal to artificially interpolate missing 10-year cohort horizons or missing biennial digital-skills waves (`NA` preserved); and explicit `nan` reporting where harmonized post-2021 Italian hospital-bed data are unavailable (`Table 6.1`).
* **Watch-Outs:** Minor cross-file precision/rounding variations across narratives (`6.8%` vs. `6.80%` on `55–64` adult training; `481` vs. `480.71` on practicing nurses per `100,000`) and ensuring all cross-references consistently point to `fig_ch5_practicing_nurses_per_100k.png`.

### 1.2. Economic Standpoint
* **Strengths:** Establishes structural demographic ageing and `55–64` cohort weight (`24.9%` of Italy's `15–64` working-age population in `2025`; `+5.1 pp` 10-year shift) in Chapter 1; separates chronological age structure (`old-age dependency`) from epidemiological health capital (`HALE`, `30–70` premature NCD mortality, infant mortality); uncovers the asymmetric North–South (`Mezzogiorno`) retention gap (`-1.034***` interaction); links sectoral employment contraction (`-5.709***`) to rapid internal workforce greying; and proves that Italy's digital skills gap is society-wide (`53.8%` at ages `25–54` and `30.1%` at ages `55–74`) rather than an isolated elderly cliff.
* **Watch-Outs:** Several subchapters (`2.3`, `4.4`, `4.5`, `4.6`, `5.3`, `5.4`, `5.5`) discuss institutional or technological mechanisms (telemedicine, EHDS/blockchain, ergonomics/burnout, cross-border mobility, HR analytics) that are conceptually framed rather than directly tested in the regression tables.

### 1.3. Statistical & Visualization Standpoint
* **Strengths:** Transparent reporting of cohort shares, ratios, and 10-year shifts (`Tables 1.1–1.2`), alongside exact sample sizes ($N$), unit-clustered standard errors, and both total $R^2$ and $R^2_{\text{Within}}$; explicit acknowledgment when within-unit explanatory power is low (`R^2_Within = 0.050` in Ch. 2 Model 3; `0.037` in Ch. 3 Model 3; `0.005–0.019` in Ch. 5 Models 1, 3, and 4); and clear visual encodings (age-sex pyramids, pace-vs-level scatters, quadrant plots, dumbbell/gap charts, regional slopes, and trajectory panels).
* **Watch-Outs:** Low statistical power in small-$N$ biennial panels (`Table 5.1`, Models 1–2, $N = 34$ across two biennial waves) and mechanical definition overlap between `Mature Workforce Share 55+` (`1.074**`) and `Employment Rate 55–64` in `Table 4.1` Model (3).

### 1.4. Finance & Public-Balance Standpoint
* **Strengths:** Connects demographic dependency (`+2.690***` in `Table 3.1` Model 4; `+4.073***` in Model 5) and real GDP per capita growth (`-0.478*` to `-0.681**`) directly to sovereign Debt-to-GDP; contrasts Italy's high-debt/high-dependency position (`~134%–135%` Debt-to-GDP; `38.0%` dependency in `2023` and `39.6%` in the `2025` 51-nation benchmark) against Northern European economies with stronger employment and fiscal buffers; and identifies the dependency × premature NCD interaction (`-0.141*`).
* **Watch-Outs:** The empirical regressions model Debt-to-GDP levels/conditional associations using two-way fixed effects rather than a dynamic debt-accumulation identity ($b_t - b_{t-1} = \frac{r_t - g_t}{1 + g_t} b_{t-1} - pb_t$) or pension-expenditure microsimulation.

### 1.5. Econometric Standpoint
* **Strengths:** Appropriate baseline use of Two-Way Fixed Effects (`fixest::feols`) with unit-clustered standard errors (`NUTS-2`, `ISO3`, and `geo_code^nace_r2`) to absorb time-invariant unit heterogeneity and common macro shocks (`2008–2009`, `2011–2012`, `2020–2021`); disciplined framing of coefficients as *within-unit conditional associations* rather than structural causal parameters.
* **Watch-Outs:** Potential time-varying omitted variables (country-specific pension reforms, regional labor subsidies), simultaneity/reverse causality (e.g., regional GDP per capita $\leftrightarrow$ `55–64` employment; sectoral employment size $\leftrightarrow$ `55+` share), small cluster count ($G = 20$ regions in Ch. 2), and serial persistence in slow-moving stock variables (`Debt-to-GDP`, `Digital Skills`, `Hospital Beds`).

---

## 2. Comprehensive Registry of Watch-Outs (Technical, Econometric & Editorial)

| ID | Category | Specific Watch-Out / Vulnerability | Why a Reviewer or Committee Will Flag It |
| :--- | :--- | :--- | :--- |
| **W1** | **Data & Labeling Hygiene** | Ensure all cross-references consistently point to `fig_ch5_practicing_nurses_per_100k.png` (which plots *practicing nurses*, not physicians). | Any stale reference to a *physicians* figure on a chart/text showing *practicing nurses* looks like a copy-paste artifact. |
| **W2** | **Numerical Consistency** | Minor precision/rounding differences across texts (`6.8%` vs. `6.80%` on `55–64` adult training; `481` vs. `480.71` on practicing nurses; `~134%–135%` on Italian Debt-to-GDP; `25.0%` vs. `25.05%` on Ch. 1 `65+` share). | Careful readers cross-checking `Tables 1.1–1.2` and `Table 6.1` against prose in Chapters 1–6 will spot unstandardized rounding unless a clear precision rule is stated. |
| **W3** | **Citation Completeness** | `[p. XX]` placeholders in literature/institutional notes if not replaced with exact page or section identifiers. | Under Sapienza Economics anti-plagiarism guidelines (Arts. 4.1–4.2), incomplete page placeholders should be resolved before final submission. |
| **W4** | **Econometric Identification** | Reverse causality / simultaneity in `Table 2.1` Model 2 (`Log Regional GDP pc (PPS)` $\rightarrow$ `Emp 55–64`, `23.884**`) and `Table 4.1` Model 1 (`Log Sectoral Employment` $\rightarrow$ `Mature Share 55+`, `-5.709***`). | Higher `55–64` employment contributes to regional output; similarly, sectoral hiring or contraction alters both total sectoral employment and the `55+` share. |
| **W5** | **Mechanical Variable Overlap** | In `Table 4.1` Model (3), regressing `Employment Rate 55–64` on `Mature Workforce Share 55+` (`1.074**`) relates indicators with compositional age-group overlap. | An econometrician may argue this reflects accounting/demographic composition rather than a behavioral labor-supply effect. |
| **W6** | **Small-$N$ & Short-Panel Power** | `Table 5.1` Models (1)–(2) rely on $N = 34$ across biennial `2021–2023` digital-skills waves, yielding $R^2_{\text{Within}} = 0.019$ in Model 1. | With two biennial waves and country/year FE, imprecise null slopes (`-0.354`, `0.029`) should not be read as proof of zero long-run relationship. |
| **W7** | **Small Cluster Inference** | Chapter 2 has $G = 20$ regional clusters and Chapter 5 has a short $N = 34$ biennial panel. | Standard asymptotic cluster-robust standard errors can slightly under-reject in small or short panels. |
| **W8** | **Macro-Finance Mechanics** | `Table 3.1` Models (4)–(5) model Debt-to-GDP (`+2.690***` and `+4.073***`) with TWFE rather than a dynamic debt-accumulation identity or lagged debt. | Public-finance specialists may note that Debt-to-GDP is persistent over time, making static TWFE slopes sensitive to serial correlation. |
| **W9** | **Scope Boundary (Tested vs. Conceptual)** | Subchapters on blockchain (`5.5`), wearable sensors (`5.4`), burnout (`4.4`), and HR AI (`4.6`) go beyond the variables in `Tables 2.1–6.1`. | Blending empirical findings with general literature without explicit signposting can blur what the econometric models directly test. |
| **W10** | **Data Vintage Alignment** | Chapter 1 uses the `2025` demographic/cohort wave (`51` nations & `21` Italian NUTS-2 units), Chapter 2 hospital beds span `2002–2020` (`N = 380`), Chapter 3 spans `2000–2023`, and `Table 6.1` shows `nan` for Italy's post-2021 hospital beds. | Reviewers may ask why sample spans, waves, and missing cells vary across chapters unless explained up front in a unified governance table. |

---

## 3. Concrete Action Plan to Make the Thesis Bulletproof

Execute the following four-phase plan in sequence. Phases 1 and 2 require minimal code edits and address the main reviewer scrutiny points; Phases 3 and 4 lock in manuscript polish and oral defense readiness.

### Phase 1: Repository & Numerical Standardization (1–2 Hours)
1. **Confirm Nurse Figure Naming & Captions (`W1`):**
   * Verify that `fig_ch5_practicing_nurses_per_100k.png` is referenced consistently across all chapter narratives, synthesis tables, and figure lists in place of any legacy physician-figure reference.
2. **Lock Single Canonical Numbers Across All Chapters (`W2`):**
   * Standardize prose vs. table precision across all documents (`1` decimal place in prose, `2` decimal places in summary/synthesis tables):
     * Chapter 1 Italy `65+` share (`2025` wave): **`25.0%`** in prose (`25.05%` in `Table 1.1`), `80+` share **`7.9%`** (`7.87%`), and `55–64` share of `15–64` population **`24.9%`** (`24.90%` in `Table 1.2`).
     * Italy `55–64` adult training rate (`2021–2024`): **`6.8%`** in prose (`6.80%` in `Table 6.1`).
     * Italy practicing nurses per `100,000`: **`481`** in prose (`480.71` in `Table 6.1`) vs. **`786`** EU & OECD peer mean (`785.86` in `Table 6.1`).
     * Italy Debt-to-GDP (`2023`): **`~134%–135%`** consistently across Chapter 3, Chapter 6, and manuscript snippets.
3. **Verify Citation & Page/Section Completeness (`W3`):**
   * Ensure `supplementary_academic_literature_snippets_sapienza_compliant.md` and `draghi_report_citations_thesis_defense_matrix.md` use complete bibliographic and report-section/page attributions aligned with Sapienza Economics anti-plagiarism rules (Arts. 4.1–4.2).

### Phase 2: Targeted Econometric Robustness Checks in R (2–3 Hours)
Add a concise **Appendix B: Econometric Robustness & Sensitivity Checks** (1 summary table) to address methodological points `W4–W8`:
1. **Lagged-Regressor Specification (`W4`):** Re-estimate `Table 2.1` (Model 2), `Table 3.1` (Models 2 & 4), and `Table 4.1` (Model 1) using **1-year lagged explanatory variables** ($X_{i,t-1}$) to check sensitivity to contemporaneous feedback between output, employment, and demographic ratios.
2. **Exclude Mechanical Overlap Control (`W5`):** Re-estimate `Table 4.1` Model (3) omitting `Mature Workforce Share 55+` (or replacing it with total population `55–64` share from Chapter 1) to check whether `55–64` training's association with `55–64` employment changes without compositional age-group overlap.
3. **Wild Cluster Bootstrap $p$-Values (`W7`):** For Chapter 2 ($G = 20$ regions) and Chapter 5 ($N = 34$), compute wild cluster bootstrap $p$-values (`fwildclusterboot::boottest` in R) alongside clustered SEs to verify small-sample inference.
4. **First-Difference / Dynamic Debt Check (`W8`):** Re-estimate `Table 3.1` Model (4) in first differences ($\Delta \text{Debt/GDP}_{i,t}$) or with a lagged dependent variable to check robustness to debt persistence.

### Phase 3: Manuscript Framing & Signposting Upgrades (1–2 Hours)
1. **Add a Unified "Data Vintage & Panel Architecture" Summary Table in Chapter 1 (`W10`):**
   * Include a clean 6-row table in Section 1.4 listing Chapter 1's `2025` demographic/cohort baseline (`51` nations & `21` Italian NUTS-2 units, `Tables 1.1–1.2`, 17 figures) and each empirical chapter's (Ch. 2–6) unit of analysis, sample size ($N$), time span (`2002–2024` / `2002–2023`, `2000–2023`, `2005–2024`, `2010–2024`, `2021–2024`), official data sources, and reasons for endpoint differences (e.g., Eurostat regional hospital beds `hlth_rs_bdsrg` ending in `2020`; `isoc_sk_dskl_i21` biennial waves in `2021` and `2023`).
2. **Explicitly Distinguish Empirical Findings from Policy/Conceptual Extensions (`W6`, `W9`):**
   * In Sections `2.3`, `4.4–4.6`, and `5.3–5.5`, use clear transitional signposting so readers clearly distinguish econometric estimates from institutional and technological mechanisms.
   * In Chapter 5 (`Table 5.1`), explicitly note that the null within-country slope in Model (1) ($N = 34$) reflects the **two biennial survey waves (`2021–2023`)** rather than an absence of cross-sectional alignment shown in `fig_ch5_older_workforce_vs_digital_skills.png`.

### Phase 4: Final Pre-Submission Verification & Defense Preparation (1 Hour)
1. **Cross-Reference Audit:** Verify that every table (`Table 1.1`–`1.2` and `Table 2.1`–`6.1`) and every figure (`fig_ch1_*`–`fig_ch6_*`, 41 figures total) is cited in ascending numerical order with matching titles, units (`%`, `pp`, `per 100,000`, `PPS`), and sample sizes.
2. **Rehearsal of Top 5 Commission Questions:** Prepare crisp 60-second answers using `draghi_report_citations_thesis_defense_matrix.md` covering:
   * *Why TWFE rather than causal IV/DiD?* (Multi-country, multi-decade structural scope; transparent conditional associations backed by lagged-regressor checks).
   * *Why does old-age dependency associate with higher Debt-to-GDP (`+2.690***`) but not higher GDP per capita (`0.001` in Model 2)?* (Health capital `HALE`/`30–70` NCD mortality relates to output capacity, whereas pension/healthcare spending formulas relate closely to age ratios and public debt).
   * *Why does Italy's `55–64` employment lag (`60.15%`) despite high healthy longevity (`71.2` years `HALE`) and a `24.9%` `55–64` share of its `15–64` working-age cohort?* (Territorial *Mezzogiorno* retention attenuation `-1.034***`, low Southern female `55–64` employment, low `55–64` adult training `6.80%`, and lower digital skills).
   * *Why is Italy's generational digital gap (`23.7 pp`) smaller than Greece's (`40.4 pp`)?* (Because prime-age Italians `25–54` also sit at `53.8%`, the lowest among the 17 peers).
   * *How does your thesis advance beyond Mario Draghi's 2024 competitiveness report?* (Combines 51-nation and 21-region `2025` demographic/cohort baselines, regional Italian panels, health-capital regressions, NACE Rev. 2 sectoral ageing metrics, and an 18-country benchmark synthesis).
```[cite: 21, 22, 23, 24, 27, 30, 31, 34]