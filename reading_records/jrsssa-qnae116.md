---
paper_id: jrsssa-qnae116
doi: 10.1093/jrsssa/qnae116
title: A statistical assessment of influenza intensity thresholds from the moving epidemic and WHO methods
authors: ["Johannes Bracher", "Jonas M. Littek"]
journal: JRSS A
date: 2025-10
source_url: https://www.medrxiv.org/content/medrxiv/early/2021/06/24/2021.06.22.21259305.full.pdf
source_version: medRxiv preprint (submitted version, June 2021, earlier title 'An empirical assessment...'), CC BY-NC; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-3 and S1 are only axis labels in the text; plotted curves, shares and bands not seen", "published JRSS A version not read; only the 2021 preprint with supplement", "code repository and data not opened"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How do the choices of transformation (none vs log) and of the number of observations taken per past season (one vs a fixed total split across seasons) affect the intensity thresholds produced by the moving epidemic method (MEM) and the WHO method, and do the thresholds hit their intended exceedance rates for season peaks?

## Setup and estimand
Thresholds computed from m past seasons are applied to season m+1. Take the n largest weekly values per season, transform, fit a normal by sample mean and sd, and read off quantiles ybar - 0.25 s (40th percentile), ybar + 1.28 s (90th) and ybar + 1.96 s (97.5th), then back-transform. WHO: n = 1, identity. MEM: log, n = 30/m rounded. Target: the share of season peaks classified low, medium, high, very high, versus the intended 60%/10%/2.5% exceedance of the three thresholds, and the mean threshold as a function of m.

## Data
Public weekly influenza surveillance series from four countries, with the 2009/2010 pandemic season removed: France ILI incidence per 100,000, 1985-2019 (Reseau Sentinelles); Spain confirmed influenza cases per 100,000, 1998-2019 (values extracted from graphs in a national report); Switzerland ILI per 100,000, 2000-2016 (R package HIDDA.forecasting); US national weighted ILI (wILI), 1998-2017 (CDC FluView via FluSight repository). All public.

## Methods
Seasonal block bootstrap: resample 15 whole seasons with replacement from the M historical seasons, repeated 500 times; for each m = 5,...,15 use the first m resampled seasons, compute thresholds under four variants (no transformation or log, each with n = 1 or n = 30/m), and compute the fraction of all M historical peaks falling in each class. Supplement A derives expectations of ybar and S^2 for the n largest order statistics per season (mean vector mu, covariance Sigma), giving an analytical approximation E(q_alpha) approx f^-1{E(Ybar) + z_alpha sqrt(E(S^2))}, with a Taylor argument for the log case. Supplement B shows that thresholds built on the standard error s/sqrt(mn) (actual confidence intervals) misbehave. Supplement C is a literature overview of applications.

## Assumptions (as stated or clearly required)
- Past seasons are independent realizations of the same random process, called not strictly true
- Season peaks (n = 1) roughly normal on the chosen scale for nominal exceedance
- E(S) approximately sqrt(E(S^2)), i.e. no strong excess kurtosis
- Variance of the log-scale threshold small, so the Taylor correction is negligible
- Historical seasons in each country are representative of future seasons

## Evaluation design
Monte Carlo resampling from real series, 500 replications, four variants by four countries, m from 5 to 15; reported are mean thresholds with empirical 5% and 95% quantile bands, analytical approximation overlaid, and average class shares of historical season peaks.

## Key results (with numbers)
- Without a log transformation a large share of peaks is classified high or very high; in France and Spain around 10% of peaks are very high with n = 1, versus the intended 2.5%
- Log transformation raises thresholds, mainly the high and very high ones, in all four countries
- With n = 30/m, mean thresholds rise with m: French high-intensity threshold with log transformation averages 834 for m = 5, n = 6, 1011 for m = 10, n = 3 and 1080 for m = 15, n = 2, against 1147 for n = 1
- At m = 5, n = 6 with log, roughly one in three peaks (US, France) is high and one in seven very high, far from the intended 10% and 2.5%
- With n = 1 behaviour is better for small m, especially with log, though mismatches with nominal rates and wide threshold variability remain
- Recommendation: n = 1 with log transformation, available in mem via i.n.max = 1

## Stated limitations
- Independence and identical distribution of seasons is only approximately true
- Large variability of thresholds is inherent in estimating a 90% or 97.5% quantile from 5-10 observations
- Nominal exceedance rates are not fully reached even with n = 1

## Stated future work
- None stated explicitly; the authors hope the statistical perspective complements practitioners' experience and supports evaluation and refinement of the tool

## Claims and support
Log transformation gives better-behaved thresholds closer to nominal exceedance | simulation | Section 3.4, Figures 2-3
n = 30/m yields thresholds that increase in m and are too low for small m | simulation + proof | Section 3.4, Supplement A
For n = 1 thresholds are approximately unbiased for the intended exceedance | proof (approximate) | Supplement A
The analytical approximation of mean thresholds agrees very well with simulation | simulation | Figures 2-3
MEM/WHO thresholds are not confidence intervals but prediction-interval-like | argument | Section 2, Supplement B
Confidence-interval variants overclassify very high intensity and are not advisable | simulation | Supplement B, Figure S1
Recommend hybrid: one observation per season and log transformation | argument | Discussion

## Reader notes
[reader note] The evaluation counts class shares among the same M historical peaks that fed the bootstrap, so the test set overlaps the training pool; with M between about 17 and 35 seasons this is in-sample classification of the population of peaks, not out-of-sample prediction of a new season. A leave-season-out or block-bootstrap-with-held-out-seasons scheme would be cleaner.
[reader note] Across m = 5..15 the resampled sequences contain duplicate seasons, which changes the effective sample size and inflates the variance of s; the m-dependence of the bands mixes this with the genuine small-sample effect.
[reader note] The intended exceedance of 60%/10%/2.5% needs the peaks to be normal after transformation and thresholds to estimate quantiles of the peak distribution; a plug-in normal quantile ybar + z s from m = 5 peaks has known coverage deficiency of a prediction rather than quantile target (a t-based prediction interval ybar + t_{m-1} s sqrt(1+1/m) would be the classical remedy, cf. Krishnamoorthy and Mathew tolerance and prediction intervals). The paper identifies the label problem but does not test this fix.
[reader note] The paper sets the percentile levels as given and does not discuss that the 40th percentile corresponds to 60% exceedance only if peaks are the reference; the unbiasedness claim for n = 1 is about the mean threshold and the mean of S, not about the exceedance probability of a new peak, which is also affected by estimation noise (Jensen effects, the E(S) approx sqrt(E(S^2)) step).
[reader note] Reporting: no Monte Carlo error is given for 500 replications, and the main text offers the French means (834, 1011, 1080, 1147) only for one country and the high level; figure values for other countries and levels are not tabulated, so the numerical claims cannot be recomputed from the text alone.
[reader note] Spain series is read off published graphs, which adds digitization error to the peaks; no sensitivity to this is shown. The four series differ in indicator (ILI incidence, confirmed cases, wILI), so cross-country comparability of conclusions is limited.
[reader note] Season dependence (carry-over immunity, subtype alternation H3N2/H1N1) violates i.i.d. seasons; the seasonal block bootstrap with blocks of length one season assumes independence, so autocorrelated peaks would change the variance of the thresholds.
[reader note] The simple closed form in Supplement A, eq. (4), gives E(S^2) as a function of order-statistic means and covariances; it implies E(S^2) falls with n only through covariance terms, so the direction of the bias in q_alpha for n > 1 is argued (E(Ybar) decreases in n) but shown only empirically for the sd part.
