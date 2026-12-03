---
paper_id: jrsssa-qnae136
doi: 10.1093/jrsssa/qnae136
title: Evaluating infectious disease forecasts with allocation scoring rules
authors: ["Aaron Gerding", "Nicholas G. Reich", "Benjamin Rogers", "Evan L. Ray"]
journal: JRSS A
date: 2025-10
source_url: https://arxiv.org/pdf/2312.16201
source_version: arXiv preprint v3 (submitted version, March 2024, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 are only available as axis labels and captions", "published journal version not seen, only the arXiv v3 preprint", "code and data repositories not opened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can probabilistic infectious disease forecasts be evaluated by the quality of the resource allocation decisions they would induce, and do the resulting rankings differ from rankings by the weighted interval score?

## Setup and estimand
A decision maker splits K units of a resource across N locations; the loss is L per unit of unmet need. The Bayes act under a forecast F is the vector of marginal quantiles at one shared probability level, fixed by the condition that the quantiles sum to K. The allocation score is the realized unmet need under that act minus the unavoidable unmet need an oracle would also incur. The integrated allocation score averages the score over a distribution of K. The target is a forecast-evaluation score, not a population quantity.

## Data
US COVID-19 Forecast Hub forecasts of daily new hospital admissions, 50 states plus DC, 14-day horizon, 23 quantiles per forecast; target data from the US Department of Health and Human Services via HealthData.gov, downloaded on February 07, 2024. Period: forecasts for 15 weeks from Monday November 22, 2021 to Monday February 28, 2022. Public. Resource need is assumed equal to hospital admissions (a synthetic decision problem).

## Methods
Bayes scoring rule construction (loss, Bayes act, score = loss of Bayes act) giving a proper score; oracle adjustment; bisection on the probability level to solve the quantile-sum constraint; CDFs imputed from 23 quantiles by monotone cubic splines with normal tails (distfromq); comparison to weighted interval score, mean WIS and standardized ranks; benchmarks are the COVIDhub-baseline forecast and a per-capita allocation.

## Assumptions (as stated or clearly required)
- Loss is linear in unmet need with a common cost L across locations; no storage or transport cost
- The allocation does not change the distribution of need (no causal feedback); decision time precedes need time
- The resource constraint K is known (or has a known weighting distribution for the integrated score)
- Resource need equals reported hospital admissions
- The imputed forecast CDF from 23 quantiles is a fair stand-in for the forecaster's distribution
- Only marginal forecasts per location enter the score

## Evaluation design
Illustrative synthetic application with one anatomy week (forecasts made on or before December 20, 2021, target January 3, 2022), a time series of scores over weeks at K = 15, 000, rank correlations between AS and MWIS by model and week, and AS across K from 200 to 60,000 with two weightings for the IAS. No simulation study and no uncertainty quantification on score differences.

## Key results (with numbers)
- Example 1: exponential forecasts with scale 1 and 4 give optimal allocations (1, 4) at K = 5 and (2, 8) at K = 10; with observed need 1 and 10 the allocation score is 0 at K = 5 and 1 at K = 10
- One week: CU-select has the best AS (669) but USC-SI_kJalpha has the best MWIS (91); JHUAPL-Bucky has MWIS 102 (second best) but AS 1358 (third worst); per-capita AS 865; COVIDhub-ensemble AS 873
- Averaged over 13 weeks: COVIDhub-ensemble best MAS 389, per-capita 464, COVIDhub-trained_ensemble 483, CU-select 502, JHUAPL-SLPHospEns 526, COVIDhub-baseline 594; JHUAPL-SLPHospEns is best on taMWIS (67) but fourth on MAS
- No individual model beat the per-capita allocation on MAS; only the ensemble did
- Top four and bottom five models agree between MAS and taMWIS, with different order
- AS peaks when K is close to observed national need (19,581 on the anatomy day)
- Centered IAS correlates more with AS at 15,000 than uniform IAS; top and bottom three agree for AS and centered IAS

## Stated limitations
- No fairness, equity or ambiguity aversion in the loss
- No feedback of policy on the outcome; no multi-period decisions
- Need is taken to equal hospitalizations, so the application is hypothetical
- Post hoc scoring from quantiles with imputed CDFs is improper
- Approximation error of the numerical allocation algorithm is not analysed rigorously
- Does not measure whether a forecast adds value over existing decision procedures

## Stated future work
- Probabilistic measurement model linking hospitalizations to ventilators or other resources
- Collect allocations at specified K directly in forecast submissions to restore propriety
- Compare against baseline or expert allocations to measure forecast value added
- Real-time pilot studies with public health officials; vaccines and tests as resources

## Claims and support
- Allocation score is a proper scoring rule (Bayes scoring rule) | proof | Appendix A.1
- Bayes act is a vector of marginal quantiles at a shared level solving the quantile-sum equation | proof | Appendix B
- With exponential marginals the optimal allocation is proportional to the scale parameters | proof | Appendix B and Example 1
- AS rankings differ substantially from WIS rankings | application | Tables 1 and 2, Figure 5
- Only the ensemble beats both benchmark allocations | application | Table 2
- AS is highest when K is near observed total need | application | Figures 4 and 6
- Post hoc quantile-based AS is improper | argument | Appendix E.2, with a lognormal example
- Bisection algorithm converges to the allocation | argument | Appendix C, error analysis deferred

## Reader notes
- [reader note] Rank differences between AS and MWIS rest on one anatomy week and 13 weekly averages with no standard errors; with weekly scores strongly autocorrelated through the wave, a Diebold-Mariano or block-bootstrap comparison is needed before calling differences substantive.
- [reader note] Section 3.5.4 refers to forecasts made on December 20, 2020 for January 3, 2021, but Figure 6 and Table 1 use 2021-12-20 and 2022-01-03; likely a typo.
- [reader note] Section 3.1 says models needed 4 of the 15 weeks, Table 2 covers 13 weeks and nine models; the weeks excluded and the Table 2 start date (2021-11-29) differ from the stated window starting November 22, 2021.
- [reader note] The ranking depends on K = 15,000 chosen so that it straddles the national peak; the paper shows ranks are fairly stable in K for one date only, so the sensitivity of the week-averaged ranking to K is untested.
- [reader note] Because the score uses only marginals, two forecasts with identical marginals but different cross-state dependence get the same score; it is proper but not strictly proper for the joint distribution.
- [reader note] Since CDFs are imputed by normal tails, tail-allocation behaviour at high tau is driven by the spline and tail choice, not forecaster information (the paper concedes impropriety in Appendix E.2). Elicitation at the Bayes act, as proposed, is the clean fix.
- [reader note] The oracle adjustment is constant given y and K, so it does not change rankings among forecasts for a single outcome; it only changes the scale across dates, which matters for averaging over weeks (heavy weight on dates with K near need).
- [reader note] The linear unmet-need loss gives the newsvendor structure (Hadley-Whitin); the survey-statistics analogue is Neyman-type allocation under a linear constraint, where the optimum depends only on relative magnitudes.
