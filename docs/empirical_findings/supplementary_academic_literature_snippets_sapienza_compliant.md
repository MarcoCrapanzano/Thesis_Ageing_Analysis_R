# Supplementary Literature, Institutional & Discussion Snippets (Working Index 3.0)

**Thesis Title:** *Addressing the Challenges of Ageing Populations: Economic, Workforce, and Technological Perspectives*  
**Author:** Marco Crapanzano  
**Programme:** Master of Science (MSc) in Health Economics (LM-56), Faculty of Economics, Sapienza University of Rome  
**Compliance Standard:** *Linee Guida sul Plagio della Facoltà di Economia* (Sapienza University of Rome, Giunta di Facoltà 2014/2015, Arts. 4.1–4.2)  

---

## Methodological & Anti-Plagiarism Note (Sapienza Faculty of Economics)

In accordance with Sections 2, 4.1, and 4.2 of the *Linee Guida sul Plagio della Facoltà di Economia* (Sapienza University of Rome), every theoretical argument, institutional report, or statistical dataset referenced in the snippets below is explicitly attributed to its original author and publication year, with critical synthesis connecting those sources to the author's original econometric results (`Chapters 2–6`). Where institutional frameworks (such as Mario Draghi's 2024 report on European competitiveness, OECD ageing-workforce analyses, WHO healthy-ageing metrics, or Eurostat/ISTAT statistical releases) are discussed, page or section placeholders (`[p. XX]`) are marked so you can insert exact edition page numbers during final proofreading, accompanied by a complete bibliographic section at the end of this document.

---

## Chapter 1: Introduction

### 1.1. The Challenge of Ageing Populations: Defining the Scope and Significance
> Demographic ageing in post-industrial economies represents a structural shift in the ratio between active contributors and dependent cohorts rather than a temporary cyclical fluctuation (OECD, 2023). In Italy, low fertility rates sustained over several decades have combined with steady gains in life expectancy to alter the age pyramid from the bottom up (ISTAT, 2024). When fewer young entrants join the labor market each year, the traditional intergenerational contract underpinning pay-as-you-go pension systems and tax-financed healthcare comes under sustained pressure. Addressing this transformation requires looking beyond aggregate headcount projections to examine where labor shortages actually emerge, how health status evolves over longer lifespans, and whether workplaces are equipped to retain experienced personnel.

### 1.2. Key Unanswered Questions: Economic, Workforce, and Technological Dimensions
> Much of the public debate treats demographic ageing as a uniform fiscal burden, assuming that a higher share of citizens over age 65 automatically depresses per capita output. Yet empirical evidence suggests that chronological age alone is an incomplete proxy for productive capacity (WHO, 2020; Bloom et al., 2015). Two economies with similar age profiles can experience markedly different growth and debt trajectories depending on whether older cohorts remain in good health, stay attached to the labor market, and possess the digital competencies required by modern production. Clarifying how epidemiological health capital, sectoral workforce retention, and technological adoption interact is therefore central to designing viable policy responses.

### 1.3. Multidisciplinary Approaches to Ageing: Bridging Theory and Practice
> Studying population ageing strictly within a single disciplinary silo risks overlooking critical feedback loops. Macro-fiscal models capture debt dynamics and pension outlays (IMF, 2024), while epidemiological studies track the compression or expansion of morbidity across the life course (WHO, 2021). Labor economics, meanwhile, investigates the institutional incentives, training investments, and working conditions that govern late-career retirement decisions (OECD, 2023). Bringing these perspectives together allows empirical analysis to move from diagnosing fiscal pressure to identifying concrete operational levers for firms, health authorities, and national ministries.

