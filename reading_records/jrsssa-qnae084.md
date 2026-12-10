---
paper_id: jrsssa-qnae084
doi: 10.1093/jrsssa/qnae084
title: Synthesis estimators for transportability with positivity violations by a continuous covariate
authors: ["Paul N. Zivich", "Jessie K. Edwards", "Bonnie E. Shook-Sa", "Eric T. Lofgren", "Justin Lessler", "Stephen R. Cole"]
journal: JRSS A
date: 2025-01
source_url: https://arxiv.org/pdf/2311.09388
source_version: arXiv preprint v3 (submitted version, 31 May 2024), CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1, 2 and 3 (only captions in text)", "Appendices 1 and 2 (proofs of identification, consistency and asymptotic normality, multiple robustness) are cited but not in the text file", "Several estimating-function matrices are garbled by extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How can the average causal effect in a target population be estimated when an external study (e.g. a trial) has no units in part of the covariate range of the target because of a continuous covariate threshold (structural positivity violation), using external information in a mathematical model to fill the gap?

## Setup and estimand
R=1 marks a sample of the target population (covariates only), R=0 an external population with randomized or exchangeable treatment A and outcome Y. Target psi = E[Y1|R=1] - E[Y0|R=1]. Positivity of sampling fails where V exceeds a threshold v0 (or below it). psi is split by law of total expectation into a part psi0 for the region with positivity (statistical model) and psi1 for the nonpositive region (mathematical model with parameters lambda, assumed to contain the truth).

## Data
Simulation: synthetic data inspired by HIV ART trials, target CD4 baseline V = 375 times Weibull(1, 1.5), W ~ Bernoulli(0.2), external sample selected only when V <= 300; n1 = 1000 with n0 = 1000 or 500; 1000 repetitions; truth approximated with 20 million simulated units. Application: ACTG 175 randomized trial (women only, n0 = 276, public-use) and WIHS cohort wave one (n1 = 1932, women with HIV, baseline covariates only, public access).

## Methods
Two augmented inverse probability weighting (weighted-regression AIPW) synthesis estimators: one based on a marginal structural model with shifts nu supplied by a mathematical model, one based on a conditional average causal effect (CACE) model with shifts delta. Variance by empirical sandwich (M-estimation) for bounds, or a semiparametric bootstrap with draws of mathematical parameters from specified distributions (normal, trapezoid, uniform null). Compared with restricting the target population, restricting the covariate set, and statistical-model extrapolation (shown to be a special case of synthesis with a zero-centred mathematical model).

## Assumptions (as stated or clearly required)
- Consistency, treatment exchangeability and positivity in the external population (Equations 1 to 3)
- Conditional sampling exchangeability (4) and sampling positivity (5), modified to hold only in the region with positivity (4', 5')
- Actions are well defined for everyone in the target population
- The set of mathematical models contains the true outcome or effect structure in the nonpositive region (psi1 in M_lambda)
- Parametric nuisance models for treatment, sampling and outcome correctly specified (or multiply robust combination)
- External information on parameters correctly reflects uncertainty about lambda

## Evaluation design
Monte Carlo with two outcome scenarios (linear extension valid; nonlinear in the nonpositive region so linear extrapolation fails), metrics bias, relative bias, confidence limit difference (CLD) and 95% CI coverage, 10,000 bootstrap iterations per synthesis fit; external information generated from an independent sample of size n2 (2000 or 8000) so that mathematical parameters are correct in expectation; trapezoid and uniform null variants. Empirical illustration with ACTG 175 and WIHS using bounds on the CACE in two nonpositive regions.

