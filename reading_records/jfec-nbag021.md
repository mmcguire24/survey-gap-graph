---
paper_id: jfec-nbag021
doi: 10.1093/jjfinec/nbag021
title: A Geometric Approach for Forecasting Realized Covariances
authors: ["Andrea Bucci", "Michele Palma", "Chao Zhang"]
journal: Journal of Financial Econometrics
date: 2026-09-17
source_url: https://arxiv.org/pdf/2412.09517
source_version: arXiv preprint (submitted version, v1, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["no figures or supplementary material in the text file", "table formatting extracted by script; bold and underline marks lost", "network hyperparameters and training details not in text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can realized covariance matrices of many assets be forecast better by a neural network that stays on the manifold of symmetric positive definite (SPD) matrices than by Euclidean or parametrised (Cholesky, GO-GARCH, random walk) benchmarks, and can a HAR-type multi-horizon structure be built into it?

## Setup and estimand
Daily realized covariance matrices RC_t are sums of cross products of intraday returns. Target: one-step-ahead forecast of the whole n by n matrix RC_t. Lagged matrices are placed on the diagonal of a block-diagonal SPD input, which a modified SPDNet (ReSPDNet: BiMap and ReEig layers, Stiefel-manifold weights, Riemannian SGD) maps to an n by n SPD output. GeoHAR uses a daily lag plus Frechet means over the previous 5 and 22 days as the three blocks.

## Data
Intraday close prices from Lobster for the 50 largest US stocks by market capitalisation in November 2021 (all in the S&P 500), 2007-06-27 to 2021-07-01, giving T = 3409 daily matrices. Proprietary vendor data; only the ticker list (Table 1) is public. Stationarity checked with ADF, ADF-GLS, PP and KPSS tests (results not shown).

## Methods
ReSPDNet: two BiMap layers and two ReEig layers, last layer BiMap; trained with MSE or a log-Euclidean loss; 1, 3, 5 or 10 lags (input size k*n by k*n). GeoHAR: 150 by 150 input; Frechet mean with log-Euclidean distance or a Procrustes size-and-shape distance. Benchmarks: factorial VAR(1) on Cholesky parameters with 50 principal components, GO-GARCH, random walk. Rolling window of 2386 observations, Ttest = 1023 forecasts. Accuracy: Frobenius, Euclidean and Procrustes distances as losses; Model Confidence Set (range statistic, 10000 block bootstrap replicates). Economic value: global minimum variance portfolios (GMV, long-only GMV+) with annualised standard deviation and turnover, plus equal-weight benchmark.

## Assumptions (as stated or clearly required)
- Covariance dynamics are stationary (unit-root tests)
- Matrices are SPD; rank-deficient matrices need a projection (Higham) or the Procrustes distance
- Sample Frechet mean computed as if observations were i.i.d.
- Weights of BiMap layers can be constrained to be semi-orthogonal (compact Stiefel manifold)
- One-step forecasts, no transaction costs in portfolio comparison

## Evaluation design
Out-of-sample rolling-window one-step forecasts; average loss under three matrix distances; MCS p-values; subsample split into calm and turbulent periods (S&P 500 realized variance above its 90% percentile is turbulent); GMV and GMV+ portfolios.

## Key results (with numbers)
- Table 2 Frobenius: lowest average loss ReSPNET-LE5 2813.32; ReSPNET-LE10 3040.69; Cholesky 3570.12; RW 3358.24; GO-GARCH 10933.75
- Table 2 Euclidean: ReSPNET-LE10 20.215 (pMCS 1.000), ReSPNET-LE5 20.429 (pMCS 0.726), Cholesky 21.100 (pMCS 0.044)
- Table 2 Procrustes: ReSPNET-LE10 2.174 (pMCS 1.000), GeoHAR-LELE 2.178 (pMCS 0.990)
- MSE-trained ReSPNET-M10 Euclidean 23.691 versus ReSPNET-LE10 20.215
- Table 2 GeoHAR-MLE has Frobenius loss 8445.82 yet pMCS 1.000, and GeoHAR-LELE has 4246.43 with pMCS 0.597
- Table 3 calm period: GeoHAR-LELE Frobenius 453.293 (pMCS 1.000), ReSPNET-LE10 454.723 (pMCS 0.888)
- Table 3 turbulent period: ReSPNET-LE5 Frobenius 23453.34 (pMCS 1.000), ReSPNET-LE3 23617.89 (pMCS 1.000); GeoHAR-MLE 79298.56 has pMCS 1.000
- Table 4 GMV annualised standard deviation: GO-GARCH 4.602, GeoHAR-LELE 4.950, Cholesky 4.960; ReSPDNet-LE10 7.717; naive 6.363
- Table 4 GMV turnover: Cholesky 9.121, GeoHAR-LELE 1.930, naive 0.008
- Table 4 GMV+ standard deviation: Cholesky 3.713, GO-GARCH 4.314, ReSPDNet-LE5 4.523, GeoHAR-LELE 4.635

## Stated limitations
- Log-Euclidean distance cannot handle rank-deficient matrices without projection
- Portfolio comparison assumes no transaction costs (footnote)
- Paper says the Frechet mean is computed under a naive i.i.d. assumption

## Stated future work
- Other activation functions than ReLU in the ReEig layer
- Batch normalisation for SPD matrices
- Exogenous macroeconomic and financial variables in the input matrix

## Claims and support
- Geometry-aware network gives more accurate RCOV forecasts than Cholesky, GO-GARCH and random walk | application | Tables 2 and 3
- Training with a log-Euclidean loss beats MSE training | application | Tables 2 and 3
- Block-diagonal input captures long memory of volatility with few parameters | argument | Sections 1 and 3.1, supported indirectly by lag comparison in Table 2
- GeoHAR trains much faster than 10-lag network with similar accuracy | none | statement in Section 4.3, no timings reported
- Geometric methods give low-risk, low-turnover portfolios | application | Table 4
- Long memory matters mostly in calm periods | application | Table 3 (turbulent best at 3 and 5 lags)

## Reader notes
- [reader note] MCS p-values in Tables 2 and 3 look inconsistent with the average losses: for the Frobenius loss in Table 2 GeoHAR-MLE (8445.82) and GeoHAR-MP (9347.37) have pMCS of 1.000 and 0.849 while ReSPNET-LE3 (2907.51) has 0.597; in Table 3 panel B GeoHAR-MLE (79298.56) has 1.000. The MCS elimination uses standardised mean loss differences, so large variance in turbulent days can produce this, but the paper does not explain it. Text says the only models in the SSM are GeoHAR MSE models, Cholesky and ReSPDNet-LE10, which ignores ReSPNET-LE5 at 1.000. Report as reporting inconsistency.
- [reader note] Text says ReSPDNet-LE10 is the only Euclidean-loss model in the SSM, but ReSPNET-LE5 has pMCS 0.726, so the inclusion cut-off (bold above 0.75 in the note) is not the standard 0.10 MCS level; the criterion is unclear.
- [reader note] Frobenius and Euclidean losses on raw RC in turbulent days are dominated by a few extreme days (Laurent et al., 2013 discuss proxy robustness of loss functions); no robust or scaled loss is reported.
- [reader note] Using a log-Euclidean loss for training and then evaluating by Frobenius distance mixes targets: the Frobenius-optimal forecast is the conditional mean of RC_t, whereas a log-Euclidean fit targets expm of the conditional mean of logm(RC_t). By Jensen-type arguments these differ by a noise-dependent factor (the realized covariance is a noisy proxy), so the comparison of MSE versus LE training is confounded with the evaluation metric.
- [reader note] The 'significance' in the conclusion rests on MCS only; no Diebold-Mariano type test, no correction across the three loss functions and 15 models, and no network seed variability or tuning-set description (network width, learning rate, early stopping not given).
- [reader note] Portfolio table has no standard errors; with 1023 out-of-sample days the sampling error in annualised standard deviation is not negligible, so rankings such as GeoHAR-LELE 4.950 versus Cholesky 4.960 are not distinguishable. Ledoit and Wolf (2011) paired tests would be appropriate.
- [reader note] Text states Cholesky strategy has elevated turnover (9.121) but GMV turnover figures for other models are also large and unscaled by costs; with no transaction costs the claim of 'reduced rebalancing' is only descriptive. Equal weight has far lower turnover (0.008) and standard deviation 6.363, lower than many ReSPDNet variants, which the text mentions only for turnover.
- [reader note] The first BiMap layer on a block-diagonal input computes the sum over lags of W_j R_{t-j} W_j', so no cross-lag interaction enters in layer 1 and the model is additive in lags before ReEig; the 'memory' claim therefore depends on later nonlinear layers. No theory is given.
- [reader note] Claim that GeoHAR is much cheaper to train is not backed by any timing table.
- [reader note] Sample of 50 large caps with n smaller than the intraday count is full rank, so rank deficiency, the stated advantage of the Procrustes distance, is not stress-tested; the dimension-handling claim for high dimensions is not tested beyond n = 50.
- [reader note] Derived check (reader computation): 2386 + 1023 = 3409, consistent with T and rolling window.