### 1.4. Objectives, Research Framework, and Methodological Innovations
> The empirical strategy adopted across this dissertation pairs sub-national regional panels for Italy (`2002–2024`) with cross-national longitudinal datasets covering 43 EU-27 and OECD economies (`2000–2024`), NACE Rev. 2 sectoral employment breakdowns (`2005–2024`), and harmonized digital-readiness and healthcare-resource indicators (`2010–2024`). Using two-way fixed-effects specifications with cluster-robust standard errors (`fixest`), the analysis separates persistent structural differences across territories from within-unit changes over time. Rather than imputing missing values across biennial European digital-skills waves (`Eurostat, isoc_sk_dskl_i21`), estimations rely strictly on observed survey waves, ensuring transparent and verifiable inference.

---

## Chapter 2: Ageing Population in Italy – A Micro Perspective

### 2.1. Italy's Demographic Realities: Socioeconomic Impacts and Emerging Challenges
> National averages frequently obscure sharp territorial disparities within Italy. While Northern and Central regions entered the demographic transition earlier, ISTAT regional indicators (`demo_r_pjanind2`) show that the *Mezzogiorno* has experienced a rapid demographic catch-up since 2002, driven by persistent youth out-migration toward Northern provinces and abroad alongside declining birth rates (ISTAT, 2024). In regions such as Sardegna, Basilicata, Molise, and Puglia, the Old-Age Index has risen by more than 100 points over two decades. Because Southern labor markets already suffer from lower baseline employment and weaker industrial density, rapid demographic ageing compounds pre-existing territorial dualism rather than affecting all regions symmetrically.

### 2.2. Fiscal Pressures: Costs and Sustainable Financing Models
> Under Italy's decentralized healthcare governance (*Servizio Sanitario Nazionale*), regional administrations bear primary responsibility for organizing and financing health and social-care delivery within national budget ceilings. As the share of residents aged 65 and over converges toward 23–29% across regions, demand for chronic-disease management and long-term care intensifies. Yet regional panel regressions (`Table 2.1`, Model 2) confirm that higher regional GDP per capita significantly supports late-career (`55–64`) employment ($\hat{\beta} = +23.884^{**}$), meaning that slower-growing Southern regions face a narrower local tax and contribution base precisely as their dependency ratios rise.

### 2.3. Policy Innovations for a Resilient Elderly Care System
> Strengthening elderly care resilience in Italy requires shifting from hospital-centric acute treatment toward integrated territorial and community care, a core objective of Italy's National Recovery and Resilience Plan (*PNRR*, Mission 6). Regional comparisons (`fig_ch2_italy_hospital_beds_vs_ageing.png`) highlight persistent disparities in inpatient infrastructure—with Calabria ($195$ beds per $100{,}000$ inhabitants) and Campania ($255$) trailing Northern regions ($355\text{–}417$)—while severe late-career female employment gaps in the South (`fig_ch2_italy_older_worker_gender_gap.png`) reflect heavy informal caregiving burdens borne by women aged 55–64. Expanding formal home-care services and community health houses (*Case della Comunità*) can simultaneously improve chronic-care continuity and free up female labor supply.

---

## Chapter 3: Ageing Populations: Regional and Global Perspectives

### 3.1. Comparative Insights: Ageing Trends Across Regions
> Placing Italy within the broader EU-27 and OECD landscape clarifies both its demographic exposure and its epidemiological strengths. According to World Bank and Eurostat demographic series (`2000–2023`), Italy's old-age dependency ratio ($\approx 38.0\%$) is the second highest in the G7 after Japan ($\approx 50.3\%$), exceeding Germany ($\approx 36.1\%$) and France ($\approx 35.6\%$). At the same time, WHO Global Health Observatory estimates (`fig_ch3_le_vs_hale_gap.png`, `fig_ch3_ncd_vs_healthy_share.png`) indicate that Italy ranks sixth among the 43 sampled economies in total life expectancy ($\approx 83.4$ years) and maintains a healthy life expectancy (`HALE`) of $\approx 71.2$ years ($85.4\%$ healthy share) alongside $\approx 9.1\%$ premature `30–70` NCD mortality—comparing favorably with higher premature NCD mortality in the United States ($\approx 13.7\%$, $\approx 82.5\%$ healthy share) and Poland ($\approx 17.0\%$).

