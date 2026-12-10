---
paper_id: jrsssa-qnae069
doi: 10.1093/jrsssa/qnae069
title: Embrace the noise: it is ok to ignore measurement error in a covariate, sometimes
authors: ["Hao Dong", "Daniel L. Millimet"]
journal: JRSS A
date: 2025-04
source_url: https://www.econstor.eu/bitstream/10419/282635/1/dp16508.pdf
source_version: IZA Discussion Paper 16508 (October 2023), submitted version / working paper; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-5 and Tables 1-5 are not in the text file (only prose descriptions seen)", "Appendix A figures (A.1-A.15) not seen", "Greek symbols and exponents are garbled in the extraction; the exponent in Assumption 2 and some formulas were reconstructed from context", "Footnote 7 covariate list seen, but proofs in any appendix not seen"]
read_date: 2026-12-10
record_version: 1
---

## Research question
When only a vanishing share of observations carries measurement error in a regressor, is OLS still consistent and more efficient than instrumental variables (IV), so that the usual advice to switch to IV can be wrong?

## Setup and estimand
Linear model y = alpha + beta x* + eps with observed x = x* + eta and a valid scalar instrument z. Measurement error is present for about floor(N^delta) of N units, delta in [0,1] (formally, average E|eta|^s of order N to a power tied to delta-1, s = 1, 2). Target: the slope beta; comparison of OLS and IV, plus a Hausman-type pretest of H0: delta = 1/2 - epsilon.

## Data
Simulated data (1,000 replications per design). Application: NHANES 2017-2018, public use, nationally representative US survey with both self-reported and measured height and weight; full sample aged 16 and older N=5,498; estimation sample aged 25 to 80, N=3,008. Outcome is log monthly family income coded in intervals (midpoint imputation). Access level: public.

## Methods
Asymptotic derivation of OLS and IV distributions under the delta-sparse contamination (Theorems 1 and 2), after Pesaran and Zhou (2018); Hausman statistic and a pretest estimator; Monte Carlo with Gaussian errors; application with family diabetes history as instrument for BMI.

## Assumptions (as stated or clearly required)
- iid (x*, y, z); x* and z exogenous, instrument relevant and valid
- Measurement errors independent across units, with the stated moment-order condition; they need not be classical
- Homoskedastic regression error; bounded conditional means of x* and eps given eta
- For the identical-distribution case of Theorem 2, eta independent of z with constant conditional variance
- Measurement error is exactly absent (or negligible) in the remaining units; relaxed only in simulations
- Hausman test treats OLS as efficient under the null

## Evaluation design
36 designs per delta and N, varying reliability ratio in the contaminated subsample, reliability ratio in the clean subsample, and first-stage F; metrics are median absolute bias and RMSE of OLS, IV and the pretest estimator, plus Hausman rejection rates. Application compares OLS with self-reported BMI, OLS with measured BMI and IV.

## Key results (with numbers)
- Theorem 1: OLS is consistent for 0 <= delta < 1 and asymptotically normal with variance sigma_eps^2 / Var[x*] for delta < 1/2.
- Theorem 2: IV is consistent for delta < 1; for delta < 1/2 its variance is sigma_eps^2 / (Var[x*] rho^2_{z,x*}), so OLS is asymptotically more efficient.
- Simulations: delta values 0.25, 0.45, 0.475, 0.50, 0.525, 0.55, 0.75; N from 500 to 100,000; F about 10, 20, 100. With F about 10, OLS has lower RMSE for all delta, reliability ratios and sample sizes considered. With F about 20, OLS has lower RMSE when delta <= 0.5 at every sample size and reliability ratio.
- With F about 100, OLS wins on RMSE at N = 100,000 in all but some cases, and with N=1,000 in all but five of 12 cases.
- Pretest estimator offers little advantage over OLS.
- Hausman test: rejection rates roughly 4% under the null with strong instrument; roughly 2% and 1% as F falls to about 20 and 10; with delta=0.75, power 99.6% at N=500 and 67.8% at N=100,000 (strong instrument, severe error).
- NHANES: splitting at floor(N^0.5), reliability ratio is 0.95 vs 0.37 in the full sample and 0.95 vs 0.51 in the estimation sample; correlation of error with measured BMI is -0.32 in the estimation sample. Pooled first-stage F is 76.8; subsample F ranges from 1.2 to 58.1. OLS with self-reported and measured BMI virtually identical; IV mostly insignificant with standard errors roughly 3 to 18 times larger; Hausman p-values approximately one.

## Stated limitations
- Asymptotic results rest on an idealized sequence where the number of mismeasured units grows slower than N; real data have one finite sample
- Under weak-instrument asymptotics IV behaviour may differ from Theorem 2
- Pretest estimator has harder standard errors
- Scalar x and z only (said to add no insight)

## Stated future work
Not stated beyond urging a more nuanced treatment of misspecification.

## Claims and support
OLS consistent for delta < 1 | proof | Theorem 1
OLS asymptotically normal and more efficient than IV for delta < 0.5 | proof | Theorems 1 and 2, Section 3.3
OLS beats IV in RMSE even when F is about 20 and N is 500 | simulation | Figures 2 and A.2
Hausman test has roughly correct size with large N and strong instrument | simulation | Tables 1-3
OLS with self-reported BMI is preferable to IV for family income | application | Tables 4-5, NHANES 2017-2018
Nonclassical error (negative correlation with measured BMI) reduces finite-sample OLS bias | argument | equation 5.1 and sample moments

## Reader notes
[reader note] The delta device is a triangular-array assumption: delta is not estimable from one dataset, so 'delta about 0.5' in NHANES is read off an arbitrary split at the N^0.5 smallest absolute errors, not a tested model; in the NHANES split the error-free group is not error-free (reliability 0.95).
[reader note] With just-identified IV the estimator has no finite moments in finite samples (Kinal 1980), so RMSE of IV in the simulations is a Monte Carlo artefact driven by tails; median absolute bias is the more defensible metric, and the paper reports it separately.
[reader note] At delta < 1/2 both estimators are asymptotically unbiased at the root-N scale, so the efficiency ranking is simply the standard Hausman result that OLS is efficient when exogeneity holds; the contribution is the rate condition, not a new efficiency phenomenon. At delta = 1/2 the bias is of the same order as the standard error, so the limiting law is not centered at beta, and the Hausman null H0: delta = 1/2 - epsilon sits right on this boundary.
[reader note] Failure of the Hausman test to reject is read as support for delta < 1/2, but non-rejection with low power (the paper's own Tables show low power except with strong instrument and severe error) is not evidence of equivalence; an equivalence or sensitivity framing would be needed.
[reader note] NHANES is a complex multistage sample, but the text does not say whether OLS/IV standard errors account for strata, clusters and weights; the Hausman variance difference may not be positive under design-based variances. Also, income is interval-coded with midpoint imputation, adding a second measurement error in y that is ignored.
[reader note] The Hausman statistic as written subtracts variances, which can be negative in finite samples; the paper does not report how often.
[reader note] The instrument (family diabetes history) plausibly violates exclusion through health and income pathways, and IV with F of 1.2 in some subsamples is outside the paper's regime; the comparison there is uninformative.
[reader note] The in-text statement that OLS has lower RMSE for all reliability ratios at F about 20 and delta <= 0.5 is stated for the grid only; no Monte Carlo standard errors for RMSE differences are reported (1,000 replications).
