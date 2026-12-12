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

<img src="assets/stats.svg" width="100%" alt="Six headline numbers: 112,475 company quarters in the insider vs fund backtest universe (2018Q1 to 2025Q3); 47.9M fund holding rows in the warehouse, one per fund, security and quarter; [TBD] research trials in the factor research harness; [TBD] simulated experiments in the payment reminder study; recurring data queries cut from about 120 seconds to under 1 second in the Procurement Pilot; Faculty Choice Award for the Procurement Pilot.">

## Selected work

### 01 · Insiders Sell, Funds Buy: Who Is Right?

**Project Lead / PM** · team of four · University of Chicago, ADSP 31011 Cloud-Native Data Engineering · Oct – Dec 2026 · [Repository](https://github.com/Frank-357/insiders-vs-funds)

<img src="assets/insiders.svg" width="100%" alt="Six stage research workflow. 1 Research question: do stocks that insiders sell while funds buy do worse? 2 Financial data: SEC Form 4 and 13F filings and prices, 31 quarters from 2018Q1 to 2025Q3. 3 Data engineering: 47.9M fund holding rows in Snowflake, built with Google Cloud Storage, Cloud Run, Cloud SQL and Databricks. 4 Signal construction: event date 45 days after quarter end, two by two cells of insider selling and fund buying. 5 Statistical validation: t test clustered by quarter, block bootstrap, 11 robustness variants. 6 Findings: +1.40 percentage points, p = 0.45, not significant; winsorized variant +3.49 points, p = 0.004. Who did what: as Project Lead I set direction and research design, reviewed 61 of 70 teammate pull requests and merged 100 of the team's 111; my technical work was the signal spec, data model v1, backtest SQL, statistical tests, reconciliation and the Cloud Run deploy; teammates built the Form 4 feed and Cloud SQL store, the Databricks 13F pipeline, the star schema, the app and the MCP server; Claude Code was used on most commits and drafted 57 of my 97 reviews, while I made the design and merge calls.">

- **Question.** When a company's officers and directors sell its stock while institutional funds are buying it, do those stocks do worse? Our team built a cloud data pipeline on public SEC filings to test this over 31 quarters (2018Q1–2025Q3).
- **My role as Project Lead / PM.** I set the project direction and research design, broke the work into tasks and assigned them across the team, reviewed deliverables and pull requests, managed the schedule, and drove the final delivery. I reviewed **61 of 70** teammate pull requests and merged **100 of the team's 111**.
- **My technical work.** I wrote the signal and backtest specification every component followed (signals dated 45 days after quarter end so they use only filings already public, entry at the next close, 10b5-1 plan sales excluded), version 1 of the warehouse data model, the Snowflake backtest SQL and the statistical tests. I added a reconciliation layer that checks warehouse totals, led the recheck after the data freeze, and deployed the app and the sync job to Cloud Run.
- **What the team built.** SEC filings land in Google Cloud Storage; Cloud Run jobs load 1.81M Form 4 filings into Cloud SQL; Spark on Databricks cleans the 13F holdings; a Snowflake star schema holds **47.9M fund holding rows** (fund × security × quarter, 32 quarters). My teammates built the Form 4 feed, the Databricks 13F pipeline, the star schema with history tracking, most of the Streamlit app and a Claude MCP server with read access only.
- **Data checks.** 2,031 warehouse checks with every difference explained, Form 4 counts matching across SEC files, Cloud SQL and Snowflake (648 of 648), 77 of 77 data tests, and an independent recheck of all 171,831 backtest rows.
- **Result.** Across **112,475 company quarters**, stocks where insiders sold while funds were buying had a 180 trading day excess return over SPY **1.40 percentage points higher** than stocks with fund buying alone, but the gap was **not significant** (p = 0.45, 95% CI −2.34 to +5.14 points). So the main test found no evidence that insider selling during fund buying predicts worse returns; that is not proof the two groups perform the same. One of the 11 robustness variants shows the estimate is sensitive to extreme returns: winsorized at 1% and 99%, the gap widens to +3.49 points (p = 0.004).
- **Limits.** Prices stop at delisting, so returns of delisted stocks are cut short; two robustness variants add a −30% or −100% delisting return instead. Four planned robustness checks were not run for lack of time.
- **AI use.** The team used Claude Code for most implementation (139 of 160 commits carry a Claude coauthor line) and to draft review comments (57 of my 97 reviews). I made the design calls and decided what merged.

[Findings](https://github.com/Frank-357/insiders-vs-funds#findings) · [Backtest chart](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/results/backtest_findings.png) · [Architecture diagram](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/architecture/architecture_v3_2.png) · [Core queries](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/queries.md)

### 02 · Autonomous Factor Research Harness

Personal research project · Microsoft Qlib · Feb 2026 – present · code is private

<img src="assets/harness.svg" width="100%" alt="Diagram: an LLM agent proposes factor expressions; a fixed evaluator the agent cannot modify applies discovery, validation and holdout gates plus correlation deduplication before the factor archive. [TBD]">

- Adapted Karpathy's [autoresearch](https://github.com/karpathy/autoresearch) loop to factor research: an LLM agent proposes factor expressions, and a fixed evaluator the agent cannot modify applies time separated **discovery, validation and holdout** gates plus correlation deduplication. [TBD]
- Ran **[TBD] cloud trials across [TBD] signal families**. After finding that a documented holdout gate was not enforced in code, I added schema validation that removed **[TBD] sign flipped factors**. [TBD]
- Attributed the lead strategy's performance and found a significant **cash and beta contribution rather than pure alpha**, so I repositioned the project from alpha hunting to a reproducible research platform. [TBD]

### 03 · Can Payment Reminders Reduce Credit Card Delinquency?

Individual project · simulated experiment · University of Chicago, ADSP 31014 Statistical Models for Data Science · Dec 2026 · [TBD: repository]

<img src="assets/experiment.svg" width="100%" alt="Simulated A/B experiment: cardholders randomized to control or treatment, sample size and power, frequentist and Bayesian analysis, and results across repeated simulations. All data are simulated. [TBD]">

- **Question.** [TBD]
- **Design.** [TBD]
- **Result.** [TBD]
- **Limits.** All data are simulated; this is not a real bank experiment. [TBD]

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
- **Use AI to build faster, with human review.** AI coding agents let me build more in less time; tests, fixed evaluators and my own review decide what merges.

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