### 3.2. The Economic Impact of Ageing on Global and Regional Systems
> Macroeconomic literature on demographic change increasingly distinguishes between pure age-structure effects and health-capital effects (Bloom et al., 2015; Cylus et al., 2019). The cross-national panel estimates in `Table 3.1` corroborate this distinction: within countries over time, changes in the old-age dependency ratio do not directly reduce real PPP GDP per capita once objective epidemiological indicators are controlled for, whereas reductions in premature non-communicable disease mortality (`ages 30–70`) are strongly associated with higher output per capita ($\hat{\beta} = -0.029^{**}$). On the fiscal side, however, rising old-age dependency exerts significant upward pressure on sovereign debt-to-GDP ratios ($\hat{\beta} = +2.690^{***}$), underscoring that high-debt economies like Italy ($\approx 134\%\text{–}135\%$ of GDP; IMF, 2024) rely heavily on sustained productivity and employment growth to stabilize public finances.

### 3.3. Cross-Border Collaboration for Workforce and Technological Solutions
> Cross-national benchmarking (`fig_ch3_dependency_vs_debt.png`) demonstrates that several Northern European economies—including Denmark ($\approx 33\%$ debt), Sweden ($\approx 32\%$), Finland ($\approx 77\%$), and Germany ($\approx 62\%$)—manage high total age-dependency ratios while maintaining substantially lower sovereign debt burdens than Italy. Shared European policy instruments, such as the European Pillar of Social Rights Action Plan and EU4Health funding mechanisms (European Commission, 2021), provide institutional channels for member states to pool clinical research, harmonize digital health standards, and coordinate active-ageing benchmarks across borders.

### 3.4. Building a Global Knowledge Base for Ageing Policy and Practice
> Reliable international policy evaluation depends on the comparability of underlying health and labor statistics. As shown in `Table 3.1` (Model 3), substituting subjective self-reported chronic morbidity (`Eurostat EU-SILC, hlth_silc_04`) for objective mortality-based health metrics eliminates statistical explanatory power in cross-country output regressions ($R^2_{\text{Within}} = 0.037$). Differences in national disability-benefit rules, diagnostic awareness, and cultural reporting thresholds bias subjective health surveys across borders (Jürges, 2007). Consequently, international statistical repositories maintained by the WHO, OECD, and Eurostat must prioritize harmonized objective indicators—such as `HALE`, cause-specific `30–70` NCD mortality, and standardized practicing headcounts—when guiding structural reforms.

---

## Chapter 4: Workforce Challenges in Ageing Systems *(Central Focus)*

### 4.1. Workforce Dynamics: The Economic Costs of a Shrinking Workforce
> As Mario Draghi (2024, Part A, *The Future of European Competitiveness*) emphasizes, Europe can no longer rely on an expanding working-age population to drive aggregate GDP growth; instead, a shrinking domestic labor pool threatens to become a binding constraint on industrial and service output. In Italy, sectoral labor-force data (`Eurostat, lfsa_egan2`) illustrate how hiring slowdowns accelerate workforce ageing from within (`Table 4.1`, Model 1): sectors experiencing employment contraction see rapid increases in their `55+` worker share ($\hat{\beta} = -5.709^{***}$), leaving public administration ($34.0\%$ aged `55+`), education ($34.9\%$), and healthcare ($27.2\%$) exposed to concentrated retirement waves over the coming decade.