## Key results (with numbers)
- Scenario 1, n1 = 1000, n0 = 1000: restricted population bias -21.0, coverage 0%; restricted covariates bias -26.5, coverage 0%; extrapolation bias 1.5, coverage 95%; synthesis MSM normal (n2 = 2000) bias 2.4, CLD 25.0, coverage 94%; uniform null CLD 73.2, coverage 100%.
- Scenario 1, n0 = 500: extrapolation coverage 93%, CLD 36.7; synthesis MSM normal (n2 = 2000) CLD 33.5, coverage 94%.
- Scenario 2, n0 = 1000: restricted population bias -11.2, coverage 0%; restricted covariates bias -20.0, coverage 2%; extrapolation bias 25.3, relative bias 0.22, coverage 7%; synthesis MSM normal (n2 = 2000) bias 1.0, coverage 95%; uniform null bias 26.1, CLD 73.2, coverage 95%.
- Scenario 2, n0 = 500: extrapolation coverage 25%, restricted covariates coverage 17%; synthesis MSM normal (n2 = 2000) coverage 94%.
- Increasing n2 from 2000 to 8000 reduced CLD only slightly (25.0 to 24.3 in scenario 1).
- Application: 71% of WIHS in the positive region, 20% in the lower and 9% in the upper nonpositive region. Synthesis CACE bounds 50 to 94 cells/mm3 with CI limits 23 and 120. Naive 41 (95% CI: 5, 77); restricted population 78 (95% CI: 41, 115); restricted covariates 64 (95% CI: 18, 110); extrapolation 51 (95% CI: -47, 150).

## Stated limitations
- Synthesis relies on quality external information; invalid information biases estimates
- Only nonpositivity from unrealized possibilities can be handled, not logical impossibilities
- Potential outcomes must be well defined for the whole target population
- Parametric finite-dimensional nuisance models used
- Baseline versus screening CD4 mismatch makes the application thresholds not sharply defined

## Stated future work
- Other positivity assumptions (confounding, missing data, measurement error) and random nonpositivity
- Time-to-event outcomes and time-varying confounding
- Targeted maximum likelihood, g-estimation, machine learning nuisance estimation
- Using the mathematical model to regularise the statistical model; mechanistic models; robustness to misspecified mathematical model
- Diagnostics and sensitivity analyses

## Claims and support
Synthesis estimators have little bias and near-nominal coverage when mathematical parameters are correct in expectation | simulation | Tables 1 and 2
Statistical extrapolation is a special case of synthesis with a zero mathematical model | argument | Section 3.2.3
Restricting target population or covariate set is biased under effect heterogeneity by V | simulation | Tables 1 and 2
Synthesis MSM and CACE estimators are consistent and asymptotically normal under correct mathematical model | proof | Appendix 2 (not seen)
Statistical part of the synthesis AIPW is multiply robust | proof | Appendix 2 (not seen)
Two-drug ART is beneficial on 20-week CD4 in WIHS target | application | Section 5.3, bounds 50 to 94

## Reader notes
[reader note] The simulation draws the mathematical parameters from an independent sample generated from the same target-population model, so they are unbiased by construction. Coverage near 95% therefore says nothing about misspecified external information, the main practical risk; the uniform null case with 100% coverage in scenario 1 only shows conservativeness.
[reader note] In scenario 2 the uniform-null synthesis estimator has bias 26.1 yet coverage 95% only because its CLD is 73.2; coverage is achieved by width, not accuracy.
[reader note] The text says CI coverage was near zero for all non-synthesis methods in scenario 2, but Table 2 shows extrapolation 7% and, for n0 = 500, 17% and 25%; minor text-table imprecision.
[reader note] The point estimate is the bootstrap median, and the intervals are percentile intervals of a mixture of frequentist resampling and prior-like draws; its frequentist coverage is not established beyond the simulated cases. Only one data-generating design and 1000 repetitions were used, so Monte Carlo error on coverage is about 0.7 percentage points near 95% (my own derivation).
[reader note] The reported bounds are formed from extremes over delta combinations with Wald limits at the extremes; this is a Vansteelandt et al. (2006) style ignorance region, and Imbens-Manski type intervals would give coverage of psi rather than of the bound set.
[reader note] In the application the trial restriction rests on screening CD4 that is not in the public data, and the upper bounds on delta come from small studies; no sensitivity analysis on delta is shown, and the choice delta2 = 100 for high CD4 is weakly supported.
[reader note] Link to survey methods: this is a coverage problem for a nonprobability or external sample relative to a target frame; known results on bounds under missing support (Manski) and model-assisted calibration with extrapolation provide natural comparators.
