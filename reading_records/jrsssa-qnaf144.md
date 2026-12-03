---
paper_id: jrsssa-qnaf144
doi: 10.1093/jrsssa/qnaf144
title: Forecasting high-dimensional functional time series with dual-factor structures
authors: ["Chen Tang", "Han Lin Shang", "Yanrong Yang", "Yang Yang"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2109.04146
source_version: arXiv preprint (v2, 10 May 2024, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-5 not readable as text (Figure 5 interval-score box plots carry the only interval-forecast evidence, so no interval numbers could be checked)", "Table 1 and Table 2 appear truncated in extraction (only T = 40 rows seen, h up to 5 in Table 2)", "equations partly garbled by extraction but reconstructable", "no supplementary material or code seen"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can high-dimensional functional time series (many populations, each a sequence of curves such as age-specific mortality) be forecast better by splitting them into population-specific back-loading functions, common front-loading functions and a small matrix-valued time series?

## Setup and estimand
N functional time series observed for T periods, each curve in L2 of an interval. After centering, the curve of population i at time t is a product of r common front-loading functions, an r by k factor matrix F_t, and k population-specific back-loading functions, plus white noise. The target is the h-step-ahead curve of each population, so the estimand is a forecast of future curves, with point-wise prediction intervals.

## Data
Simulated functional panels (VAR(1) factors, sine and cosine loadings, Gaussian noise with variance 0.5 squared, 101 grid points). Empirical: Japan Mortality Database, age-specific mortality rates of 47 prefectures by sex, 1975 to 2021 (text elsewhere says 1975 to 2022), smoothed by weighted penalized regression splines, ages above 98 aggregated, 99 grid points. Public.

## Methods
- Step 1: per-population dynamic FPCA, with eigenfunctions of a flat-top kernel long-run covariance (Rice-Shang adaptive bandwidth) as back-loadings; number of components per population chosen by 90 percent cumulative variance, k set to the maximum over populations.
- Step 2: at each t, a penalized functional concurrent regression of all N curves on the back-loadings gives k common functional factors.
- Step 3: an eigendecomposition of a nonnegative operator built from lagged auto-cross-covariances of these factors (extending Wang et al. 2019 and Bathia et al. 2010) gives front-loadings; projection gives F_t.
- Forecast: a VAR (order by information criterion) on the estimated F_t; point-wise bootstrap prediction intervals resampling in-sample forecast errors (Shang 2018).
- Shown to nest five existing models (Di et al. 2009 multilevel FPCA, multivariate FPCA, Tavakoli et al. 2023, Gao et al. 2019, Wang et al. 2019) by choosing constant or function-valued loadings.

## Assumptions (as stated or clearly required)
- Curves follow the product factor structure with white-noise idiosyncratic errors that are serially uncorrelated
- Temporal dynamics of the factor matrix are captured by a low-order VAR
- Back-loadings are stable over the sample and over the forecast window
- Number of components chosen by a 90 percent variance rule is adequate
- Residuals from in-sample forecasts are exchangeable for the bootstrap

## Evaluation design
Simulation: 100 replications, T = 20 and 40 with N equal to T/2, T and 2T, in-sample RMSE and share of correctly estimated factor numbers, and expanding-window RMSFE against the univariate functional forecast of Hyndman and Ullah (2007). Empirical: expanding window starting with 38 years (1975 to 2012), horizons 1 to 10 (one forecast at h = 10), compared with HDFTS, HDFFM, TSHDFTS, MFM, CPD and Tucker by average RMSFE, interval score at alpha 0.2, and computation time; then life annuity present values (age 65 retirement, termination at 90, 2 percent interest) for 2013 to 2022.

## Key results (with numbers)
- Simulation Table 1 (T = 40): N = 20, 40, 80 give RMSE 1.12, 0.99, 1.07; share with r = 2 or 3 correct 0.66, 0.73, 0.82; share with k = 2 correct 0.93, 0.96, 0.98.
- Simulation Table 2 (T = 40), RMSFE at h = 1: N = 20 UFTS 2.189 vs FDFM 1.381; N = 40 2.647 vs 1.478; N = 80 2.758 vs 1.555.
- Japan point forecasts, mean over horizons (Table 4), female: FDFM 0.710, TSHDFTS 0.828, HDFTS 2.336, HDFFM 2.543, MFM 1.512, CPD 0.773, Tucker 0.776.
- Japan point forecasts, male mean: FDFM 1.138, TSHDFTS 2.551, HDFTS 2.270, HDFFM 2.508, MFM 2.915, CPD 2.805, Tucker 2.843.
- Female h = 7: FDFM 0.815 against TSHDFTS 0.797; h = 8: FDFM 0.817 against Tucker 0.809, so FDFM is not best at every horizon.
- Interval scores are shown only as box plots (Figure 5); the text says HDFTS is better for female mortality and FDFM is about the same as HDFTS.
- Computation time in seconds: FDFM 187.12, HDFTS 68.95, MFM 95.94, CPD 0.20, Tucker 0.39, HDFFM 108.14.
- Annuity, females aged 75 in 2000: TRUE 10.042, FDFM 10.053, HDFTS 9.933, HDFFM 9.890, MFM 9.990, CPD 10.067, Tucker 10.058.
- Stated pricing error for FDFM 0.011 per dollar against 0.016 to 0.152 for competitors; the illustrative saving is given as 2.5 million in the formula but as 26 million in the sentence.

## Stated limitations
- Concurrent regression at each t ignores temporal dependence of the functional observations
- Computation is 50 to 90 percent slower than other functional approaches
- TSHDFTS omitted from the timing comparison because its cross-validation is costly

## Stated future work
- Replace the concurrent regression by the functional time series regression of Pham and Panaretos (2018)

## Claims and support
Dual-factor model nests several existing functional and matrix factor models | proof | Section 3.3.3, by setting loadings to constants
Model recovers heterogeneous and common features in finite samples | simulation | Tables 1 and 2
Proposed model gives smallest point forecast error among competitors for Japanese prefectures | application | Table 4
Proposed model gives more accurate interval forecasts | application | Figure 5, text only; contradicted for females by the text itself
Improved forecasts translate into savings for annuity providers | application | Table 6 and worked example
Method handles N greater than T | simulation | Table 1; no asymptotic theory given

## Reader notes
[reader note] No identification result. The product phi(u) F_t Lambda(u)' is invariant to invertible transformations of the factors (as in Bai and Ng 2002 and Wang et al. 2019); the paper does not state the normalisation, and with functional loadings that multiply pointwise in u the rotation class is not the usual one.
[reader note] No consistency or rate theory for the three-stage estimator, and none for the N greater than T claim; the simulation covers T = 40 and N up to 80 only, and the share of correct r is 0.66 at N = 20.
[reader note] Reporting inconsistencies: data period 1975 to 2021 in Section 7 versus 1975 to 2022 elsewhere; 101 grid points in the RMSFE formulae versus 99 stated for the mortality curves; the saving is printed as 26 million while the shown formula gives 2.5 million; the text says T is less than N in the empirical study yet the sample has more years than prefectures; Table 4 contains the entry 2.7663; Table 4 caption says RMSE while text says RMSFE.
[reader note] The claim that FDFM has the smallest RMSFE is not true at every horizon (female h = 7 and 8), and rests on 10 rolling origins with strong overlap (one origin at h = 10); no Diebold-Mariano or model confidence set test, no multiplicity control over seven methods, two sexes and ten horizons.
[reader note] Interval claim is unsupported: no coverage rates are reported, only interval scores in a figure, and the point-wise bootstrap ignores estimation error of the loadings and of the VAR, so under-coverage is likely.
[reader note] The annuity example uses a single mortality-based present value and does not account for forecast uncertainty or longevity-risk loading; the 'savings' is a difference of pricing errors, not a reserve.
[reader note] Number of factors by a 90 percent variance rule, while the Japan study quotes 99 percent explained; a factor-number selection by eigenvalue ratio (Lam and Yao 2012; Ahn and Horenstein 2013) would be the standard comparison.
[reader note] Prefecture mortality is estimated from population counts with Poisson noise; smoothing then treats curves as noise-free, and the white-noise assumption in the simulation (Gaussian, constant variance) does not match this.
