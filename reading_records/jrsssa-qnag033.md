---
paper_id: jrsssa-qnag033
doi: 10.1093/jrsssa/qnag033
title: A time-varying bivariate copula joint model for longitudinal and time-to-event data
authors: ["Zili Zhang", "Christiana Charalambous", "Peter Foster"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2209.04787
source_version: arXiv preprint (submitted version, v2 dated 1 Dec 2024); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (boxplots of AUC/PE, fitted tau(t) curves) are not available as text", "supplementary materials with remaining simulation outputs (negative correlation case, scenario 2)", "Appendix A/B tail (Frank copula likelihood and conditional densities of Appendix B) only partly read", "some equations garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can the usual conditional-independence assumption of shared-random-effects joint models for longitudinal and survival data be relaxed by adding a time-varying bivariate copula that links the longitudinal value and the event time at each visit, and does this improve estimation and dynamic prediction?

## Setup and estimand
Longitudinal outcome follows a linear mixed model, the hazard is proportional with piecewise-constant baseline and shared random effects. Conditional on random effects and survival to visit time s_ij, the pair (event time, longitudinal value at s_ij) is joined by a bivariate copula (Gaussian, t_nu, Clayton or Frank) with Kendall's tau(t) modelled through a log-ratio transform r(t) expanded in cubic B-splines. Targets are the regression and variance parameters, the tau(t) function, and dynamic survival probabilities pi_i(u|t) for new subjects.

## Data
Simulated data: N = 500 Monte Carlo samples of n = 200 subjects for estimation, N = 100 for prediction; two visit schedules (up to 11 and up to 6 measurements). Real data: Mayo Clinic primary biliary cirrhosis (PBC) trial data, 312 patients, 1974 to 1984, serum bilirubin (log scale), public. Code on GitHub.

## Methods
Likelihood built interval by interval with the copula acting on conditional margins given survival to the visit; random effects integrated by subject-adaptive multivariate Gaussian quadrature using the posterior of b given y; maximisation with nlm or optim, SEs from inverse Hessian; number of B-spline bases chosen by AIC and BIC; first-order empirical-Bayes plug-in for dynamic prediction; AUC and prediction error (Brier) with censoring-weighted estimators; leave-one-out cross-validation on PBC. A heuristic asymptotic argument (ni to infinity, n fixed) says copula misspecification does not affect longitudinal and random-effect parameters.

## Assumptions (as stated or clearly required)
- Linear mixed longitudinal model with Gaussian errors and Gaussian random effects, correctly specified
- Proportional hazards with shared random-effect association, piecewise-constant baseline
- Visit times and censoring uninformative given baseline covariates
- Conditional independence between visit intervals given random effects
- Copula family is parametric; tau(t) lies in the B-spline span
- Marginal of the longitudinal value given survival to visit time is normal

## Evaluation design
Simulation: 4 data-generating copulas by 3 tau cases (constant 0.5, time-varying, constant -0.5) by 2 visit schedules, fitted by Gaussian-copula (GJM-k), t4-copula (T4JM-k) and regular (RJM) joint models; bias, SE, SD and 95% CP reported. Prediction study compares AUC and PE to an exact model (EJM). PBC application with three fits and leave-one-out AUC and PE for t = 1 to 10 with a one-year horizon, plus two case-study subjects.

## Key results (with numbers)
Simulation case 1 (tau = 0.5, Gaussian dataset): RJM gives gamma estimate -0.766 against true -0.5 with coverage 0.058, while GJM-4 gives -0.509 with coverage 0.966. For the Clayton dataset RJM gamma is -0.851 with coverage 0.004, GJM-4 gives -0.515. Case 2 (time-varying tau, GJM-6 on Gaussian data): gamma -0.517; RJM gamma -0.500 with all parameters nearly unbiased, because positive and negative parts cancel. AIC and BIC for Gaussian datasets in case 2 are lowest at 6 basis functions: AIC 12770.16, BIC 12842.73. PBC: loglik -1928.047 (PRJM), -1889.185 (PGJM), -1887.934 (P18TJM); AIC 3904.094, 3840.37, 3837.868; BIC 3993.926, 3956.403, 3953.901; nu chosen as 18. Selected bases: 6 for mu(t), 7 for tau(t), 7 baseline-hazard pieces. gamma estimate 1.318 (SE 0.088) under PRJM versus 1.243 (SE 0.083) under PGJM. Leave-one-out AUC at t = 8, 9, 10: PGJM 0.782, 0.883, 0.929; PRJM 0.746, 0.796, 0.864. PE at t = 9 and 10: PGJM 0.090 and 0.070 against PRJM 0.107 and 0.097. At t = 4 and 5 PRJM AUC (0.852, 0.770) is slightly above PGJM (0.843, 0.757).

## Stated limitations
- Choice of tau(t) flexibility matters (underfit harms prediction); knots chosen by AIC/BIC; roughness penalty left for future work
- Conditional independence within the longitudinal process given random effects retained; effect of violating it unknown
- Fixed effects and random effects constant in t
- No score test for conditional independence yet
- Wide confidence intervals for tau(t) late in follow-up where data are sparse

## Stated future work
- Penalised spline estimation of tau(t)
- Functional (time-varying) fixed and random effects
- Score test for conditional independence given random effects
- Behaviour when within-longitudinal independence fails

## Claims and support
Estimators of longitudinal and random-effect parameters are robust to copula misspecification | argument (asymptotic sketch) plus simulation | Section 2.4, Table 2, Table 3
Proposed model predicts survival better than regular joint model | simulation and application | Figures 4 and 5, Table 5
Gaussian copula is adequate in practice | simulation and application | Sections 3 and 4
Regular joint model biased when copula association is constant and strong | simulation | Table 2
AIC and BIC select the correct number of spline bases | simulation | Table 1 (average AIC/BIC, one dataset type)
Time-varying residual association exists in PBC data | application | Table 4, Figure 7
Significantly better fit and prediction than regular joint model on PBC | application (no formal test given) | Table 4, Table 5

## Reader notes
[reader note] Table numbering is inconsistent: the text calls the AIC/BIC table 'Table 1' and the case 1 results 'Table 1' as well, while the printed captions are Table 1 (AIC), Table 2 (case 1) and Table 3 (case 2). The caption of Table 2 says 'GJM-4, T4JM-4 and RJM' but the text refers to it as Table 1. Reporting problem.
[reader note] The case 2 formula tau(t) = [exp{r(t)}-1]/[exp{r(t)}-1] is a typo; the inverse of r = log{(1+tau)/(1-tau)} has a plus sign in the denominator.
[reader note] The PBC arithmetic does not close: 149 deaths, 29 transplants and 143 alive sum to more than the 312 patients stated. Also the text gives the maximum event time as 14.106 in one place and 14.306 in another.
[reader note] Section 2.4 argument is heuristic: with n fixed and ni to infinity, the longitudinal likelihood dominates and only theta_y and theta_b are identified in the limit; this says nothing about theta_t and theta_alpha, and the paper's own Table 2 shows moderate bias in D under RJM at 11 visits. The consistency statement is limited to the pair of parameters and does not cover n to infinity with ni fixed, which is the regime of simulations and the PBC data. White (1982) pseudo-true values are invoked but not derived.
[reader note] Under the copula model the longitudinal margin is declared normal given survival to s_ij and b_i; the induced unconditional law of the visit value and the event time then are not those of the sub-models (1) and (2), so gamma and beta_2 lose their marginal interpretation. The Discussion says the copula does not change the survival marginal, but only the conditional margin given alive is held fixed.
[reader note] Simulation findings show that RJM bias in gamma has sign and size depending on the copula family (Clayton worst, Frank least) at equal Kendall tau, which is expected since lower tail dependence differs; the 'robustness to copula misspecification' therefore applies to the beta and variance parameters but tau-hat itself is biased by family, so tau(t) is not interpretable across families.
[reader note] Case 2 is designed so positive and negative tau cancel; RJM looks unbiased there by construction. Not a general statement that RJM is safe under time-varying tau.
[reader note] 'Significantly better' is used for PBC AIC/BIC and leave-one-out AUC and PE without any test, standard error or bootstrap interval; the AUC differences at single time points (about 10 to 30 events near t = 8 to 10) are likely within noise. Table 5 is evaluated at ten horizons with no multiplicity control, and tau(t) is chosen by AIC on the same data, so the improvement is partly selection. A likelihood ratio test of tau = 0 has a nonstandard null (spline coefficients, boundary-free but weakly identified when tau is near 0) and was not reported.
[reader note] Only 100 Monte Carlo samples are used for prediction and N = 500 for estimation; coverage values like 0.900 for D11 under correct models indicate modest undercoverage of the Hessian-based SE for variance components. The unspecified-versus-piecewise baseline hazard SE issue they cite (Hsieh et al.) is not revisited.
[reader note] Censoring is stated as an exponential rate 0.011 with 'around 50%' censored; the censoring rate is not reproduced from the settings given (h0 = 1 with covariate effects) and is hard to verify.
[reader note] Missing-not-at-random visit processes and informative dropout through the longitudinal marker (the usual reason for joint modelling) are assumed away by the uninformative visit-time assumption.
