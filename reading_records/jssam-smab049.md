---
paper_id: jssam-smab049
doi: 10.1093/jssam/smab049
title: Inference from Nonrandom Samples Using Bayesian Machine Learning
authors: [Yutao Liu, Andrew Gelman, Qixuan Chen]
journal: JSSAM
date: 2022 (published issue); arXiv v1 2021-04-12
source_url: https://arxiv.org/pdf/2104.05192
source_version: arXiv preprint v1 (Apr 2021); the published JSSAM version may differ
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-11-30
record_version: 1
gaps_in_reading: [exact coverage values (shown only in Figure 3), applied estimates shown only in Figure 5]
---

## Research question
How to estimate population means from a non-random sample when many auxiliary variables are observed in both the sample and the whole target population. Survey inference is treated as one case of generalizing from non-random samples. The proposal replaces the parametric model in regression-poststratification with Bayesian sum-of-trees models (BART and soft BART), optionally adding an estimated inclusion propensity as a predictor.

## Setup and estimand
- Population U of size N; discrete auxiliaries Z and continuous auxiliaries X known for every population unit; outcome Y observed only in the sample s of size n.
- Estimand: the finite-population mean of Y, and means within subpopulations.

## Data
- **Simulations:** artificial populations of N = 3,000 with samples of n = 600 drawn under informative selection; binary Z (p variables) and continuous X (r variables, uniform on 0 to 1). Access: reproducible from the description.
- **OHARNG (Ohio Army National Guard) mental health survey:** N = 12,570 soldiers, n = 2,562 respondents. Outcome: trauma score, analyzed as log(y + 1). Auxiliaries: age, sex, race, rank, marital status (categorical), years of service (continuous). Access: restricted.
- **NYC COVID-19 cohort:** 470 hospitalized patients on hydroxychloroquine with or without azithromycin; 244 have a day-2 QTc. Outcome: QTc change from day 0 to day 2. Auxiliaries: baseline QTc, treatment, gender, age, race, log BMI and 7 biomarkers. Access: restricted clinical data.

## Methods
- **Baselines:** poststratification and raking (both feasible only with a few discrete auxiliaries) and the regression-poststratification (RP) estimator. The paper notes RP equals poststratification under a saturated model, and that MRP is hard to apply in high dimensions.
- **Outcome model:** Y = G(Z, X) + e, with e ~ N(0, sigma^2) and G a sum of M = 50 trees. BART uses hard splits; SBART uses probabilistic (soft) splits with sparsity-inducing priors. Default priors (Linero and Yang 2018). Cross-validation for M and the hyperparameters is mentioned but not used.
- **Estimator:** in each MCMC draw, predict every population unit, then use observed values for sampled units and predictions for the rest; average over the population. Point estimate = posterior median; intervals = equal-tailed posterior quantiles. Subpopulations are handled the same way.
- **Propensity extension (BART-P, SBART-P):** model inclusion with probit BART, take the posterior-mean propensity and add it as a covariate in the outcome model. When sample and population cannot be linked unit by unit, round X, form cells by (Z, rounded X) and model binomial counts per cell. Follows Little and An (2004) and Tan, Flannagan and Elliott (2019).
- **Model checking:** posterior predictive checks on the mean, variance and a standardized discrepancy.

## Assumptions (as stated or clearly required)
- Ignorable selection given the observed auxiliaries. Argued to be "reasonable" when many auxiliaries are used; not stated as a formal condition.
- Overlap / positivity: not named, but the failures in scenario S3 show it is required.
- Gaussian i.i.d. errors on the (possibly transformed) outcome scale.
- Population values of the auxiliaries are known for all units.

## Evaluation design
- 500 replicates per scenario.
- S1: p = 3, r = 1; selection under-samples X1 in (0.5, 1). The only scenario that includes poststratification (tertiles) and raking (quintiles).
- S2: p = 30, r = 10; S1 plus noise variables.
- S3: as S2 with selection reversed, so the lower tail of X1 is sparse (especially X1 <= 0.25).
- S4: interactions in both Y and the selection model; X3 and X5 drive selection but do not affect Y.

## Key results (with numbers)
Empirical bias / RMSE (true mean 19.88 in S1-S3, 27.74 in S4):

| Method | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Raw | -2.99 / 2.99 | -2.99 / 2.99 | 2.43 / 2.43 | 3.13 / 3.14 |
| Poststratification | -0.37 / 0.43 | n/a | n/a | n/a |
| Raking | -0.16 / 0.22 | n/a | n/a | n/a |
| BART | -0.08 / 0.17 | -0.17 / 0.22 | 0.37 / 0.43 | 0.07 / 0.17 |
| BART-P | -0.06 / 0.18 | -0.12 / 0.20 | 0.30 / 0.38 | 0.06 / 0.17 |
| SBART | -0.08 / 0.17 | -0.10 / 0.19 | 0.24 / 0.32 | 0.04 / 0.16 |
| SBART-P | -0.07 / 0.18 | -0.10 / 0.19 | 0.24 / 0.32 | 0.04 / 0.16 |

Monte Carlo standard errors of the bias are below 0.0075.

Coverage (from the figure, described qualitatively): S1, BART and SBART near nominal, poststratification and raking undercover. S2, BART undercovers, the other three are valid. S3, BART and SBART undercover because of bias; BART-P improves but does not fix it. S4, BART and SBART near nominal.

Sparse-tail diagnostic (S3): about 5% of samples have no units with X1 < 0.1, and a third have fewer than 10 units with X1 < 0.2. SBART tracks the true mean function better than BART where data are sparse, but both fail where there are no data.

OHARNG: posterior predictive p-values near 0.5 for all four methods. All Bayesian estimates of mean log trauma are below the raw sample mean; BART and SBART agree; adding the propensity changes little. The authors recommend reporting SBART.

NYC COVID-19, all 470 patients: raw estimate 18.9 ms (95% CI 14.8 to 23.0); SBART using baseline QTc and treatment 16.7 ms (13.7 to 19.7); adding the other covariates changes little. For patients over 80 (n = 87), SBART gives smaller estimates and narrower intervals than the raw estimator.

## Stated limitations
- BART and SBART fail when selection leaves outcome-relevant continuous covariates sparse in their tails; the propensity adjustment does not fix this. Users are advised to check covariate ranges and consider transformations.
- BART-P does not fix the undercoverage in S3, and the gains from SBART-P are small.

## Stated future work
No dedicated section. The paper notes the approach is general: any Bayesian machine-learning method that gives valid predictions could be used.

## Claims and support
- BART-P / SBART-P are doubly robust (consistent if either model is correct) | citation (Long, Hsu and Li 2012), not derived for this estimator | methods section
- Valid inference with near-nominal coverage in high dimensions | simulation (4 designs) | simulation results
- Ignorability is reasonable with many auxiliaries | argument | introduction / methods
- SBART performs best and is recommended | simulation (4 designs, M = 50, default priors) | conclusions
- Raking implicitly assumes an additive propensity model, poststratification an interaction model; soft trees borrow information adaptively; sparsity priors exclude noise variables | argument | discussion
- Regularized prediction is more efficient than MRP and weighting in high dimensions | argument (bias-variance reasoning) | discussion

## Reader notes
- [reader note] Recommendations rest on N = 3,000, n = 600, 4 designs and fixed tuning; robustness to M and priors is untested.
- [reader note] Binary and heavy-tailed outcomes are not studied.
- [reader note] The applied results are mostly in figures, which limits reproduction from the text.
