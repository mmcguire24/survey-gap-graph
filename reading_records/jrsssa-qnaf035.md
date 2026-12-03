---
paper_id: jrsssa-qnaf035
doi: 10.1093/jrsssa/qnaf035
title: Time-varying exogenous covariates with frequently changing values in double additive cure survival models: an application to fertility
authors: ["Philippe Lambert", "Michaela R. Kreyenfeld"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2302.00331
source_version: arXiv preprint (submitted version, v2, dated January 31, 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 are only axis labels in the text file; visual content not seen", "Appendix A (gradient and Hessian formulas, eqs 20-23) is not in the text file", "some Greek symbols and the Weibull shape value are garbled by extraction", "published version may contain revisions not in this 2023 preprint"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How can a promotion-time (bounded cumulative hazard) cure model let both the long-term (cure/quantum) and short-term (timing) parts depend on continuous or categorical covariates whose values change very often over follow-up, with smooth additive effects and automatic smoothing selection? Applied: how do women's time-varying earnings relate to the quantum and timing of first birth across West German birth cohorts?

## Setup and estimand
Population survival is S_p(t|v) = exp{-theta(v) F(t)}, cure fraction exp{-theta(v)}. Extended version lets F depend on short-term covariates (proportional hazards form for F). The proposal (TVcure) lets covariates v(t), v~(t) vary with time in the population hazard theta(v(t)) f(t|v~(t)). Additive P-spline terms enter both log theta and the log of the PH shift for F. Estimands are the additive effect functions on quantum and timing, the baseline distribution F0, and covariate-profile-specific probabilities of first pregnancy by age.

## Data
Simulation: S = 500 replicated datasets of size n = 500 or 1500, synthetic. Application: random sample from the German Pension registers (extracts SUFVSKT 2017 and 2019; Table 3 cites SUFVSKT 2018), West German women born 1950-74 childless at age 20, 15,248 women and 11,019 first births, monthly employment and earnings-point histories from age 20 to at most 45. Registers cover roughly 90% of residents; farmers, lawyers and civil servants are excluded. Access: restricted scientific-use file (not public).

## Methods
Person-month (Poisson, Lindsey) likelihood with monthly time unit; baseline f0 as normalised exp of P-spline, with one spline coefficient fixed at zero; cubic B-spline additive terms recentred for identification; Gaussian Markov random field priors with Gamma priors on penalties. Posterior mode by Newton-Raphson; penalty parameters chosen by maximising a Laplace approximation of their marginal posterior via a fixed-point iteration (Algorithms 1-3 alternating baseline and regression blocks). R package tvcure. Model comparison by deviance, effective degrees of freedom and AIC.

## Assumptions (as stated or clearly required)
- Covariates are exogenous (their path is not affected by the event process)
- Covariates are constant within each month (dt = 1 month) so the Poisson approximation holds
- Units are independent and follow-up is long enough to identify cure fraction (the paper cites earlier work for identification)
- Right censoring is independent of the event process
- Laplace approximation to the conditional posterior is adequate; baseline and regression blocks fitted conditionally on each other
- Women are 'cured' (childless) if no birth by age 45

## Evaluation design
Two censoring scenarios (uniform censoring on (120, 299) giving rate close to 44%, or on (60, 299) giving 51%, with marginal cure rate of 40%); two sample sizes; four additive terms (two long-term, two short-term, one covariate shared). Metrics: mean absolute bias, root mean integrated squared error and mean coverage of pointwise 95% credible intervals for additive terms; bias, RMSE and coverage for regression parameters. Application: seven nested models M1-M7 per cohort compared by AIC; robustness with categorised earnings; predicted first-pregnancy probabilities for four prototypical earnings trajectories.

## Key results (with numbers)
- Simulation, additive-term coverage (Table 1): for f1 at n = 500 coverage is 81.2 (Scenario 1) and 80.2 (Scenario 2); at n = 1500 it is 93.1 and 93.0
- Table 1 RMISE of f1: 0.127 at n = 500 and 0.071 at n = 1500 (Scenario 1)
- Regression-parameter coverage (Table 2): gamma1 coverage is 81.6, 85.4, 83.8, 85.4 across the four settings; other parameters mostly between 89.4 and 96.0 nominal-ish
- Application: 15,248 women, 11,019 first births; share childless by 45 rises from 21.4% (cohort 1950-54) to 28.1% (cohort 1970-74); right-censored share rises from 0.2% to 3.3%
- AIC (Table 5): for cohort 1960-64, M2 (no earnings in timing) has 22273.80 against 22278.24 for M1, read as no earnings effect on tempo for that cohort; for 1950-54 M1 is 18084.19 against 18091.81 for M2
- Narrative: low earnings accelerated fertility timing and reduced childlessness in older cohorts; in recent cohorts low earnings delay first birth and childlessness levels are similar across earnings
- Fitting takes a couple of seconds on a basic laptop

## Stated limitations
- Covariates must be exogenous
- Identification in the cure part needs sufficiently long follow-up (referred to earlier papers)
- Censoring leaves uncertainty about final childless status (noted for the application)

## Stated future work
None explicitly stated; the discussion only summarises the extension and the substantive findings.

## Claims and support
- TVcure model allows unlimited changes in categorical or continuous covariates in both long- and short-term submodels | argument | Section 3.1, eq. (8)
- Laplace-based fixed-point penalty selection is fast and converges | application | Section 3.2, run time statement; no convergence proof
- Additive terms and regression parameters are well estimated with coverage close to nominal | simulation | Tables 1-2, Figures 1-2
- RMISE decreases proportionally to n^(-1/2) | simulation | Table 1, no formal rate result
- Earnings significantly relate to quantum and timing of first birth except tempo for 1960-64 | application | Table 5 AIC comparison
- Association between earnings and first birth flipped across cohorts, possibly due to the 2007 parental leave reform | argument | Section 5 and 6, no causal design

## Reader notes
- [reader note] The simulation design draws covariates that are constant within unit (Bernoulli, Normal, Uniform), so the paper's headline contribution, frequently changing time-varying covariates, is not exercised in Section 4.
- [reader note] The text says coverage is close to nominal, but Table 1 shows 81.2 and 80.2 for f1 at n = 500 and Table 2 shows gamma1 coverage of 85.4 even at n = 1500. Plug-in penalties and baseline (empirical Bayes ignoring uncertainty in lambda and phi) are the likely cause; see Wood (2006) and Marra and Wood (2012) on corrected smoothing-parameter-uncertainty intervals.
- [reader note] Table 1 prints an RMISE of 0.010 for the Scenario 2, n = 1500 cell of the second short-term term, out of line with neighbouring values; likely a typo (reporting problem). The Table 1 and 2 captions say Scenario 2 but both scenarios are shown.
- [reader note] Source of the application data is given as 2017 and 2019 extracts in the text but SUFVSKT 2018 in the Table 3 caption; text says '1950-55' for a cohort labelled 1950-54.
- [reader note] With covariate paths varying in time the cure fraction exp{-theta(v)} is no longer a fixed quantity: the cumulative hazard is the integral of theta(v(s)) f(s|v~(s)) and is not bounded by one theta. The interpretation of the 'quantum' effect and its identification under TVC is not proved.
- [reader note] Earnings and employment are plausibly endogenous to fertility (births cut earnings, anticipation of motherhood changes work), contradicting the exogeneity assumption. Kalbfleisch and Prentice (2002, Ch. 6) distinguish external from internal covariates; the interpretation of the cohort flip as policy-driven is only an argument.
- [reader note] 'Significant' is concluded from AIC differences only; AIC is not a test. Some differences are tiny (e.g. cohort 1965-69, M1 25038.94 against M3 25039.80), and the AIC uses conditional EDF, which is known to under-penalise when smoothing parameters are estimated (Greven and Kneib 2010).
- [reader note] Censoring is not tied to the 'cure' definition: women censored before age 45 are classed in the right-censored column, yet the cure model treats long-term survivors as cured; the share of such women grows by cohort, so cohort comparisons of quantum are partly extrapolation. No multiplicity control across five cohorts and seven models.
- [reader note] The register sample is not weighted or described by design; selection into the pension register (excluded civil servants, self-employed) may relate to earnings and fertility.
