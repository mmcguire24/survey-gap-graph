---
paper_id: jfec-nbag024
doi: 10.1093/jjfinec/nbag024
title: Bond Risk Premia, Regime Shifts, and the Macroeconomy
authors: ["Constantino Hevia", "Ivan Petrella", "Martin Sola"]
journal: Journal of Financial Econometrics
date: 2026-09-17
source_url: https://repositorio.utdt.edu/server/api/core/bitstreams/e326b857-8e80-43e8-99a7-c48980897c4d/content
source_version: accepted/submitted version dated July 13, 2026 from institutional repository (CC BY-NC-ND); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendices A-D (derivations, preliminary switching regressions, data description, MS-VAR comparison, narrative) are not in the text file", "Online Appendix (general equilibrium microfoundation, approximate solution without the DSY restriction, cross-correlogram comparison) not seen", "All figures are only axis residue; patterns taken from the authors' descriptions", "Exact data source and sample dates are not stated in the main text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does an arbitrage-free term structure model in which regime shifts are priced in the stochastic discount factor, with two independent two-state Markov chains giving four regimes, produce bond risk premia that are state dependent and tied to inflation and real activity, unlike standard affine models?

## Setup and estimand
Monthly observed yield-curve factors (level = 10-year yield, negative slope, curvature) follow a regime-switching VAR where the distribution of X(t+1) depends on the regime at t+1. The SDF carries a term for the regime transition, so risk-neutral transition probabilities equal physical ones times exp(-Gamma). Target: the expected 1-month excess return on an n-period bond over the 3-month yield, E_t[xr], and how it relates to inflation and industrial production; also a counterfactual with Gamma set to zero and other parameters held at baseline values.

## Data
US Treasury yields at maturities 6, 12, 36, 60 and 108 months plus 3-month, 2-year and 10-year yields used to build factors; CPI inflation (year-over-year log change) and industrial production (cyclical component from a 12-lag forecast-error filter); monthly frequency; sample appears to span the mid 1960s to about 2020 judging by figure axes (dates and sources are in an appendix not available). Public series; NBER recession dates used for shading.

## Methods
- Preliminary univariate switching regressions and MS-VAR (appendices) to choose the regime structure.
- Maximum likelihood with Hamilton filter; observed yields measured with independent Gaussian error with diagonal covariance.
- Closed-form log-linear bond prices under the DSY restriction that the risk-neutral feedback matrix is regime invariant; recursions for A and B.
- Likelihood-ratio test of Gamma = 0.
- Auxiliary regressions of realized excess returns on model-implied premia; MSE and MAE ratios.
- Predictive regressions of model-implied premia on macro variables with HAC standard errors; decomposition of the SDF into regime-shift price and factor price components.
- Macro-augmented model with inflation and industrial production as priced factors; rolling correlations and cross-correlograms.

## Assumptions (as stated or clearly required)
- Gaussian shocks and Gaussian measurement error with diagonal covariance
- Level and slope-volatility regimes are independent Markov chains
- Risk-neutral feedback matrix is the same across regimes (DSY assumption); Phi constant across regimes
- Only one element of the risk-neutral drift is identified, others set to zero; structure imposed on Phi^Q
- Factors observed without error; zero lower bound not imposed
- Regime variance tied to slope regimes
- Consistency and asymptotic normality of the MLE taken from the regime-switching literature

## Evaluation design
In-sample comparison of four specifications (baseline, macro-augmented, DSY two-state, DSY four-state) by regressions of realized excess returns on model-implied premia (intercept, slope, R2) and relative forecast-error MSE/MAE. Likelihood-ratio test for unpriced regime shifts. Regressions of model-implied premia on inflation and cyclical industrial production with HAC errors. No standard errors for the auxiliary regressions because the regressors are generated; no out-of-sample exercise reported.

