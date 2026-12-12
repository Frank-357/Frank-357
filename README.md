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

<img src="assets/stats.svg" width="100%" alt="Six headline numbers: [TBD] company quarters in the insider vs fund backtest; [TBD] fund holdings records processed; [TBD] research trials in the factor research harness; [TBD] simulated experiments in the payment reminder study; recurring data queries cut from about 120 seconds to under 1 second in the Procurement Pilot; Faculty Choice Award for the Procurement Pilot.">

## Selected work

### 01 · Insiders Sell, Funds Buy: Who Is Right?

**Project Lead / PM** · team of four · University of Chicago, ADSP 31011 Cloud-Native Data Engineering · Oct – Dec 2026 · [Repository](https://github.com/Frank-357/insiders-vs-funds)

<img src="assets/insiders.svg" width="100%" alt="Six stage research workflow: research question, financial data, data engineering, signal construction, statistical validation, findings. [TBD]">

- **Question.** [TBD]
- **My role.** I set the project direction, broke the work into tasks and assigned them across the team, reviewed deliverables and pull requests, managed the schedule, and drove the final delivery. My own technical work: [TBD].
- **Approach.** [TBD]
- **Result.** [TBD]
- **Limits.** [TBD]
- **AI assistance.** [TBD]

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

- **Lead the whole project.** I set direction, split work into tasks small enough to review, review pull requests and keep the schedule, while still building core parts of the data pipeline myself.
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
| Apps and tooling | Streamlit, Git and GitHub, Jupyter, Bash |

## Beyond the code

Mandarin (native) and English (fluent) · Member, Delta Sigma Pi Professional Business Fraternity (Beta Alpha Chapter) · Event organizer and sponsor coordinator for GWCCA: events for 70+ attendees and about $2,000 in sponsorships · Investment research, basketball and weightlifting

<img src="assets/divider.svg" width="100%" alt="">

<p align="center"><sub>Banner and diagrams are plain SVG files in <a href="assets/">assets/</a>, generated by <a href="scripts/build_assets.py">scripts/build_assets.py</a>. Reach me on <a href="https://www.linkedin.com/in/zijie-guo-frank">LinkedIn</a> or at <a href="mailto:frankzguo@uchicago.edu">frankzguo@uchicago.edu</a> · <a href="Zijie_Guo_Resume.pdf">Resume (PDF)</a></sub></p>