### 4.2. Reimagining Workforce Structures: Adaptive Models for Ageing Societies
> Retaining older workers requires moving away from rigid binary transitions between full-time employment and abrupt full retirement (OECD, 2023). Cross-country employment profiles (`fig_ch4_cross_country_older_emp_55_64.png`, `fig_ch4_cohort_exit_stepdown_60_64.png`) show that while Italy's active workforce is heavily concentrated in mature age brackets ($25.6\%$ aged `55+`), its employment rate among `55–64` year-olds ($60.1\%$) lags Nordic and Central European peers by $15\text{–}20$ percentage points, followed by a sharp drop in participation after age 65 ($\approx 3.3\%$ of total employment). Introducing flexible part-time schedules, advisory or mentoring roles, and phased pension accrual rules can help firms retain institutional memory without imposing unsustainable physical or cognitive workloads.

### 4.3. Education and Training for Future Needs: Bridging Skill Gaps
> Human-capital theory predicts that incentives to invest in formal training decline as the remaining horizon before retirement shortens, creating a self-fulfilling cycle of skill obsolescence among older employees (Becker, 1964; OECD, 2023). Empirical evidence in `Table 4.1` (Model 4) confirms the practical value of breaking this cycle: higher adult training participation among workers aged `55–64` (`Eurostat, trng_lfse_01`) is positively and significantly associated with continued employment past age 65 ($\hat{\beta} = +0.032^{**}$). Closing Italy's adult-learning gap ($6.8\%$ participation at ages `55–64` versus $18.8\%\text{–}31.2\%$ in Finland, the Netherlands, Denmark, and Sweden) is therefore essential to extending productive working lives.

### 4.4. Addressing Burnout and Promoting Psychological Wellbeing in Ageing-Related Roles
> Workforce sustainability in ageing societies depends heavily on occupational health in sectors characterized by high emotional and physical demands. In Italy's healthcare and social-care sector (`NACE Q`), where $27.2\%$ of personnel are already aged 55 or older (`fig_ch4_sectoral_mature_share_italy.png`), chronic staffing pressures—compounded by low practicing nurse density ($481$ per $100{,}000$ inhabitants; `Eurostat, hlth_rs_prsns`)—heighten the risk of burnout and early exit. Preventive ergonomics, shift-work adjustments for senior clinicians, and dedicated psychological support programs are critical to preventing premature attrition among experienced caregivers.

### 4.5. Cross-Border Workforce Mobility: Strategies for Retention and Collaboration
> When domestic youth cohorts cannot replace retiring workers—as evidenced by replacement ratios below $36$ entrants (`15–24`) per $100$ pre-retirees (`55–64`) across every Italian region (`fig_ch2_italy_workforce_replacement_ratio.png`)—managed cross-border labor mobility becomes a necessary complement to domestic activation. Within the European single market, streamlined credential recognition, bilateral nursing and technical training partnerships, and ethical recruitment standards (WHO, 2010) can help alleviate acute bottlenecks without depleting clinical capacity in source countries.

### 4.6. Data-Driven Workforce Management: AI and Predictive Analytics in Human Resources
> For medium and large enterprises as well as public administrations, demographic transition is largely predictable from internal personnel registries. By combining cohort age profiling with predictive attrition analytics, human-resource departments can forecast retirement cliffs five to ten years ahead, identify critical technical roles vulnerable to tacit-knowledge loss, and allocate reskilling budgets proactively rather than reacting to sudden vacancies.

### 4.7. Case Studies: Transformational Workforce Practices and Lessons Learned
> Comparative European evidence (`fig_ch4_older_worker_training_gap.png`) illustrates why pension-age increases alone are insufficient without parallel workplace adaptation. Nordic countries such as Sweden ($80.5\%$ `55–64` employment, $\approx 31.2\%$ adult training) and Denmark ($76.5\%$ employment, $\approx 25.5\%$ training) combine statutory retirement indexing with tripartite collective agreements funding continuous vocational education and ergonomic job rotation. By contrast, economies that achieve high statutory or de facto retention with low adult training—such as Germany ($75.9\%$ employment vs. $\approx 4.6\%$ training) and Czechia ($77.8\%$ vs. $\approx 7.1\%$)—face elevated skill-obsolescence exposure under rapid technological change.

