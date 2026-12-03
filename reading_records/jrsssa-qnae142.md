---
paper_id: jrsssa-qnae142
doi: 10.1093/jrsssa/qnae142
title: Hierarchical Bayesian models to mitigate systematic disparities in prediction with proxy outcomes
authors: ["Jonas M. Mikhaeil", "Andrew Gelman", "Philip Greengard"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2403.00639
source_version: arXiv preprint (v2, submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendices A (proofs), B (diabetes thresholds, Table 1) and C (which parameters need strong priors) are not in the text file", "Figures 1-7 are only available as axis labels and captions; plotted values not seen", "Section 3 simulation settings (sample size, replications) not given in the main text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
When the outcome is only observed through a proxy label whose error depends on covariates, can Bayesian hierarchical measurement models give more accurate and less disparate predictions of the true outcome than regression on the proxy?

## Setup and estimand
True outcome u is latent, proxy y observed, covariates X. Target is prediction of u (for example E(u1 | y0, X)) and the correlation of prediction error with a covariate such as neighborhood policing or insurance status. Label bias means the error u minus y is correlated with X or u.

## Data
(1) Simulated linear structural equation model of criminal behavior and arrests at two time points, taken from Zanger-Tishler et al. (2024); synthetic, code public. (2) National Health and Nutrition Examination Survey, ready-to-analyze version of Coots et al. (2023), with self-reported diagnosed diabetes and blood-sugar-measured undiagnosed diabetes; public. Sample sizes are not stated in the main text.

## Methods
Proposition 1 gives the population least-squares solution on a proxy as (1 + gamma) beta + alpha, where alpha and gamma come from regressing the error on X and u. Proposition 2 gives the covariance between X and prediction error. Proposition 3 gives a lower bound on the MSE of proxy regression in terms of the MSE of regression on the true outcome. Leakage model: two-period Gaussian hierarchical model with latent u1, u2, proxies depending on X and u, with strong priors on beta, gamma and sigma_u and weak priors elsewhere. Threshold model: logistic latent severity u1, diagnosis occurs when a second latent variable crosses an insurance-dependent threshold, no false positives assumed. Fitted in Stan.

## Assumptions (as stated or clearly required)
- Model structure of the measurement process is known
- Non-identified parameters (beta, gamma, thresholds) are given informative priors from outside knowledge
- No false positive diagnoses (u3 at least y)
- Gaussian errors in the leakage model; sigma_u known
- Covariates treated as random, population-level expectations exist

## Evaluation design
Section 3: comparison of simple regression, complex regression (with neighborhood), Bayesian error model and an oracle trained on true outcomes, over a grid of beta, by RMSE and correlation of prediction error with neighborhood; then multiplicative misspecification of beta and gamma at three prior scales. Section 4: calibration plots of predicted vs observed diabetes risk by insurance status against logistic regression on true outcomes; classification metrics in Table 1 (appendix).

## Key results (with numbers)
- Error model RMSE is lower than both regressions for all beta and close to the oracle (Figure 4, values not printed)
- Prediction error of the error model is uncorrelated with neighborhood when the model includes it and priors are right; dropping neighborhood reintroduces correlation
- Misspecifying gamma or beta degrades RMSE; correct beta is paramount for removing disparity (gamma_true 0.4, beta_true 0.2 in Figure 6)
- In the diabetes example, 29% of uninsured diabetics are undiagnosed against 16% of insured (Fang et al., 2022), used to set thresholds; the threshold model is better calibrated than simple or complex logistic regression for insured and uninsured
- Proxy regression underpredicts risk, more so for the uninsured

## Stated limitations
- Needs substantial domain knowledge for the structure and non-identified parameters
- Complexity of the measurement process may make tight priors unrealistic
- Using protected-class information may violate no-disparate-treatment doctrine; not resolved
- Examples are illustrations, not case studies

## Stated future work
- Extensions where proxies influence later outcomes (for example arrests deterring crime)
- More complex settings with many correlated covariates affecting measurement error

## Claims and support
Proxy regression solution equals (1 + gamma) beta + alpha | proof | Proposition 1, Appendix A
Proxy-label prediction error is correlated with covariates when the error is | proof | Proposition 2
Proxy MSE is bounded below by true-label MSE plus a quadratic term | proof | Proposition 3
Error model beats simple and complex regression, near oracle | simulation | Section 3.1, Figure 4
Error model removes disparity in prediction by neighborhood | simulation | Figure 5
Beta misspecification matters most for disparity | simulation | Figure 6
Threshold model beats regression for diabetes risk | application | Section 4, Figure 7, Table 1
Measurement models allow sensitivity analysis that classical methods lack | argument | Sections 3.1, 3.3

## Reader notes
[reader note] Section 3.1 draws the strong priors on beta and gamma centered at the true values with sd 0.1, and the model matches the data-generating process. The reported advantage is therefore close to a best case; Figure 6 shows how fast it erodes.
[reader note] Proposition 3 is stated as an inequality; since the least-squares projection is orthogonal, the gap may be an equality under the stated expectations. Appendix A was not available to check.
[reader note] No Monte Carlo error, number of replications, or posterior interval coverage is reported in the main text, so differences in RMSE cannot be judged against simulation noise.
[reader note] The threshold model with one-sided errors and no false positives conflates misdiagnosis with self-report error. NHANES self-reported diagnosis is subject to reporting error, so u3 at least y may fail.
[reader note] Thresholds are set from published undiagnosed shares by insurance, which are themselves estimated from NHANES; the evaluation therefore reuses the information that tunes the model, a form of leakage in the validation.
[reader note] NHANES is a complex probability survey; the text does not mention the survey weights or design variance, so predicted risk and calibration are not design-consistent as presented.
[reader note] Partial identification (Manski bounds; Gustafson 2015) would give the range of predictions without priors; the paper uses priors plus a sensitivity grid instead, and no formal link between the two is provided.
