---
paper_id: obes-obes-70145
doi: 10.1111/obes.70145
title: Forecast Accuracy and Efficiency at the Bank of England
authors: ["Derrick Kanngiesser", "Tim Willems"]
journal: Oxford Bulletin of Economics and Statistics
date: 2026-11-17
source_url: https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2024/forecast-accuracy-and-efficiency-at-boe-how-errors-leveraged-to-do-better.pdf
source_version: Bank of England Staff Working Paper No. 1,078 (February 2025 update), submitted version; published journal version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures are only partly legible: Figures 4, 5, 8, 9, 10 are plots whose estimates and confidence bands are not in the text", "appendices (full-sample results, energy and exchange-rate controls, Table A.1) not in the text file", "Figures 6 and 7 tables extracted as number lists whose row-to-horizon mapping is inferred"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Are Bank of England MPC forecasts since 2011 unbiased, accurate relative to simple benchmarks, and efficient in the sense that their errors cannot be predicted from the MPC's own forecasts of other variables? Can the pattern of errors reveal mis-calibrated economic relationships (pass-through, Phillips curve slope, policy multiplier) in the forecasting process?

## Setup and estimand
Forecast error FE = forecast minus outturn at horizon h, with outturns taken from the data vintage 12 quarters later. Estimands: mean and median forecast error (bias), RMSE and root median squared error (accuracy), and a Wald ratio omega = beta/delta, from regressing the inflation forecast error on a forecast of another variable (Blanchard-Leigh) and a Mincer-Zarnowitz regression of the outturn on that forecast. A further regression of market-curve minus constant-rate forecasts on the corresponding rate gap recovers the policy-rate multiplier embedded in the forecast.

## Data
Quarterly MPC modal forecasts for CPI inflation, real wage growth, real GDP growth (annual rates) and the unemployment rate, 1997:Q3 to 2024:Q4, with outturns and conditioning paths for Bank Rate, 3-year gilt yields and energy prices. Main sample from 2011:Q4. Horizons up to 12 quarters. Public sources (Bank of England publications, Bloomberg for yields); some series shared by colleagues. Access level: public/published, with Bloomberg data proprietary.

## Methods
- Descriptive error statistics scaled by pre-pandemic standard deviation of outturns
- Benchmarks: random walk and recursive AR(p), p chosen from 1 to 4 by AIC
- Robust regression for equation 4.1; Mincer-Zarnowitz OLS for 4.2; delta-method standard errors for the Wald ratio
- Controls for exchange rate and energy contribution added in equation 4.3
- Regression of market-curve minus constant-rate forecast gaps on rate gaps (equation 5.1)

## Assumptions (as stated or clearly required)
- Outturns at 12 quarters after the fact are a fair truth, with later data revisions or methodology changes ignored
- A conventional evaluation assumes no deliberate errors from conditioning paths, forecast-as-policy-signal or reluctance to publish inflation away from target
- The 2-quarter-ahead forecast of the regressor is in the forecaster's information set and is exogenous to the error
- Forecasts of x are informative (not a weak instrument)
- Elasticities in the forecast were set independently of the conditioning paths

## Evaluation design
Real-time forecast error analysis of one institution over time; no simulation. Benchmarks are mechanical forecasts. Efficiency is checked by horizon-specific regressions at h = 2, 4, 8 and 12 with 90% confidence bands.

## Key results (with numbers)
- Median inflation forecast error is close to zero at all horizons; unemployment and real GDP growth are over-predicted, though the 16th to 84th percentile band contains zero
- Mean-median gap in inflation and GDP errors reflects outliers such as the Covid period
- Inflation is the least accurate variable by root median squared error since 2011
- Accuracy ratio of random walk and AR(p) to MPC (RMedSE) for inflation is above one at every printed horizon, for example 2.72 and 3.69 at the first row of Figure 7a; AR(p) ratios below one for real wage growth at h = 8, 12 (0.92, 0.76) and real GDP growth at h = 4, 12 (0.98, 0.79)
- Wald ratios: forecast real wage growth is followed by higher-than-forecast inflation at 2- and 3-year horizons (pass-through too low); higher forecast unemployment is followed by lower-than-forecast inflation (Phillips curve too flat); forecast GDP growth gives inflation surprises up to 2 years and lower inflation at 3 years
- Rising 3-year yield forecasts are followed by stronger disinflation at all horizons than forecast, smaller unemployment rises at 3 years, which is read as an expectations channel
- Constant-rate comparison shows conventional policy transmission in the forecast, peaking at the end of the 3-year horizon

## Stated limitations
- Conditional forecast, possible deliberate errors from conditioning paths, policy signalling and reluctance to deviate from target
- Forecast is a process combining models and judgement, so structural drivers of errors cannot be identified
- Multiplier in the forecast may have varied over time
- Results on pass-through may depend on the post-2011 sample; full-sample results differ for unemployment

## Stated future work
Findings are to guide future model development at the Bank of England.

## Claims and support
- MPC inflation forecasts are unbiased | application | Section 3, Figure 4
- Inflation forecasts are less accurate than other variables but better than simple benchmarks | application | Figures 5 to 7
- Forecasts underestimate pass-through of real wages to inflation and Phillips curve is too flat | application | Figure 8
- Policy transmission via inflation expectations may be underweighted | argument | Figure 9 and footnote 19
- Forecast-implied Bank Rate multiplier is conventional and in line with empirical estimates | citation | Figure 10, Cesa-Bianchi et al. and Braun et al.
- Results are not driven by omitted energy or exchange-rate variables | application | Appendix figures C.7 and C.8

## Reader notes
- [reader note] Introduction and conclusion say real wage growth is over-predicted, but Section 3 says the median real wage growth error is close to zero at all horizons. Reporting inconsistency.
- [reader note] Unbiasedness of inflation is concluded from plots of median errors with percentile bands, with no formal test and no HAC variance for overlapping horizons. Absence of bias is not shown by a band containing zero.
- [reader note] Errors at horizon h overlap across consecutive quarterly forecasts and share shocks (Covid, energy). Delta-method standard errors with a sample of roughly 50 quarters and a few regime-defining episodes are probably too small; 90% bands should be checked with HAC or bootstrap methods, and the Wald ratio is a ratio estimator with weak-instrument-type behaviour when delta is small (Stock-Yogo, Fieller intervals).
- [reader note] Robust regression downweights Covid and Ukraine errors, exactly where the large inflation surprises occurred, so the efficiency conclusions are about typical periods and the choice of weighting function is untested.
- [reader note] No multiplicity control across four regressors, four horizons and several variables; reading signs at chosen horizons invites data-snooping. Under the 90% level a few significant coefficients are expected by chance.
- [reader note] Regressing FE on the forecast of x with Mincer-Zarnowitz scaling is an IV-type argument with forecasts as instrument; exogeneity requires the forecast of x to affect the error only through x, which fails if forecasts of x and inflation share a model-driven error (the omitted-variable concern is only tested for two controls).
- [reader note] Outturns use the 12-quarter vintage, and the last 12 quarters use latest vintage, mixing truth definitions inside the sample; also the post-2011 sample ends in 2024:Q1 for regressions but 2024:Q4 for descriptive statistics.
- [reader note] Accuracy comparisons between MPC and benchmarks have no Diebold-Mariano or Clark-West test; ratios of RMedSE are point values only, and the benchmarks are not conditional on the same information (e.g. nested-model issue).
- [reader note] The abstract's Phillips curve interpretation is confounded with an alternative explanation the authors note: too high a natural rate u*. The two are not separable with this design.
