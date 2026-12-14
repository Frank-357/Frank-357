<p>
  <picture>
    <source media="(max-width: 767px)" srcset="assets/banner-mobile.svg">
    <img src="assets/banner.svg" width="100%" alt="Zijie (Frank) Guo">
  </picture>
</p>

**Investment research · Data science · AI engineering**

I'm an MS student in Applied Data Science at the University of Chicago. I build tools to test whether investment signals hold up on new data.

**Seeking Summer 2027 internships** in investment research, risk analytics and data science.

[LinkedIn](https://www.linkedin.com/in/zijie-guo-frank) · [frankzguo@uchicago.edu](mailto:frankzguo@uchicago.edu)

## Selected projects

### [Insiders Sell, Funds Buy: Who Is Right?](https://github.com/Frank-357/insiders-vs-funds)

**Project lead / PM** · Four-person team · University of Chicago · Fall 2026

When funds buy a stock, do sales by several insiders predict weaker returns? We tested 31 quarters of SEC filings and found no statistically significant difference in the primary test.

I set the research direction, divided the work, tracked milestones and reviewed changes. I also wrote the Snowflake backtest and statistical tests, and deployed the app and sync job to Cloud Run.

<details>
<summary>View the team's system architecture</summary>

Our pipeline combined SEC Form 4 and 13F filings with company fundamentals. We reconciled insider transactions across the SEC, Cloud SQL and Snowflake, passing all 648 checks.

[![Team architecture showing SEC ingestion, cloud processing, the Snowflake warehouse and application services](https://raw.githubusercontent.com/Frank-357/insiders-vs-funds/main/docs/architecture/architecture_v3_2.png)](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/architecture/architecture_v3_2.png)

</details>

<details>
<summary>See the return comparison and sensitivity analysis</summary>

We used only filings public 45 days after quarter end. Among stocks funds bought, those with at least three insiders selling outperformed the rest by 1.40 percentage points over 180 trading days (p = 0.45). The estimate was sensitive to extreme returns.

[![Excess returns over SPY by insider and fund activity, with 95% confidence intervals](https://raw.githubusercontent.com/Frank-357/insiders-vs-funds/main/docs/results/backtest_findings.png)](https://github.com/Frank-357/insiders-vs-funds/blob/main/docs/results/backtest_findings.png)

[Read the full findings](https://github.com/Frank-357/insiders-vs-funds#findings)

</details>

### [Autonomous Factor Research Harness](https://github.com/Frank-357/factor-harness)

**Independent research** · Microsoft Qlib · 2026

I built a system where an LLM proposes trading signals and a separate evaluator scores them. An audit revealed that the evaluator skipped a documented holdout rule. Enforcing it removed **197 of 670** archived factors.

<details>
<summary>What failed and how I changed the evaluation</summary>

Of the 197 factors, 194 reversed direction out of sample. Repeated use of the holdout period also made the historical results exploratory. No alpha remained statistically significant after adjusting for multiple tests.

The research code is private. The [public prototype](https://github.com/Frank-357/factor-harness) uses synthetic data, checks whether evaluation rules have changed and records each candidate's holdout evaluation to prevent repeat looks within a study.

[Read the case study](https://github.com/Frank-357/factor-harness/blob/main/docs/case_study.md)

</details>

### [Procurement Pilot](https://github.com/jbeck0854/procurement_agent)

**System architect** · George Washington University · Faculty Choice Award · Spring 2026

Our team built a tool that takes a planner from a demand forecast to a supplier recommendation. I designed the LangGraph workflow, integrated the team's models and added a step for planners to review the plan before execution.

[Walk through the demo](https://github.com/jbeck0854/procurement_agent#7-demo-walkthrough)

## Other projects

- [Payment Reminder Experiment](https://github.com/Frank-357/payment-reminder-experiment) · Simulated credit card A/B test with power analysis and Bayesian sensitivity checks.

## Experience

**Dongxing Securities** · Quantitative Research Intern, CTA Desk · Shanghai · Summer 2025

## Education & credentials

- **University of Chicago** · MS in Applied Data Science, expected June 2028 · Merit scholarship
- **George Washington University** · BS in Business Analytics, Finance concentration · 2026 · Magna cum laude
- **CFA Institute** · Passed Level I of the CFA Program · August 2026

## Skills

**Research** · Python, SQL, R, XGBoost, PyMC, Qlib<br>
**Data & applications** · Snowflake, Google Cloud, LangGraph, Streamlit, Git

I use AI coding tools for implementation and review the results against tests and evaluation criteria I define.