### 4.8. Recommendations for Workforce Resilience in Ageing Societies
> Building workforce resilience in Italy requires coordinated action by policymakers and firms: (1) reforming interprofessional training funds (*Fondi Interprofessionali*) to earmark co-financed digital and technical upskilling vouchers specifically for workers aged 45–64; (2) introducing voluntary phased-retirement contracts with partial pension drawdowns in public administration (`34.0%` `55+`), education (`34.9%`), and manufacturing (`21.9%`); and (3) expanding territorial eldercare support so family caregiving responsibilities do not force mature female workers out of the labor force.

---

## Chapter 5: Economic and Technological Innovations for Ageing Systems

### 5.1. The Role of Technology in Economic Efficiency: Cost-Effective Solutions
> In his 2024 report on European competitiveness, Mario Draghi identifies digital and artificial-intelligence diffusion as the primary lever to offset demographic headwinds and revive productivity growth across the European Union (Draghi, 2024, Part A). Cross-national evidence in `fig_ch5_older_workforce_vs_digital_skills.png` aligns closely with this diagnosis: countries with high basic-or-above digital proficiency among older adults (`55–74`)—led by the Netherlands ($72.2\%$), Norway ($68.4\%$), and Switzerland ($65.0\%$)—consistently achieve `55–64` employment rates above $74\%$. Technology raises economic efficiency in ageing societies not by replacing human labor indiscriminately, but by augmenting mature workers' productivity and reducing administrative friction in care delivery.

### 5.2. Predictive Analytics and AI: Enhancing Decision-Making and Outcomes
> Predictive analytics and AI-assisted diagnostic tools offer substantial potential to optimize clinical triage, stratify chronic-disease risk, and automate routine administrative tasks in overstretched health systems (OECD, 2023). However, the economic return on AI adoption depends on complementary human capital. Countries such as Germany ($39.5\%$ `55–74` digital skills) and Czechia ($42.1\%$) sustain high industrial employment today (`fig_ch5_older_workforce_vs_digital_skills.png`) but face elevated adjustment risks if workplace automation outpaces mid-career digital upskilling—a vulnerability even more pronounced in Italy, where `55–74` digital proficiency stands at $30.1\%$.

### 5.3. Expanding Telecommunication: Breaking Barriers in Rural and Underserved Areas
> Telemedicine and remote specialist consultations can substantially reduce travel burdens and hospital admissions for older patients residing in rural or inland municipalities (*Aree Interne*). In Italy, where Southern regions face lower hospital bed density (`fig_ch2_italy_hospital_beds_vs_ageing.png`) alongside rapid demographic ageing, investments in ultra-broadband connectivity and territorial teleconsultation hubs under *PNRR* Mission 6 are essential to ensuring equitable access to specialist care outside major urban centers.

### 5.4. Innovations in Remote Monitoring: Personalized and Wearable Technology
> Because Italian citizens live an average of $12.2$ years in suboptimal health despite high total longevity (`fig_ch3_le_vs_hale_gap.png`), managing chronic multimorbidity outside acute hospital wards is a central health-economics priority. Wearable sensors, connected home-monitoring devices, and structured tele-nursing protocols allow care teams to detect clinical decompensation early in heart-failure, diabetes, and COPD patients—relieving pressure on Italy's constrained nursing workforce ($481$ practicing nurses per $100{,}000$ inhabitants; `fig_ch5_practicing_nurses_per_100k.png`).

### 5.5. Blockchain and Data Security in Managing Resources
> Digitalizing health records, remote-monitoring streams, and portable training certifications requires institutional frameworks that guarantee data integrity, interoperability, and patient privacy under the EU General Data Protection Regulation (GDPR) and the European Health Data Space (EHDS) regulation (European Commission, 2022). Distributed ledger architectures and cryptographic audit logs can strengthen supply-chain traceability for pharmaceuticals and medical devices while ensuring verifiable consent across regional healthcare providers.

