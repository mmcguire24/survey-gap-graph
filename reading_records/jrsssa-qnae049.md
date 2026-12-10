---
paper_id: jrsssa-qnae049
doi: 10.1093/jrsssa/qnae049
title: Bayesian causal forests for multivariate outcomes: application to Irish data from an international large scale education assessment
authors: ["Nathan McJames", "Ann O'Shea", "Yong Chen Goh", "Andrew C. Parnell"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2303.04874
source_version: arXiv preprint (v1, submitted version, CC BY-NC-ND); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 2 to 6 only as extracted axis labels (no plotted values)", "supplementary material (MCMC update formulas for multivariate BCF, full covariate list) not in the text file", "equations partly garbled by extraction (heterogeneous-effect matrix)"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can Bayesian causal forests be extended to several outcomes sharing one treatment, so that jointly modelling mathematics and science achievement gives more accurate and tighter causal effect estimates, and what are the effects of a home study desk, often being hungry at school and often being absent on Irish eighth graders' achievement?

## Setup and estimand
Neyman-Rubin potential outcomes with SUTVA, ignorability and overlap. Outcome vector Y_i = mu_i + tau_i (Hadamard) Z_i + error, with p outcomes and a possibly different treatment indicator per outcome. Estimands: individual treatment effects tau_i and the survey-weighted average treatment effect (ATE) for each outcome, plus conditional effects via ICE and partial dependence plots.

## Data
Simulation: modified first Friedman function, 10 uniform covariates (5 are noise, two of them x6 and x7 moderate the heterogeneous effect), two outcomes, 500 training and 500 test observations per dataset, 1000 datasets per scenario. Application: TIMSS 2019 eighth grade Ireland, 4118 students (2118 male, 1948 female, 52 did not say, mean age 14.42), merged with 565 mathematics teachers, 409 science teachers and 149 principals, 50 covariates; achievement as five plausible values in mathematics and science. Public data (IEA); access level public.

## Methods
Multivariate BCF: two BART ensembles (mu with 50 trees, tau with 20 trees), propensity estimate from BART added as covariate in mu, one tree structure shared across outcomes, multivariate normal priors on terminal nodes, inverse-Wishart prior on the residual covariance, MCMC by Bayesian backfitting. Compared with univariate BCF (R package bcf) and BART S-learner (bartCause) fitted per outcome. Plausible values handled by running one chain per value (3500 burn-in, 1500 post burn-in each) and pooling; ATE computed as sampling-weighted mean of individual effects.

## Assumptions (as stated or clearly required)
- SUTVA
- Ignorability (no unmeasured confounding given the 50 covariates)
- Overlap
- Both outcomes share a tree structure, appropriate when outcomes are strongly correlated
- In the simulation both outcomes have the same prognostic function
- Plausible values pooled across chains represent measurement uncertainty

## Evaluation design
Monte Carlo study with homogeneous and heterogeneous treatment effects; treatment probability proportional to mu for Z1 and to minus mu for Z2; signal to noise between 2:1 and 1:1; homogeneous effects below 0.3 SD of y. Metrics: RMSE on mu and y, PEHE on tau, CRPS, 95% credible interval width. Application: posterior of weighted ATE, 95% credible intervals, ICE and PDP plots for moderators; convergence assessed visually.

## Key results (with numbers)
Table 1 (homogeneous, Y1): PEHE on tau 0.34 for multivariate BCF, 0.41 for BCF, 0.52 for BART; RMSE on mu 1.58, 1.79, 1.69; RMSE on y 3.98, 4.07, 4.02. Heterogeneous, Y1: PEHE on tau 0.41, 0.49, 0.57; CRPS on tau 0.27, 0.31, 0.36. The three methods are close for predicting y. Table 2 (TIMSS): treatment group sizes 3672 (89%) study desk, 954 (23%) often hungry, 503 (12%) often absent. Mathematics ATE 6.10 (95% CI 0.20, 11.67) for study desk, -6.98 (-11.15, -2.78) for hunger, -7.08 (-12.47, -1.55) for absence. Science ATE -1.93 (-8.57, 5.34), -6.24 (-10.82, -1.72), -2.74 (-8.44, 3.42). A 7.3 point effect is 0.1 SD in mathematics (mean 524, SD 73). Mathematics and science achievement correlate at r = 0.85.

## Stated limitations
- Shared tree structure may hurt when outcomes are weakly or not correlated (cites Rahman et al. 2017 for random forests)
- Treatment-specific moderators and mechanisms (for example free school meals) cannot be checked, only speculated on
- Reasons for absence cannot be distinguished

## Stated future work
- Let subsets of mu trees and tau trees predict each outcome separately
- Apply the model to other fields such as drug effects on systolic and diastolic blood pressure

## Claims and support
Multivariate BCF estimates tau and mu more accurately than univariate BCF and BART | simulation | Section 4, Table 1, Figure 2
Credible intervals are narrower and well calibrated | simulation | Figure 2 (widths), Table 1 CRPS; coverage itself not tabulated
Multivariate BCF is competitive for predicting y | simulation | Table 1
Study desk raises mathematics achievement, no clear effect on science | application | Table 2
Often hungry and often absent lower achievement | application | Table 2
School resources, home resources and parent education moderate effects | application | Figures 4 to 6 (descriptive plots, no tests)
Gains are expected when outcomes are strongly correlated | argument | Discussion, citation of Rahman et al.

## Reader notes
[reader note] The simulation gives both outcomes the identical prognostic function mu and a similar effect structure, which is the most favourable case for a shared tree structure; the claimed benefit is not shown for weakly correlated or differently structured outcomes, although the paper itself flags this.
[reader note] Coverage is claimed (good coverage in each test) but no empirical coverage rates are tabulated; narrower intervals only support calibration if coverage is checked. CRPS is not a coverage test.
[reader note] No Monte Carlo standard errors or paired differences are reported for Table 1 over 1000 datasets, so the size of differences like PEHE 0.34 versus 0.41 is not accompanied by uncertainty.
[reader note] TIMSS stratified two-stage cluster design is handled only by weighting individual effects in the ATE; the model itself ignores clustering of students within schools, so credible intervals likely understate design uncertainty (compare design-based variance estimation, Lumley 2010).
[reader note] Pooling five plausible-value chains is not the same as Rubin's combining rules or the TIMSS jackknife-plus-plausible-value procedure; pooled posterior draws may mix imputation and model variance correctly or not, untested.
[reader note] Ignorability is the key causal assumption and is not probed: hunger and absence are plausibly related to unmeasured home circumstances, and no sensitivity analysis (for example Rosenbaum bounds or E-values, VanderWeele and Ding 2017) is given. Causal wording such as verifying results within a causal framework is therefore strong; cross-sectional questionnaire data also leave timing and reverse causation open.
[reader note] Six treatment-outcome intervals are reported without multiplicity control, and interpretations of the study desk and absence effects on mathematics rest on lower limits 0.20 and -1.55 close to zero.
[reader note] The text says the hunger effect is almost identical for mathematics and science; Table 2 gives -6.98 and -6.24, which is compatible but the difference is not assessed. Joint posterior of the two ATEs is plotted but no contrast is reported.
[reader note] Treatment variables are self-reported by 14-year-olds (hungry, absent, desk), so misclassification of Z is likely; it biases ATE estimates and is not discussed.
[reader note] The statement that the model captures moderation through ICE and PDP plots is descriptive; tau trees can show spurious heterogeneity, and moderators are not tested.
