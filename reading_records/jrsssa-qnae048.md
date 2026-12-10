---
paper_id: jrsssa-qnae048
doi: 10.1093/jrsssa/qnae048
title: Hierarchical multinomial processing tree models for meta-analysis of diagnostic accuracy studies
authors: ["Annamaria Guolo"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2301.04985
source_version: arXiv preprint v1 (submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (Tables S1-S4, Figures S1-S2, low-accuracy and n=25 results) not in the text file", "Figures 1-4 are only partly legible as extracted axis text; the coverage values themselves are not readable", "Table 4 columns are garbled (a duplicated study index column) and were interpreted by position"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can the multinomial processing tree model, used so far in fixed-effects form for diagnostic accuracy meta-analysis, be extended to a hierarchical random-effects model that beats the usual approximate-normal bivariate model for sensitivity and specificity, while also estimating study-specific disease prevalences?

## Setup and estimand
- Each of n studies gives a 2x2 table (TP, FP, FN, TN) against a reference standard assumed perfect.
- Targets: mean transformed sensitivity and specificity (eta-bar, xi-bar), between-study variances, their correlation rho, summary SE and SP, and study prevalences pi_i.
- Fixed-effects tree model: cell probabilities pi_i*SE, pi_i*(1-SE), (1-pi_i)*(1-SP), (1-pi_i)*SP, with n+2 parameters.
- Hierarchical version: study-specific SE_i, SP_i transformed by logit, probit or cloglog follow a bivariate normal; the likelihood factorises into a prevalence part and an accuracy part.

## Data
- Simulated: study sizes uniform on [50, 200], 1,000 replicates per scenario, access fully synthetic.
- Real: 20 studies of the confusion assessment method for delirium screening, taken from Shi et al. (2013) published 2x2 counts (Table 4); public aggregate data.

## Methods
- Hierarchical MTM: likelihood (3) with a two-dimensional integral over the random effects, evaluated by Gauss-Hermite quadrature with 21 nodes, optimised by Nelder-Mead (BFGS or new starting values on failure).
- Prevalence estimated in closed form as the observed fraction of positives P_i/n_i.
- Standard errors of accuracy parameters by the sandwich method.
- Comparator: approximate bivariate normal-normal model with known within-study variances (Reitsma-type), closed-form likelihood.

## Assumptions (as stated or clearly required)
- Reference standard is perfect
- Studies independent
- Random effects bivariate normal on the link scale
- Within-study counts exactly binomial for the MTM, approximately normal with known variance for the comparator
- Prevalence is a fixed study parameter unrelated to sensitivity and specificity

## Evaluation design
- Scenarios: number of studies n in {10, 25}, prevalence in {0.20, 0.35}, rho in {0.2, 0.6, 0.8}, (SE,SP) = (0.9, 0.85) or (0.80, 0.92), three link functions.
- Criteria: bias, standard deviation, average standard error, Wald coverage at 0.95 for eta-bar and xi-bar, failure rate; non-converged runs were excluded from summaries.
- Application to the delirium meta-analysis with logit link chosen by AIC.

## Key results (with numbers)
- High accuracy, n = 10, prevalence 0.20, logit link, rho 0.2: bias of eta-bar is -0.622 (s.d. 0.313, s.e. 0.380) for LIK versus -0.029 (0.465, 0.461) for MTM (Table 2).
- Same cell, variance of eta: bias -0.680 for LIK versus -0.290 for MTM; rho bias 0.066 (LIK) versus 0.009 (MTM).
- Cloglog link, rho 0.2: bias of sigma^2_eta -0.831 for LIK versus -0.015 for MTM.
- Prevalence 0.35, logit, rho 0.2: eta-bar bias -0.432 for LIK versus -0.017 for MTM (Table 3).
- MTM s.d. is larger than LIK (for example 0.465 versus 0.313 for eta-bar at the first cell); the text calls this a slight increase.
- Wald coverage for LIK is stated to fall notably below 0.95 and not to improve with n; MTM is closer to 0.95 and improves with n (read from Figures 2-3; values not legible).
- Delirium application (Table 5): MTM eta-bar 1.44 (0.25), xi-bar 3.67 (0.30), sigma^2_eta 1.17 (0.49), sigma^2_xi 1.45 (0.35), rho -0.10 (0.20), SE 0.81 (0.04), SP 0.98 (0.01).
- Approximate likelihood: 1.38 (0.23), 3.25 (0.27), 1.06 (0.47), 1.06 (0.27), rho -0.21 (0.18), SE 0.80 (0.04), SP 0.96 (0.01).

## Stated limitations
- Numerical integration is required and failures (boundary correlation, non-positive-definite covariance) occur, mainly for n = 10, logit link and small rho
- Applies only to a perfect reference standard

## Stated future work
- Imperfect reference test with different sensitivities and specificities for index and reference tests

## Claims and support
- Hierarchical MTM likelihood for accuracy parameters equals the bivariate model with exact binomial within-study distribution | argument | Section 2.2, equations (3)-(5)
- Prevalence parameters separate from accuracy parameters and are estimated by P_i/n_i | argument | equations (4)-(5)
- MTM is less biased than the approximate normal likelihood | simulation | Tables 2-3, S1-S4
- MTM has Wald coverage closer to 0.95 | simulation | Figures 2-3, S1-S2
- Approximate and MTM results are close in the delirium example | application | Table 5, Figure 4
- Convergence problems vanish with larger n for both methods | simulation | Section 3.1 text

## Reader notes
- [reader note] The accuracy likelihood (5) is the exact binomial-normal bivariate GLMM (Chu and Cole 2006; Hamza et al. 2008; Arends et al. 2008). The separation of pi_i is just the factorisation of the multinomial into P_i given n_i and TP_i given P_i, so the 'new' model is that GLMM plus the trivial estimate P_i/n_i. The relevant benchmark is the exact binomial GLMM, not only the normal approximation; the simulation does not include it, so the gain is attributed to the tree structure when it comes from dropping the normal approximation.
- [reader note] The prevalence part of (3) is written as pi^P (1-pi)^N without the index i, and the stated standard error se(pi_i) = n_i^3 (P_i^-1 N_i^-1) does not match the binomial standard error sqrt(pi(1-pi)/n_i); it also has the wrong dimension. This is a reporting error in the formulas.
- [reader note] Section 2.2 writes eta_i, xi_i as the binomial probabilities in the likelihood but earlier defines them as logit-transformed values; notation is inconsistent.
- [reader note] Study-specific prevalence is treated as a free fixed nuisance with no link to SE_i, SP_i, so spectrum effects (accuracy depending on disease mix) are ignored and the extra estimate of prevalence is not informative about accuracy; it carries no pooling.
- [reader note] The comparator's bias for eta-bar at n = 10 (-0.622 versus s.e. 0.380) most likely stems from zero cells and the ad hoc handling of them (no continuity correction is stated). Table 4 has several zero false-positive counts, so the application is also sensitive to this unreported choice.
- [reader note] Non-converged replicates were dropped, so bias and coverage are conditional on success. Failure rates are described only in words and are not tabulated, although they differ between methods and are higher for MTM; this can flatter MTM or distort the comparison.
- [reader note] Only 1,000 replicates, so Monte Carlo error of a coverage near 0.95 is about 0.007, and no Monte Carlo standard errors are given. Wald intervals with n = 10 studies are known to under-cover; profile or likelihood-ratio intervals are not tried. The sandwich variance with 10 clusters is also doubtful.
- [reader note] In the application the choice of logit by AIC and the claim of 'slight' difference rest on a point comparison; Table 5 SE and SP are back-transformations (inverse-logit of 1.44 and 3.67 agree with the printed values), but no standard error for differences or test of the larger variance components is given. The comparison with truth is impossible in real data, so the application does not support the simulation claim.
- [reader note] The simulation design draws true positives from a binomial with prevalence and then classification probabilities from the inverse link of the mean, which may not be the random-effects draw the text implies; the generation of eta_i, xi_i with correlation rho is not explicitly described. The code is available on GitHub, which helps reproducibility.