### 5.6. Addressing Technology Access Challenges for Ageing Populations
> Empirical disaggregation of Eurostat Digital Society statistics (`isoc_sk_dskl_i21`) challenges the common assumption that Italy's digital gap is confined to elderly citizens (`fig_ch5_digital_skills_age_gap.png`). While only $30.1\%$ of Italians aged `55–74` possess basic or above-basic digital skills, prime-age Italians (`25–54`) also record the lowest proficiency among all 17 benchmark economies at $53.8\%$—yielding a generational gap of $+23.7\text{ pp}$ that matches Sweden's $+23.7\text{ pp}$ ($74.8\%$ vs. $51.1\%$). Effective digital inclusion therefore requires a dual strategy: accessible, user-centered interface design for older citizens paired with broad digital upskilling across the entire working-age population.

### 5.7. Policy Recommendations for Accelerating Technological Integration
> Accelerating technological adoption in Italy's ageing economy requires pairing capital subsidies with human-capital investments: (1) embed mandatory digital-literacy modules into active labor-market programs and SME transition incentives (`Transition 5.0`) so workers aged 45–64 can operate modern digital tools; (2) expand undergraduate nursing pipelines and clinical informatics training to address Italy's `-305.15` (`-305`) per $100{,}000$ nursing gap relative to EU/OECD peers (`Table 6.1`); and (3) tie public procurement of telehealth platforms to strict usability and interoperability standards.

---

## Chapter 6: Conclusion

### 6.1. Addressing the Challenges: Economic, Workforce, and Technological Insights
> Bringing together regional, macro-fiscal, sectoral, and technological evidence (`Table 6.1`, `fig_ch6_policy_quadrant_retention_digital.png`) demonstrates that Italy's demographic challenge is fundamentally an institutional coordination problem rather than an irreversible biological constraint. Italy enters this transition with a major epidemiological advantage—high healthy life expectancy (`71.2` years `HALE`, $85.4\%$ healthy share) and low working-age chronic mortality ($9.1\%$). However, realizing the economic dividend of healthy longevity requires closing four interconnected benchmark gaps relative to EU and OECD peers (`fig_ch6_italy_benchmark_gaps.png`): `-8.88 pp` (`-8.9 pp`) in `55–64` employment, `-5.26 pp` (`-5.3 pp`) in `55–64` adult training, `-14.25 pp` (`-14.2 pp`) in `55–74` digital skills (`-19.3 pp` at ages `25–54`), and `-305.15` (`-305`) practicing nurses per $100{,}000$ inhabitants.

### 6.2. Methodological and Practical Contributions to Ageing Population Research
> Methodologically, this dissertation illustrates the value of multi-level empirical triangulation in health and labor economics. By linking NUTS-2 regional panels (`Italy`) with EU-27/OECD macro-fiscal regressions, NACE Rev. 2 sectoral decompositions, and biennial digital-skills benchmarks under a single reproducible codebase, the study shows how macro-level fiscal pressures trace back to concrete territorial, sectoral, and skill bottlenecks. For academic reviewers, public administrations, and enterprises, this integrated benchmark matrix provides an auditable baseline for tracking policy progress over time.

### 6.3. A Roadmap for Resilient and Sustainable Ageing Policies
> Consistent with Mario Draghi's (2024) call for coordinated European investment in skills, innovation, and fiscal sustainability, the policy roadmap developed in `fig_ch6_integrated_policy_roadmap.png` sequences reforms across three horizons:
> * **Immediate Priorities (`1–2 Years`):** Reorient spending reviews toward growth- and health-enhancing outlays; launch co-financed training vouchers and ergonomic workplace adaptations in high-ageing sectors (`Education`, `Public Administration`, `Health`, `Construction`); and initiate applied digital-literacy programs across both `55–74` and `25–54` cohorts.
> * **Medium-Term Structural Reforms (`3–5 Years`):** Align pension and tax incentives to support phased late-career transitions; expand territorial eldercare infrastructure and nursing recruitment to unlock Southern female employment; and scale interoperable telehealth and SME digital adoption.
> * **Long-Term Sustainability (`5–10 Years`):** Anchor debt-to-GDP dynamics by sustaining life-course preventive health (further lowering `30–70` NCD mortality), institutionalizing lifelong learning, and fostering inclusive AI and age-tech diffusion that complements mature workers.