## Key results (with numbers)
- Baseline log-likelihood 31844.26; restricted model without priced shifts 31539; LR statistic 2 (31844- 31539) = 610 against chi2(4), p < 0.001.
- Expected regime discounts in Table 1: 0.1461, 0.0048, 0.1824, 0.0411 for regimes 1-4.
- Physical persistence pS = 0.9740 versus risk-neutral pQ_S = 0.7971 (tranquil slope regime much less persistent under Q).
- Table 3 (baseline, priced shifts): inflation coefficient -0.348 (1% level) at 36m and -1.864 at 120m; industrial production -0.381 at 120m; R2 up to 0.315 at 120m. Single-regime R2 at 120m 0.086; unpriced switching 0.208.
- Table 4: with Gamma = 0, R2 around 0.264 at 120m; priced-shift increment has inflation coefficient -0.970 at 120m.
- Regressing E_t[Gamma] on industrial production and inflation gives 0.081 and -0.094 with R2 of 0.30.
- Table 5: macro variables explain R2 0.115 of the level price of risk, 0.320 of the average level component and 0.474 of the regime-driven slope component.
- Macro-augmented model has the best R2 and lower MSE/MAE than baseline at short and medium maturities; inflation-premium correlation turns negative after 2000 (rolling 6-year correlation).

## Stated limitations
- Standard errors for the auxiliary regressions (12) are not reported because regressors are generated by estimated nonlinear models; a valid bootstrap is said to be heavy.
- Closed form needs the DSY restriction on Phi^Q; general case only approximate (online appendix).
- Zero lower bound not imposed; possible effect after the financial crisis discussed but not tested.
- Regime chains assumed independent for parsimony.

## Stated future work
None stated explicitly.

## Claims and support
- Pricing regime shifts is statistically warranted (LR test rejects Gamma = 0) | simulation / application | Section 3.3.1
- Four regimes separate monetary tightening from recessions better than two-state models | application | Section 3, Appendices B-C (not seen), Section 4.1
- Long-maturity premia are positive in calm periods and low or negative in high-volatility, low-slope regimes | application | Figures 2-4
- Expected excess returns are countercyclical with effects stronger at long maturities, mainly through regime-switching risk | application | Tables 3-5
- Macro-augmented model fits realized returns best | application | Figures 6-7
- Inflation-premium relation turns negative after 2000, consistent with Treasuries hedging | application | Figure 8 (rolling correlations, no test)
- Regime indicators contain information unspanned by level, slope, curvature | application | Appendix B (not seen)

## Reader notes
[reader note] Tables 3-5 regress model-implied premia, which are deterministic functions of observed yield factors and filtered regime probabilities, on inflation and industrial production. Since the factors comove with macro series by construction, R2 up to 0.315 measures how fitted premia correlate with macro variables, not a tested predictive relation for realized returns; the HAC standard errors ignore parameter estimation uncertainty (generated regressor problem, Pagan 1984).
[reader note] The auxiliary regressions (12) have no standard errors, so the ranking of models by intercept, slope and R2 has no stated uncertainty; Diebold-Mariano or a parametric bootstrap would be the standard remedy. Evaluation is in sample, with parameters fit by the same data.
[reader note] The LR test of Gamma = 0 is reported as chi2(4); with latent Markov switching and filtered inference, a parametric bootstrap would check the null distribution. The arithmetic 2 (31844- 31539) = 610 is consistent with the printed log-likelihoods. I verified that the Table 1 expected discount for regime 1 (0.1461) is reproduced from Gamma row 1 and the Kronecker transition probabilities (derived by me).
[reader note] Table 2 shows very imprecise parameters (e.g., a standard error of 3.6931 on a Phi^Q element, and long-run mean standard errors larger than estimates), so identification of the macro-augmented model is weak; the post-2000 sign change rests on rolling 6-year correlations with no confidence band, and highly persistent series produce wide spurious correlation swings.
[reader note] Restriction of Phi^Q to be regime invariant plus normalisation of mu^Q means all regime state dependence of premia comes through intercepts A; the paper acknowledges that cross-state premium differences are common across factors, so claims of factor-specific state dependence need care.
[reader note] Text in Section 4.2 says the unpriced switching model yields higher R2 at short maturities; Table 3 shows this holds at 6m (0.213 vs 0.103) but not at 12m (0.032 vs 0.043).
