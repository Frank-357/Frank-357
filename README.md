<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Zijie (Frank) Guo. Data systems for investment research and risk. MS in Applied Data Science, University of Chicago, 2028.">
</p>

### I build data systems that help investment teams test ideas, understand risk, and make better decisions.

I'm an MS student in Applied Data Science at the University of Chicago (expected June 2028) with a finance background: a B.S. in Business Analytics with a finance concentration from George Washington University, and CFA Level I passed. This fall I led a team of four that built a cloud data pipeline on SEC filings, and I designed and analyzed a simulated payment reminder experiment, from power analysis to Bayesian inference.

I'm looking for **Summer 2027 internships** in investment data science, portfolio and risk analytics, financial data engineering, and AI applications in finance.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-zijie--guo--frank-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/zijie-guo-frank)
[![Resume](https://img.shields.io/badge/Resume-PDF-B31B1B?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](Zijie_Guo_Resume.pdf)
[![Email](https://img.shields.io/badge/Email-frankzguo%40uchicago.edu-800000?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:frankzguo@uchicago.edu)

<img src="assets/divider.svg" width="100%" alt="">

## At a glance

<img src="assets/stats.svg" width="100%" alt="Six headline numbers: 112,475 company quarters in the insider vs fund backtest universe (2018Q1 to 2025Q3); 47.9M fund holding rows in the warehouse, one per fund, security and quarter; 197 of 670 archived factors (29%) failed the holdout rule in the factor research harness; 1,000 simulated experiments checked the payment reminder A/B design, with 79.2% power against an 80% target (simulated data); recurring data queries cut from about 120 seconds to under 1 second in the Procurement Pilot; Faculty Choice Award for the Procurement Pilot.">

## Selected work

### 01 · Insiders Sell, Funds Buy: Who Is Right?

**Project Lead / PM** · team of four · University of Chicago, ADSP 31011 Cloud-Native Data Engineering · Oct – Dec 2026 · [Repository](https://github.com/Frank-357/insiders-vs-funds)

<img src="assets/insiders.svg" width="100%" alt="Six stage research workflow. 1 Research question: do stocks that insiders sell while funds buy do worse? 2 Financial data: SEC Form 4 and 13F filings and prices, 31 quarters from 2018Q1 to 2025Q3. 3 Data engineering: 47.9M fund holding rows in Snowflake, built with Google Cloud Storage, Cloud Run, Cloud SQL and Databricks. 4 Signal construction: event date 45 days after quarter end, two by two cells of insider selling and fund buying. 5 Statistical validation: t test clustered by quarter, block bootstrap, 11 robustness variants. 6 Findings: +1.40 percentage points, p = 0.45, not significant; winsorized variant +3.49 points, p = 0.004. Who did what: as Project Lead I set direction and research design, reviewed 61 of 70 teammate pull requests and merged 100 of the team's 111; my technical work was the signal spec, data model v1, backtest SQL, statistical tests, reconciliation and the Cloud Run deploy; teammates built the Form 4 feed and Cloud SQL store, the Databricks 13F pipeline, the star schema, the app and the MCP server; Claude Code was used on most commits and drafted 57 of my 97 reviews, while I made the design and merge calls.">

- **Question.** When insiders sell a stock while institutional funds buy it, does it do worse? Our team built a cloud data pipeline on public SEC filings to test this over 31 quarters (2018Q1–2025Q3).
- **My role as Project Lead / PM.** I set the project direction and research design, broke down and assigned the work, reviewed deliverables and pull requests (**61 of 70** teammate PRs reviewed, **100 of the team's 111** merged), managed the schedule and drove the final delivery.
- **My technical work.** I wrote the signal and backtest spec (signals dated 45 days after quarter end, so they use only public filings), data model v1, the Snowflake backtest SQL, the statistical tests and a reconciliation layer; I led the recheck after the data freeze and deployed the app and sync job to Cloud Run.
- **Team system and checks.** Teammates built the Form 4 feed, the Databricks 13F cleaning, the Snowflake star schema (**47.9M fund holding rows**), most of the app and an MCP server. Checks: 2,031 warehouse checks with every difference explained, 648 of 648 Form 4 counts matching across SEC files, Cloud SQL and Snowflake, 77 of 77 data tests, and all 171,831 backtest rows rechecked independently.
- **Result.** Across **112,475 company quarters**, stocks where insiders sold while funds bought had a 180 trading day excess return over SPY **1.40 percentage points above** fund buying alone, but the gap was **not significant** (p = 0.45, 95% CI −2.34 to +5.14): no evidence that insider selling predicts worse returns, and no proof of equal performance either. One of 11 robustness variants shows sensitivity to extreme returns (winsorized at 1% and 99%: +3.49 points, p = 0.004). Limits: prices stop at delisting; four planned checks were not run.
- **AI use.** The team used Claude Code for most implementation (a coauthor on 139 of 160 commits) and to draft review comments (57 of my 97 reviews). I made the design calls and decided what merged.

[Findings](https://github.com/Frank-357/insiders-vs-funds#findings) · [Backtest chart](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/results/backtest_findings.png) · [Architecture diagram](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/architecture/architecture_v3_2.png) · [Core queries](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/queries.md)

### 02 · Autonomous Factor Research Harness

Personal research project · Microsoft Qlib · Feb – Jul 2026 · code is private

<img src="assets/harness.svg" width="100%" alt="Diagram: an LLM agent proposes factor expressions; a fixed evaluator the agent may not edit scores each one on separate 2021 discovery, 2022 validation and 2023 holdout windows, then a correlation screen, before the factor archive, and results feed the next proposal. Findings: about 4,600 agent trials across 19 factor families; a documented holdout rule was never enforced in code, and enforcing it removed 197 of 670 archived factors (29%), after which it became a schema check; the best backtest's headline ratio came mostly from cash and market exposure, with no significant alpha, so the project was repositioned as a research platform. The audit also found the 2023 holdout was reused during the search, so all results are treated as exploratory.">

- Designed an evaluation harness for autonomous factor research, adapting Karpathy's [autoresearch](https://github.com/karpathy/autoresearch) loop: an LLM agent edits only a factor expression, while a fixed evaluation module it is not allowed to modify scores each candidate on separate **2021 discovery, 2022 validation and 2023 holdout** windows, with correlation screening against archived factors.
- Agents ran **roughly 4,600 trials** across 19 factor families. Auditing the archive showed that a documented holdout rule had never been enforced in code: enforcing it removed **197 of 670 archived factors (29%)**, 194 of them because their sign flipped out of sample, and I made the rule a schema check so failing rows can no longer load. The audit also found that the 2023 holdout had been reused during the search, with factors that passed it fed back to the agent, so I treat all results as exploratory.
- Attribution showed that the best backtest's headline ratio came mostly from **cash holdings and market and style exposure** rather than stock selection, and multiple testing checks found no statistically significant alpha, so I repositioned the project as a research platform.

### 03 · Can Payment Reminders Reduce Credit Card Delinquency?

Individual project · **simulated data** · University of Chicago, ADSP 31014 Statistical Models for Data Science · Dec 2026

<img src="assets/experiment.svg" width="100%" alt="Simulated A/B experiment; all data are simulated. 17,156 simulated cardholders are randomized 50/50 to no reminder or an app push plus SMS three days before the due date. Payment rate means the share who paid at least the minimum within 30 days after the due date. Design: one sided test, alpha 0.05, 80% power, minimum detectable effect +1 point from an assumed 92% baseline, 8,578 per group, with a power curve from simulation and formula. One simulated experiment with a true effect of +1.00 point: estimate +1.39 points, one sided p = 0.00026, 95% lower bound +0.73; Bayesian posterior mean +1.38 points, 95% credible interval 0.58 to 2.15, skeptical and optimistic priors 0.28 and 2.02; the lower bound is far above the 0.04 point break even effect under assumed costs. Across 1,000 repeated simulated experiments: empirical power 79.2%, false positive rate 4.4% in 1,000 A/A tests, one sided bound coverage 94.3%, two sided interval coverage 95.1%, each within Monte Carlo error of its design value.">

- **Question.** In a simulated randomized experiment, does an app push plus SMS three days before the due date raise the share of cardholders who pay at least the minimum within 30 days after the due date, that is, who avoid becoming 30+ days past due?
- **Design.** A one sided test at alpha = 0.05 with 80% power to detect **+1 percentage point** from an assumed 92% baseline needs **8,578 customers per group (17,156 total)**, cross checked with statsmodels and with 20,000 design stage simulations (80.1% power, 5.1% false positives).
- **Validation by repeated simulation.** Across **1,000 simulated experiments** and 1,000 A/A tests with no effect, the design reached 79.2% power, a 4.4% false positive rate and 94.3% coverage of the one sided 95% bound (95.1% for the two sided interval), each within Monte Carlo error of its design value.
- **Analysis.** In one simulated run (true effect +1.00 pt), the estimate was +1.39 pt (one sided p = 0.00026; 95% lower bound +0.73 pt, far above the 0.04 pt break even effect under assumed costs). A PyMC model with a weak prior gave a posterior mean of +1.38 pt (95% credible interval 0.58 to 2.15); skeptical and optimistic priors moved it to 0.28 and 2.02 pt, so a Bayesian readout should state its prior.
- **Limits and AI use.** All data are simulated, so this is not a real bank result, and the baseline and costs are assumptions. I framed the question and made the design decisions; the simulation and analysis code was written with AI coding assistance and checked by a separate verification script (32 of 32 checks pass).

### 04 · Procurement Pilot

**System Architect** · team of four · GW Business Analytics Capstone · Jan – May 2026 · [Repository](https://github.com/jbeck0854/procurement_agent) (team repo)

<img src="assets/procurement.svg" width="100%" alt="Diagram: a planning question passes a plan review, then a LangGraph router sends intent and task planning to an LLM and the steps that drive decisions to deterministic parsers; these call analytics modules built by teammates and feed a Streamlit decision workflow with approve, modify and discard controls. Recurring data queries went from about 120 seconds to under 1 second.">

- **Problem.** Procurement planners piece together demand forecasts, bills of materials, inventory policy and supplier risk from separate tools. Our team built one conversational workflow that runs these analyses and returns a recommendation a planner can review. It won the **Faculty Choice Award**, and the team demonstrated it at FI Consulting's office.
- **My part.** I owned the architecture and integration, connecting the forecasting, inventory and optimization modules my teammates built. I replaced keyword routing with a **hybrid LangGraph** design: an LLM classifies intent and plans tasks, while deterministic parsers and direct database queries handle the steps that drive decisions. Recurring data queries went from **about 120 seconds to under one second**.
- **Review and audit.** I added a plan review step before any agent runs, and execution traces that record agent choice, parameters, outputs and latency. Each optimization result also passes an **approve / modify / discard** step, built with a teammate, before it reaches the final summary.

<img src="assets/divider.svg" width="100%" alt="">

## How I work

- **Lead the whole project.** I set direction, split work into tasks small enough to review, review pull requests and keep the schedule, while still writing the specification and the backtest layer myself.
- **Get the data right before modeling.** Event dates set so every signal uses only information that was already public, reconciliation against the source filings, and data quality checks documented for the whole team.
- **Match the statistics to the decision.** Power and sample size before an experiment, out of sample and holdout splits, and attribution that separates market exposure from skill before anything is called alpha.
- **Use AI to build faster, with human review.** AI coding agents let me build more in less time; tests, fixed evaluators the agents may not edit, and my own review decide what is kept.

## Experience

**Dongxing Securities** · Quantitative Research Intern, CTA Desk · Shanghai · Jul – Aug 2025<br>
Factor research and out of sample validation on Chinese equity index futures, in Python.

**Financial Street Securities** (formerly Hengtai Securities) · Summer Fixed Income Analyst · Suzhou · Jul – Aug 2023<br>
Due diligence on 30+ enterprises for urban investment bond issuance, supporting the underwriting of ¥1.45B in bonds.

## Education & credentials

**University of Chicago** · MS in Applied Data Science, 2-Year Thesis Track · expected June 2028 · Merit-Based Tuition Scholarship ($15,000)<br>
Autumn 2026: Statistical Models for Data Science · Cloud-Native Data Engineering · Leadership & Consulting in Data Science<br>
Upcoming, Winter 2027: Machine Learning I · Quantitative Finance: Methods and Applications · Time Series Analysis and Forecasting

**George Washington University** · B.S. in Business Analytics, Concentration in Finance · May 2026 · GPA 3.74 / 4.00 · Magna Cum Laude · Dean's List<br>
Coursework: Machine Learning · Forecasting Analytics (Time Series Analysis)

**CFA Institute** · Passed Level I of the CFA Program · Aug 2026

## Technical stack

| Area | Tools used in the projects above |
| --- | --- |
| Analysis | Python (pandas, NumPy, SciPy, statsmodels, scikit-learn, XGBoost), SQL, R, Microsoft Qlib |
| Statistics | Power and sample size analysis, Monte Carlo simulation, hypothesis testing, Bayesian inference (PyMC), out of sample validation |
| Data and cloud | Google Cloud (Cloud Storage, Cloud Run, Cloud SQL), Snowflake, Databricks (Spark, Delta Lake) |
| AI engineering | LangGraph, Model Context Protocol, evaluation harnesses, AI coding agents with code review |
| Apps and tooling | Streamlit, Git and GitHub, Linear, Jupyter, Bash |

## Beyond the code

Mandarin (native) and English (fluent) · Member, Delta Sigma Pi Professional Business Fraternity (Beta Alpha Chapter) · Event organizer and sponsor coordinator for GWCCA: events for 70+ attendees and about $2,000 in sponsorships · Investment research, basketball and weightlifting

<img src="assets/divider.svg" width="100%" alt="">

<p align="center"><sub>Banner and diagrams are plain SVG files in <a href="assets/">assets/</a>, generated by <a href="scripts/build_assets.py">scripts/build_assets.py</a>. Reach me on <a href="https://www.linkedin.com/in/zijie-guo-frank">LinkedIn</a> or at <a href="mailto:frankzguo@uchicago.edu">frankzguo@uchicago.edu</a> · <a href="Zijie_Guo_Resume.pdf">Resume (PDF)</a></sub></p>
