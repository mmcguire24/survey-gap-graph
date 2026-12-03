---
paper_id: jrsssa-qnae083
doi: 10.1093/jrsssa/qnae083
title: A general framework for regression with mismatched data based on mixture modelling
authors: ["Martin Slawski", "Brady T. West", "Priyanjali Bukke", "Zhenbang Wang", "Guoqing Diao", "Emanuel Ben-David"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2306.00909
source_version: arXiv preprint v1 (submitted version, 2 June 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 to 4 (only captions and extracted axis text seen)", "Appendix with explicit sandwich-variance expressions is referred to but absent from the text file", "Table 1 has a garbled cell in the 0.15 row (mis-ind slope, relative bias printed as '1.2 1 e-3')", "Table 3 and Table 5 layouts partly flattened by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How can an analyst who receives only a linked file (secondary analysis, no access to the source files or the linkage process) fit regression and related models validly when some linked pairs are mismatches?

## Setup and estimand
Two files are linked into pairs (x_i, y_i) with an optional covariate z_i carrying information on link quality. A latent indicator m_i marks a mismatch. Target: the parameter theta of the x-y relationship among correct matches (regression coefficients, covariance, cell probabilities), plus the mismatch-rate model parameter gamma as a by-product. Missed matches are assumed ignorable.

## Data
Simulated data: Poisson GLM (n = 1,000, x uniformly spaced between 1 and 5, 10k replications), logistic GLM with binary d and continuous x (10k replications), and a noisy sine curve with 20% shuffled pairs (n = 1,000). Real data: (i) Life-M birth and death certificate linkage, n of about 155k, cohorts 1883 to 1906, a subset of hand-linked records, open access; (ii) Health and Retirement Study 2018 linked to Medicare claims, 8,665 consenting respondents, 59 likely mismatches plus a simple random sample of 300 non-mismatches, restricted access (data supplied by a colleague); (iii) Washington State nurse credential data 2009 to 2021, restrictively linked about 61k and generously linked about 78k records, public.

## Methods
Two-component mixture for each pair: correct match follows the joint model phi(x, y; theta); mismatch has x and y independent. Mismatch probability follows a known-form function h(z; gamma), usually logistic. Per-record likelihoods are multiplied into a composite (pseudo-) likelihood and maximised by EM: the E-step gives closed-form posterior match probabilities, the M-step is a weighted fit of the usual model (weighted GLM, weighted Cox partial likelihood with Breslow estimator, weighted covariance, weighted Poisson log-linear for tables) plus a binary regression for gamma. Standard errors come from a sandwich formula for composite likelihood. Marginal densities of x and y are plugged in (kernel density, empirical frequencies, Nelson-Aalen) or updated. Extras: a linear constraint on the average linear predictor to encode a known mismatch rate; a split likelihood ratio test of zero mismatch; a Bayesian version with Gibbs sampling for penalised cubic splines.

## Assumptions (as stated or clearly required)
- A1: the pairs (m_i, z_i) are independent of the x_i and y_i values, so linkage does not depend on the analysis variables
- A2: correct pairs follow the model phi(.; theta); mismatched pairs have y independent of x given z (IND)
- A3: P(m_i = 0 | z_i) = h(z_i; gamma) with a known function form
- Missed matches are ignorable (MAR in regression, MCAR in unsupervised settings); each y has exactly one match in the larger file
- Marginal densities of x and y are known or consistently estimated; mismatch errors do not affect them
- Regularity conditions for composite-likelihood asymptotic normality (not checked in the paper)
- For contingency tables gamma is not estimable and must be fixed

## Evaluation design
Monte Carlo study with 10k replications per setting; mismatch settings Constant, Blockwise, Logistic, and three departures (Mis-y misspecified mean, Mis-m mismatch depends on x so A1 fails, Mis-ind dependence among x in blocks so IND fails); metrics relative bias (RB), standard deviation (SD) and 95% confidence-interval coverage (CG), each compared with the naive GLM. Three applications with benchmark or plausibility checks.

## Key results (with numbers)
- Poisson GLM, constant mismatch: naive relative bias in the intercept is 2.4 at 0.05 mismatch and 8.9 at 0.3, with naive coverage of .06 and 0; the adjusted estimator has relative bias of order 1e-4 and coverage .95 throughout.
- Poisson GLM, estimate of gamma: slight undercoverage only in the Blockwise setting (.91, .90, .94 for blocks 2 to 4) and under Mis-ind (.87 at 0.3 mismatch).
- Mis-y: Kullback-Leibler divergence with adjustment ranges between 6.0 and 7.8, whereas naive is 1.9 at no mismatch, 208 at 0.05 and almost 3.3k at 0.3; mismatch rate overestimated by about 10%.
- Logistic GLM: for mismatch rates of 5% or less the naive fit has comparable bias and smaller SD; adjusted SD rises by factors up to 2.5 at 30% mismatch and coverage is .96 to .99 (conservative), while naive coverage falls to .07 for beta2 at 0.3; gamma estimate has relative bias .28 and SD .90 at the highest rate.
- Spline illustration: alpha posterior mean .1966 (true 0.2) with interval [.155, .235]; error variance estimate .0630 (true value 0.0625).
- Life-M: naive intercept 58.5 (0.2), adjusted 58.6 (0.1) and 58.7 (0.2); sigma 21.2 (0.04) naive versus 20.7 (0.06) and 20.4 (0.06) adjusted; hand-linked only 57.7 (1.26).
- HRS-Medicare table (Table 4): Kappa naive 0.6130, adjusted 0.6625, exact 0.6569; association naive 125.12, adjusted 147.06, exact 146.80; MRAE naive 0.1685, adjusted 0.1334.
- Nurse data: estimated mismatch rate plateaus at 7.2% for the generously linked file (anticipated range 3.7% to 8.1%) and 4.7% for the restrictively linked file (anticipated range 0.4% to 1.0%).

## Stated limitations
- Assumptions A1 and IND may fail in practice (blocking induces correlation); sensitivity not studied systematically
- Only two files and only false matches are handled, not missed matches
- Contingency-table analysis needs a fixed mismatch rate because gamma is not identified from the data
- Binary or weakly informative responses make mismatch adjustment and estimation of the mismatch rate hard
- Frequentist test of zero mismatch depends on the particular sample split

## Stated future work
- Sensitivity of the approach to violations of the main assumptions
- Linkage of more than two files
- Joint handling of mismatches and missed matches
- Link to post-randomisation disclosure control
- Linear mixed models and M-estimation

## Claims and support
- Framework covers linear, GLM, Cox, covariance and table analyses by weighted refits | argument | Sections 4.1 to 4.4 (derivations, no proofs of consistency)
- Composite-likelihood estimators are root-n consistent and asymptotically normal with sandwich covariance | citation | Section 3.2, relies on Lindsay (1988) and Varin et al. (2011), regularity conditions not verified
- Adjusted estimates are unbiased with nominal coverage in the Poisson model even under mild misspecification | simulation | Table 1
- Adjustment for binary responses gains little and loses efficiency | simulation | Table 2
- Split likelihood ratio test controls type I error for zero mismatch | citation | Section 5.2 (Wasserman et al. 2020); not evaluated by simulation
- Adjustment recovers benchmark agreement measures in HRS-Medicare data | application | Table 4 (one sample of 300 plus 59, single draw)
- Adjusted spline curves match across restrictive and generous linkages | application | Figure 4 and Table 5

## Reader notes
- [reader note] Identification is never proved. In the regression case the mixture is identified only if the conditional law of y given x differs from the marginal of y; for binary y or weak signal the paper's own Table 2 shows large SD of the gamma estimate, consistent with weak identification. For tables the paper shows that gamma is not identified, so results for Table 4 rest on an externally fixed rate of 0.164 (59/359, which is constructed by the authors, not an observed rate).
- [reader note] Table 4 compares one subsample of 300 exact matches plus the 59 likely mismatches. There is no replication and no variance, so the improvement in kappa (0.6130 to 0.6625 versus exact 0.6569) cannot be separated from sampling noise; the adjusted value also overshoots the benchmark. The 59 cases are 'likely' mismatches, not verified mismatches.
- [reader note] A1 (linkage independent of x and y) is the critical assumption and is implausible after blocking on, for example, year of birth, as in the nurse application. Mis-m is the only simulation breaking A1 and it breaks it jointly with misspecifying h, so the effect of A1 alone is not isolated. Coverage under Mis-ind for gamma falls to .87, so the text statement that coverage is maintained should be read as applying to regression parameters only.
- [reader note] In Life-M the hand-linked records are fixed as correct (m_i = 0) and the mismatch rate is constrained to an expert value, which makes the adjusted fit partly prior-driven. The estimated coefficient on first-name commonness has the unexpected sign, as the authors note, suggesting z is a poor proxy and that A3 may be misspecified.
- [reader note] Nurse application: the reported 'plateau' of the mismatch rate (Table 5) is chosen by eye over a grid of fixed sigma ratios and then compared with ranges derived from the same data (negative and very long durations), so the agreement is partly circular. In Table 5 the generous-file value at ratio 1 is printed as .96 with interval [.961, .965], which is inconsistent with the other columns (probably a typo or a boundary solution) and the restrictive-file interval at ratio 1 [.017, .144] is far wider than elsewhere; these reporting problems are not discussed. Data with negative durations were dropped before analysis, which itself violates the assumption that mismatch is independent of y.
- [reader note] The split likelihood ratio test (Wasserman, Ramdas and Balakrishnan 2020) gives valid type I error but is typically low-powered; no power study is given, and with a composite (not true) likelihood the e-value validity argument does not strictly apply because the pseudo-likelihood is not a joint density.
- [reader note] Sandwich variance for composite likelihood requires dependence among m_i to be handled; the paper notes the m_i are not independent (e.g. swaps), yet the sandwich meat is estimated as if the per-record scores were independent. Under the permutation mismatch mechanism of the simulations this is a mild issue at n = 1,000 but a cluster or permutation-adjusted variance (cf. Lahiri and Larsen 2005 for the related regression bias) is not examined.
- [reader note] Kernel density estimation with rectangular kernel and a bandwidth fixed to 100 for all Poisson simulations is a tuning choice with no sensitivity analysis, although f_y enters the E-step directly.
- [reader note] Survey link: the HRS linkage uses sampled respondents but design weights and clustering are ignored, so the framework assumes i.i.d. observations (A.independent_units). This matters for survey data analysis with complex designs.