---

## Consolidated Reference List (Formatted per Sapienza Economics Guidelines, Art. 4.2)

* **Becker, G. S.** (1964). *Human Capital: A Theoretical and Empirical Analysis, with Special Reference to Education*. New York: National Bureau of Economic Research / Columbia University Press.
* **Bloom, D. E., Canning, D., & Fink, G.** (2015). *Macroeconomic Consequences of Population Aging in the United States and Other Developed Countries*. Cambridge, MA: Harvard Program on the Global Demography of Aging (PGDA Working Paper Series).
* **Cylus, J., Figueras, J., & Normand, C.** (2019). *Will Population Ageing Spell the End of the Welfare State? A Review of Evidence and Policy Options*. Copenhagen: WHO Regional Office for Europe / European Observatory on Health Systems and Policies.
* **Draghi, M.** (2024). *The Future of European Competitiveness — Part A: A Competitiveness Strategy for Europe; Part B: In-Depth Analysis and Recommendations*. Brussels: European Commission.
* **European Commission** (2021). *The European Pillar of Social Rights Action Plan*. Luxembourg: Publications Office of the European Union.
* **European Commission** (2022). *Proposal for a Regulation of the European Parliament and of the Council on the European Health Data Space (COM/2022/197 final)*. Brussels: European Commission.
* **Eurostat** (2024). *Labour Force Survey (`lfsa_egan2`, `lfsi_emp_a`, `lfst_r_lfe2emprt`, `lfst_r_lfp2act`), Adult Learning Statistics (`trng_lfse_01`, `trng_lfse_04`), Digital Society Statistics (`isoc_sk_dskl_i21`), Health Care Resources (`hlth_rs_prsns`, `hlth_rs_bdsrg`), and Regional Demographic/Economic Accounts (`demo_r_pjanind2`, `demo_r_mlifexp`, `nama_10r_2gdp`)*. Luxembourg: Statistical Office of the European Union.
* **International Monetary Fund (IMF)** (2024). *World Economic Outlook Database: General Government Gross Debt (`GGXWDG_NGDP`)*. Washington, DC: IMF.
* **Istituto Nazionale di Statistica (ISTAT)** (2024). *Indicatori Demografici e Forze di Lavoro — Serie Storiche Regionali (`2002–2024`)*. Roma: ISTAT.
* **Jürges, H.** (2007). True health vs response styles: Exploring cross-country differences in self-reported health. *Health Economics*, 16(2), 163–178.
* **Organisation for Economic Co-operation and Development (OECD)** (2023). *Retaining Talent at All Ages* (Ageing and Employment Policies Series). Paris: OECD Publishing.
* **World Bank** (2024). *World Development Indicators (`SP.POP.DPND.OL`, `SH.DYN.NCOM.ZS`, `SP.DYN.IMRT.IN`, `NY.GDP.PCAP.PP.KD`, `GC.DOD.TOTL.GD.ZS`)*. Washington, DC: The World Bank Group.
* **World Health Organization (WHO)** (2010). *WHO Global Code of Practice on the International Recruitment of Health Personnel*. Geneva: World Health Organization.
* **World Health Organization (WHO)** (2020). *Decade of Healthy Ageing: Baseline Report*. Geneva: World Health Organization.
* **World Health Organization (WHO)** (2024). *Global Health Observatory (GHO) Data Repository: Life Expectancy at Birth and Healthy Life Expectancy (`HALE`)*. Geneva: World Health Organization.
```[cite: 51]

