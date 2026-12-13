<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Zijie (Frank) Guo. Data systems for investment research and risk. MS in Applied Data Science, University of Chicago, expected 2028.">
</p>

### I build data systems that help investment teams test ideas, understand risk, and make better decisions.

I'm an MS student in Applied Data Science at the University of Chicago (expected June 2028). Before that I earned a B.S. in Business Analytics with a finance concentration at George Washington University, and I have passed CFA Level I. Most of my work is about checking that a result is real before anyone relies on it. In Autumn 2026 I led a team of four that built a cloud data pipeline on SEC filings, and I designed a simulated credit card payment reminder experiment, analyzed with AI coding assistance from power analysis to Bayesian inference.

I'm looking for **Summer 2027 internships** in investment data science, portfolio and risk analytics, financial data engineering, and AI applications in finance.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-zijie--guo--frank-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/zijie-guo-frank)
[![Email](https://img.shields.io/badge/Email-frankzguo%40uchicago.edu-800000?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:frankzguo@uchicago.edu)

## At a glance

- **[Insiders Sell, Funds Buy](#01--insiders-sell-funds-buy-who-is-right)** · Project Lead / PM, team of four · cloud pipeline on SEC filings: 47.9M fund holding rows, a backtest universe of 112,475 company quarters
- **[Autonomous Factor Research Harness](#02--autonomous-factor-research-harness)** · individual project · enforcing a documented holdout rule in code removed 197 of 670 archived factors (29%)
- **[Payment reminder experiment](#03--can-payment-reminders-reduce-credit-card-delinquency)** · individual project, simulated data · credit risk test design: 8,578 cardholders per group, checked in 1,000 simulated experiments
- **[Procurement Pilot](#04--procurement-pilot)** · System Architect, team of four · Faculty Choice Award, GW Business Analytics Capstone

## Selected work

### 01 · Insiders Sell, Funds Buy: Who Is Right?

**Project Lead / PM** · team of four · University of Chicago, ADSP 31011 Cloud-Native Data Engineering · Oct&nbsp;–&nbsp;Dec 2026 · [Repository](https://github.com/Frank-357/insiders-vs-funds)

<img src="assets/insiders.svg" width="100%" alt="Diagram of the six stage research workflow, from research question to findings, and of who did what: my role as lead, my technical work, what teammates built and how AI was used. Details are in the bullets below.">

- **Question and answer.** Among stocks that institutional funds were buying, did the ones insiders also sold do worse? On public SEC filings over 31 quarters (2018Q1–2025Q3), the main test found no evidence that they did, and no proof that the groups perform the same: over 180 trading days, their excess return over SPY was +1.40 percentage points (pp) vs fund buying alone, not significant (p = 0.45, 95% CI −2.34 to +5.14 pp; 22,426 company quarters in the two groups). Variants that limit extreme returns are significant in the same positive direction, the opposite of the warning: winsorizing at 1% and 99% gives +3.49 pp (p = 0.004), log returns agree, and at 90 days so does a −100% return for delisted stocks. So the answer rests on a few extreme outcomes. Limits: prices stop at delisting, and four planned robustness checks were not run.
- **What I led.** I set the project direction and research design, broke down and assigned the work, reviewed deliverables and pull requests, managed the schedule, and merged 100 of the team's 111 pull requests. Three decisions: every change to the signal rules needed my approval and a note on whether it was made after seeing returns, so thresholds added after the results are reported as exploratory only; I froze the data two days early and had every reconciliation and check rerun in one window; and four planned robustness checks were cut for time and listed as limits.
- **What I built, and what the team built.** I specified and owned, with Claude Code as implementer, the signal and backtest spec (signals dated 45 days after quarter end, so only public filings count), data model v1, the Snowflake backtest SQL, the statistical tests and a reconciliation layer, and I deployed the app and sync job to Cloud Run. Teammates built the Form 4 feed, the 13F cleaning on Databricks, the Snowflake star schema (47.9M fund holding rows), most of the app and an MCP server.
- **Checks and AI use.** 2,031 warehouse checks with every difference explained, Form 4 row counts and share totals matching across SEC files, Cloud SQL and Snowflake (648 of 648), 77 of 77 data tests, and the group assignment of all 171,831 backtest rows recomputed outside Snowflake. The team wrote most code with Claude Code (listed as coauthor on 139 of 160 commits), and Claude drafted the project plan and most of my reviews; I made the design calls and decided what was merged.

[Findings](https://github.com/Frank-357/insiders-vs-funds#findings) · [Backtest chart](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/results/backtest_findings.png) · [Architecture diagram](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/architecture/architecture_v3_2.png) · [Core queries](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/queries.md)

### 02 · Autonomous Factor Research Harness

**Individual project** · personal research · Microsoft Qlib · Feb&nbsp;–&nbsp;Jul 2026 · private repository

<img src="assets/harness.svg" width="100%" alt="Diagram of the research loop: an LLM agent proposes factor expressions, an evaluation module the agent was not allowed to edit scores them on 2021 discovery, 2022 validation, a correlation screen and the 2023 holdout, and results feed the next proposal. Below it, the audit findings described in the bullets.">

- **Design.** I designed an evaluation harness for factor research run by AI agents, adapting Karpathy's [autoresearch](https://github.com/karpathy/autoresearch) loop: an LLM agent writes factor expressions and records results, and a separate evaluation module, which the agent was not allowed to edit, scores each candidate on 2021 discovery and 2022 validation windows, screens it for correlation with archived factors, then tests it on a 2023 holdout.
- **Audit.** The agents' trial counter reached 4,622, but only about 2,850 trials have logged records. A documented holdout rule had never been enforced in code: enforcing it removed **197 of 670 archived factors (29%)**, 194 of them because their sign flipped out of sample, and it is now a schema check, so rows that fail it can no longer be loaded. A later review also found that the 2023 holdout had been reused during the search, with factors that passed it fed back to the agent, so all results are exploratory.
- **Attribution and AI use.** A risk attribution showed that the best backtest's headline return to volatility ratio came mostly from cash holdings and market and style exposure rather than stock selection, and multiple testing checks found no statistically significant alpha, so I repositioned the project as a research platform. Agents ran the trials and much of the analysis, and I wrote the evaluation code with Claude Code; I set the evaluation design and decided what to keep.

### 03 · Can Payment Reminders Reduce Credit Card Delinquency?

**Individual project** · **simulated data** · University of Chicago, ADSP 31014 Statistical Models for Data Science · Nov&nbsp;–&nbsp;Dec 2026

<img src="assets/experiment.svg" width="100%" alt="Diagram of the simulated A/B experiment: randomization of 17,156 simulated cardholders, the sample size and power design, the frequentist, Bayesian and business readouts of one simulated run, and calibration across 1,000 repeated simulated experiments. All data are simulated; details are in the bullets below.">

- **Question and design.** A credit risk question on simulated data: does an app push plus SMS three days before the due date reduce early delinquency, measured as the share of cardholders who pay at least the minimum within 30 days after the due date? To detect a planned lift of +1 percentage point (pp) from an assumed 92% baseline with a one sided test (alpha = 0.05, 80% power), the design needs **8,578 cardholders per group** (17,156 total); the same test has only 34% power if the true lift is +0.5 pp.
- **Validation and analysis.** Across **1,000 simulated experiments** and 1,000 A/A tests, the design reached 79.2% power, a 4.4% false positive rate and 94.3% coverage of the one sided 95% bound, each within simulation error of its design value. In one simulated run (true effect +1.00 pp) the estimate was +1.39 pp (one sided p = 0.00026, 95% lower bound +0.73 pp), and a PyMC model with a weak prior gave +1.38 pp (95% credible interval 0.58 to 2.15 pp). Even a skeptical prior leaves about 0.91 probability that the effect exceeds the 0.04 pp needed to cover the assumed reminder cost, so the rollout decision does not flip.
- **Limits and AI use.** All data are simulated, and the baseline and costs are assumptions. I framed the question and made the design decisions; the simulation and analysis code was written with Claude Code and checked by a separate verification script, also AI written (32 of 32 checks pass).

### 04 · Procurement Pilot

**System Architect** · team of four · GW Business Analytics Capstone · Jan&nbsp;–&nbsp;May 2026 · [Repository](https://github.com/jbeck0854/procurement_agent) (team repo)

<img src="assets/procurement.svg" width="100%" alt="Diagram: a planning question passes a plan review; a LangGraph router sends intent and task planning to an LLM and the steps that drive decisions to deterministic parsers; both call the modules built by teammates, and results go to a Streamlit decision workflow with approve, modify and discard controls. Recurring queries moved to prebuilt SQL went from about 120 s to under 1 s.">

- **Problem.** Procurement planners piece together demand forecasts, bills of materials, inventory policy and supplier risk from separate tools. Our team built one conversational workflow that runs these analyses and returns a recommendation a planner can review. It won the **Faculty Choice Award**, and the team demonstrated it at FI Consulting's office.
- **My part.** I owned the architecture and integration, connecting the forecasting, inventory and optimization modules my teammates built. I replaced keyword routing with a **hybrid LangGraph** design: an LLM classifies intent and plans tasks, while deterministic parsers handle the steps that drive decisions. Moving recurring data queries out of the agent loop into prebuilt SQL cut them from about 120 s to under 1 s in a developer timing.
- **Review.** I added a plan review step before any agent runs, and execution traces, kept in session history, that record agent choice, parameters, outputs and latency. A teammate built the **approve / modify / discard** step for each optimization result, and I integrated it into the workflow.

## How I work

- **Get the data right before modeling.** Signals dated so they use only information that was already public, reconciliation against the source filings, and rules enforced in code rather than only written in documents.
- **Match the statistics to the decision.** Power and sample size before an experiment, out of sample and holdout splits, attribution that separates market exposure from skill before anything is called alpha, and results reported with their limits.
- **Lead small teams that build with AI.** I set the scope, the rules and the review process and decide what is merged; Claude Code does much of the implementation, and tests and reconciliation checks decide what is kept.

## Experience

**Dongxing Securities** · Quantitative Research Intern, CTA Desk · Shanghai · Jul&nbsp;–&nbsp;Aug 2025<br>
Factor research and out of sample validation in Python (XGBoost) on Chinese equity index futures.

**Financial Street Securities** (formerly Hengtai Securities) · Summer Fixed Income Analyst · Suzhou · Jul&nbsp;–&nbsp;Aug 2023<br>
Due diligence on 30+ enterprises for local government financing vehicle (LGFV) bond issuance, supporting the underwriting of ¥1.45B in bonds.

## Education and credentials

**University of Chicago** · MS in Applied Data Science, 2-Year Thesis Track · expected June 2028<br>
Merit-Based Tuition Scholarship ($15,000)<br>
Autumn 2026: Statistical Models for Data Science · Cloud-Native Data Engineering · Leadership & Consulting in Data Science<br>
Upcoming, Winter 2027: Machine Learning I · Quantitative Finance: Methods and Applications · Time Series Analysis and Forecasting

**George Washington University** · B.S. in Business Analytics, Concentration in Finance · May 2026 · GPA 3.74 / 4.00 · magna cum laude · Dean's List<br>
Coursework: Machine Learning · Forecasting Analytics (Time Series Analysis)

**CFA Institute** · Passed Level I of the CFA Program · Aug 2026

## Tools

| Area | Tools |
| :--- | :--- |
| Analysis | Python (pandas, NumPy, SciPy, statsmodels), SQL, Microsoft Qlib |
| Statistics | Experimental design and power analysis, Monte Carlo simulation, hypothesis testing, Bayesian inference (PyMC), out of sample validation |
| Data and cloud | Google Cloud (Cloud Storage, Cloud Run, Cloud SQL), Snowflake; Databricks and Spark in a team pipeline |
| AI engineering | LangGraph, Model Context Protocol, evaluation harnesses, Claude Code with human review |
| Apps and tooling | Streamlit, Git and GitHub, Linear, Jupyter, Bash |

## Beyond the code

Mandarin (native) and English (fluent) · Member, Delta Sigma Pi Professional Business Fraternity (Beta Alpha Chapter) · Event organizer and sponsor coordinator for GWCCA: events for 70+ attendees and about $2,000 in sponsorships · Interests: investment research, basketball and weightlifting

<p align="center"><sub>Reach me on <a href="https://www.linkedin.com/in/zijie-guo-frank">LinkedIn</a> or at <a href="mailto:frankzguo@uchicago.edu">frankzguo@uchicago.edu</a>.</sub></p>
