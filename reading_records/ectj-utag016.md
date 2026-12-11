---
paper_id: ectj-utag016
doi: 10.1093/ectj/utag016
title: Closed-form estimation and inference for panels with attrition and refreshment samples
authors: ["Grigory Franguridi", "Lidia Kosenkova"]
journal: The Econometrics Journal
date: 2026-09-16
source_url: https://arxiv.org/pdf/2410.11263
source_version: arXiv preprint (submitted version v4, 14 May 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["appendices A to D (proofs, link-function sensitivity) not in the text file", "no figures or equations beyond the extracted text; some displayed formulas garbled by extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a panel with second-wave attrition and a refreshment sample be corrected by an estimator with an explicit formula in empirical CDFs, with no tuning parameters and no first-step optimization, under a new separability assumption on the attrition process?

## Setup and estimand
Two waves; Z_it stacks covariates and outcomes. Wave 1 is fully observed (n1 units, no initial nonresponse); n2 units stay in wave 2; a refreshment sample of size nr is drawn from the unconditional distribution of Z_2. Target: theta defined by moment conditions E_F m(Z1,Z2;theta)=0 (or any Hadamard-differentiable functional of the joint CDF F). Examples: two-way fixed effects regression, difference-in-differences with treatment observed only for stayers, quantile treatment effects on the treated.

## Data
- Simulation 1: discrete Markov DGP, Z1 uniform on {1,...,m} with m in {5,10,20}, 30% attrition, logit link, 5000 replications (synthetic).
- Simulation 2: Gaussian copula DGP with correlation nu in {0.2,0.5,0.8}, about 70% attrition, 500 replications (synthetic).
- Application: Understanding America Study (UAS) household panel, wave 14 (2018) and wave 15 (2020): 8145 households respond in wave 1, 6432 also in wave 2, 3983 households sampled in wave 2 but not in wave 1 serve as refreshment sample. Income is the inverse hyperbolic sine of household income. Public use file.

## Methods
- Assumption 1: P(W=1 | Z1<=z1, Z2<=z2) = G(k1(z1)+k2(z2)) with G known, differentiable, strictly increasing; the link is on the cumulative (not pointwise) selection probability.
- Theorem 1: F = Phi(p, F1, F2, F1^w, F2^w, F^w), a closed-form map of the stayer joint CDF, the two marginal CDFs, the stayer marginal CDFs and p=P(W=1), obtained by evaluating the identity at z=infinity and normalizing k2(infinity)=0.
- Estimator: plug in empirical CDFs, obtain jump sizes of F-hat by finite differences (may be negative in finite samples), solve the sample moment conditions on the finite support. Nonparametric bootstrap for inference via the delta method and Donsker.

## Assumptions (as stated or clearly required)
- Assumption 1 (separable cumulative selection with known link G)
- Refreshment sample is a random draw from the wave-2 population distribution; no initial nonresponse
- Compact parameter space, unique solution (Assumption 2); bounded support (Assumption 3); Lipschitz moments (4) or bounded-variation moments (5); nonsingular Jacobian (6)
- Simple random sampling of units: no weights, clustering or stratification are modeled
- Two periods only; number of moments equals number of parameters

## Evaluation design
Monte Carlo with a discrete and a continuous DGP, comparing the proposed estimator with a naive estimator that uses only the balanced panel; bias, RMSE and MAE as shares of the true value; bootstrap interval coverage at 99%, 95% and 90%. Application to a quadratic age-income regression with unit and time effects, with bootstrap standard errors.

## Key results (with numbers)
- Theorem 1 gives identification of F in closed form; Theorems 2 and 3 give consistency, root-n asymptotic normality and bootstrap validity (proofs in appendices A to C, not in the text read).
- Table 1, discrete DGP, m=5, n1=nr=1000: bias -0.004 (naive -0.208), rmse 0.229 (naive 0.279); at n1=nr=10,000 bias -0.001, rmse 0.071 (naive 0.213).
- Table 1, m=10, n1=nr=1000: rmse 0.494 versus naive 0.428; m=20, n1=nr=1000: rmse 0.881 versus naive 0.836; at n1=nr=10,000 and m=20: 0.271 versus 0.264.
- Table 1 coverage at nominal 95%: 0.953, 0.964, 0.981 for m=5,10,20 at n=1000; 0.953, 0.957, 0.949 at n=10,000.
- Table 2, continuous DGP, nu=0.2, n=1000: rmse 0.009 (naive 0.014); coverage 0.984, 0.942, 0.878 at 99%, 95%, 90%.
- Application, Table 3: theta1 estimate 0.347 (st.err. 0.209) and theta2 -0.003 (0.002) versus naive 0.165 (0.099) and 0.000 (0.001). Neither is significant at 5%. The paper reports an average increase of $24,824 in annual household income per additional year of age at the 2018 average income of $60,465.

## Stated limitations
Slightly nonstandard quasi-separability assumption; choice of link not studied formally (a sensitivity check is referred to Section D, not in the text read); extension to more than two periods, general missingness patterns, high-dimensional covariates, initial nonresponse, behaviour under misspecification, semiparametric efficiency bound and optimal estimators all left open.

## Stated future work
- Multiple periods and more general missingness
- High-dimensional covariates and initial nonresponse
- Misspecification analysis, efficiency bound, optimal estimators

## Claims and support
- Assumption 1 neither implies nor is implied by the Hirano et al. (2001) additive nonignorability assumption | proof (counterexamples) | Example 4
- F is identified in closed form under Assumption 1 | proof | Theorem 1
- Estimator is consistent, root-n normal and bootstrap-valid | proof | Theorems 2 and 3 and Lemmas 1 and 2 (appendices not read)
- Estimator performs well and intervals have close to nominal coverage | simulation | Tables 1 and 2
- Refreshment-corrected age-income estimates differ from naive ones | application | Table 3
- No tuning parameters and immunity to the curse of dimensionality | argument | Section 3

## Reader notes
- [reader note] Table 1 does not support unqualified good performance: at n1=nr=1000 with m=10 and m=20 the proposed estimator has larger RMSE and MAE than the naive one, i.e. variance inflation outweighs bias removal in sparse cells. Bias reduction only pays off at the larger sample size.
- [reader note] Coverage at 90% and 95% in Table 1 is above nominal for m=20 (0.950 and 0.981 at n=1000), and in Table 2 below nominal at n=1000 (0.878 at 90%); the text says only 'close to nominal'. With 500 replications in Table 2 the Monte Carlo standard error of a coverage near 0.95 is about 0.01 (derived by reader).
- [reader note] In the application, with two waves two years apart, age_i2 = age_i1 + constant, so the linear age term is collinear with the time effect in the two-way fixed effects regression; only the quadratic term varies across units in first differences. The interpretation of theta1 and the reported dollar effect, which adds theta1 and theta2, therefore needs care and the dollar figure ignores the squared-age nonlinearity.
- [reader note] The refreshment sample in the UAS application consists of households sampled in wave 15 but not in wave 14. Whether these are a random draw from the wave-2 population, and whether UAS design weights are used, is not stated; the key identity requires the first.
- [reader note] Assumption 1 places the link on the cumulative selection probability P(W=1|Z1<=z1,Z2<=z2), which is hard to interpret behaviourally; Example 4 shows it can hold when pointwise additive nonignorability fails and vice versa. Identification appears to be just-identified, so it is unclear whether it has any testable implication beyond nonnegativity of the estimated jump sizes.
- [reader note] Nothing in the framework uses survey weights, strata or clusters. The empirical CDFs are unweighted, so the delta-method/bootstrap argument is for i.i.d. sampling; for the UAS this ignores a probability panel with weights. Rao-Wu rescaling bootstrap (Rao and Wu 1988) is the natural survey-side analogue.
- [reader note] Since F-hat is not a proper CDF in finite samples (negative jumps), moment estimates for nonlinear m can be unstable; the paper notes rearrangement (Chernozhukov et al. 2009) does not repair this. Method is closely related to inverse-probability reweighting under refreshment samples (Hirano et al. 2001; Bhattacharya 2008), and to calibration to known margins (raking, Deville and Sarndal 1992) since the marginals F1 and F2 act as benchmarks.
- [reader note] Method has a plausible survey use: attrition adjustment in probability panels with refreshment cohorts (UAS, MEPS, CPS rotation), which the paper itself motivates.
