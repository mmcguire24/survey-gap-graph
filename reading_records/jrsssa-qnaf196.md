---
paper_id: jrsssa-qnaf196
doi: 10.1093/jrsssa/qnaf196
title: Asylum-seekers at the extremes
authors: ["Mohammad Noori", "Marco Bee"]
journal: JRSS A
date: 2026-10
source_url: https://iris.unitn.it/bitstream/11572/467551/5/qnaf196.pdf
source_version: submitted version, institutional repository, CC BY-NC; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 to 12 (only captions available)", "online supplementary material (Appendix B accuracy results, Gamma GLM, 2030 forecasts, non-stationary diagnostics, code)", "mathematical expressions for MASE, RMSE and the GEV cdf partly garbled in extraction", "Table 1 skewness/kurtosis and Table 6 model column read from text only"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can monthly first-time asylum applications in seven host countries be forecast to 2027, both as an average flow (trend regression) and as a distribution of the largest monthly counts (extreme value theory), and do stationary and non-stationary tail models agree?

## Setup and estimand
Series N_t of monthly first-time asylum applications (EU countries) or border apprehensions (USA). Flow target: E[N_t] = exp(alpha + beta t) with a quasi-Poisson fit and 95% prediction intervals to 2027. Extreme target: the distribution of exceedances Y_t = N_t - u over a high threshold u, modelled by a generalized Pareto distribution (GPD) with scale and shape; the sign of the shape decides whether an upper bound exists. Reported summaries are quartiles, median and upper bound of the 'maximum monthly applications' by 2027.

## Data
Eurostat monthly first-time asylum applications for Germany, France, Spain, Austria, Italy and Greece, January 2008 to December 2023 (192 months); US Customs and Border Protection monthly south-border apprehensions, October 2011 to December 2023 (147 months), used as a stand-in for first-time applications. Aggregate counts, public. Authors state data and code are on the corresponding author's web page.

## Methods
- Quasi-Poisson log-linear trend per country; Gamma GLM as an alternative; out-of-sample check holding out the last 10% of months using MASE and RMSE; Holt linear trend, ARIMA, INAR, INGARCH, GAM tried and dropped
- Peaks-over-Threshold: threshold chosen by Anderson-Darling goodness-of-fit p-value and Q-Q plots; GPD fitted by maximum likelihood
- Bayesian GPD fitted with the texmex R package, Metropolis sampler, normal priors with variance 10^4, posterior means used as parameter values
- Quantiles in Tables 4 and 7 obtained from 36 simulated draws from the fitted GPD, repeated by bootstrap
- Non-stationary GPD via the extRemes R package: time-varying threshold (linear or quadratic in t) and/or shape depending on a crisis dummy (years 2014, 2015, 2022); augmented Dickey-Fuller test on exceedances motivates this

## Assumptions (as stated or clearly required)
- Poisson limit holds under weak temporal dependence of arrivals (authors admit this is strong)
- Existing trend continues to 2027 with no intervention or policy change
- Exceedances above the chosen threshold follow a GPD; threshold large enough for the asymptotic approximation
- Border apprehensions equal first-time asylum applications in the USA
- Exceedances are treated as independent draws in the likelihood (no declustering is described)
- For non-stationary fits, the chosen functional forms of time variation are adequate

## Evaluation design
Out-of-sample comparison of quasi-Poisson fitted trend with the last 10% of the series by visual inspection and MASE/RMSE (in supplement). Tail models are judged by Anderson-Darling p-values, Q-Q plots, AIC and agreement between ML, Bayesian and non-stationary results. No out-of-sample test of the extreme-value forecasts and no coverage check of the prediction intervals.

## Key results (with numbers)
- Estimated growth rates beta: USA 0.016, Germany 0.006, Austria 0.008, France 0.007, Italy 0.007, Spain 0.02, Greece 0.009 (Table 2)
- 95% prediction intervals for 2027 monthly flow: USA above 350,000 up to 460,000; Germany 27,000 to 52,000; France 17,500 to 20,000; Spain 33,000 to 43,000; Austria lowest value 6,000
- Table 3 ML GPD shape estimates: USA 0.20, Germany 0.28, Austria 0.22 (no upper bound); France -0.57, Italy -0.42, Spain -0.38, Greece -0.18 (bounded). Bayesian shapes: 0.30, 0.37, 0.29, -0.35, -0.28, -0.08, -0.11
- Chosen thresholds: USA 42,000, Germany 18,000 (60 exceedances), Austria 1,690, France 13,100, Italy 10,000, Spain 11,000, Greece 3,850. Anderson-Darling p-value for USA 0.00, Germany 0.13
- ADF p-values for exceedances: all above 0.05 except Greece 0.00, read by the authors as non-stationarity for the other six
- Table 4 ML quartiles for Germany: Q1 21,696, median 27,450, Q3 38,957; Austria 2,416, 3,521, 5,666; USA 60,000, 87,000, 140,000. Bounded countries ML upper bounds: France 17,055, Italy 16,987, Spain 19,300, Greece 16,400; Bayesian upper bounds 18,715, 18,800, 33,636, 19,811
- Non-stationary (Table 7): USA Q1 386,529, median 398,058, Q3 411,069, upper bound 429,183; Germany 22,909, 27,153, 36,403; France 16,423, 17,151, 18,828, bound 20,856; Greece 5,751, 6,682, 8,047, bound 14,342; Italy not reported because the fit did not converge
- Non-stationary AIC (Table 6): USA 1,806, Germany 2,387, Austria 1,482, France 1,920, Italy 1,519, Spain 438, Greece 794; USA shape -0.78 with SD 0.09
- Authors conclude the ML, Bayesian and non-stationary results are in line with one another, with Bayesian giving heavier tails

## Stated limitations
- Temporal dependence in the flow; Poisson independence not met; predictions assume existing patterns persist for about 3 years
- Short series for EVT; Italy's non-stationary model failed to converge; no stationary model fits the USA
- Latent drivers (conflict, policy, economic shocks) not modelled; no causal model
- Only countries with publicly available data are covered

## Stated future work
- Extend to Iran, Turkey and Colombia
- Causal models with drivers such as conflict, poverty, political instability and host-country politics
- Larger datasets for Italy's cyclical series

## Claims and support
- Applications keep growing in all seven hosts; Spain (2%) and the USA (1.6%) fastest | application | Table 2, Figure 3
- Poisson forecasts are reasonable out of sample and beat Gamma, Holt | application | Figure 4 and supplement, not seen
- USA, Germany, Austria have no upper bound on monthly applications; others are bounded | application | Table 3 shape signs
- Bayesian GPD gives heavier tails than ML | application | Tables 3 and 4
- Non-stationary models agree with stationary ones for Germany, Austria and Spain and are more reliable for the USA | application | Tables 6 and 7, Q-Q plots in supplement
- Poisson law holds under weak dependence of arrivals | citation | Freedman (1974), asserted for this data
- Results give a road map for policymakers | argument | discussion

## Reader notes
- [reader note] Poisson regression is fitted to counts with a strong trend and shocks (2015, COVID, 2022); the quasi-Poisson fix rescales variance only and leaves serial correlation untouched, so 95% prediction intervals extrapolated to 2027 have no demonstrated coverage. A rolling-origin coverage check or Newey-West/ARMA-error correction is needed.
- [reader note] The text says the Poisson regression has lambda_t = alpha + beta t and also E[N_t] = exp(alpha + beta t); the log link is what the reported growth rates (about 1.6% for 0.016) need. Notation is inconsistent.
- [reader note] Text and Table 4 disagree for Germany: the introduction says applications will most likely exceed 21,700 and the section says 21,400, while Table 4 gives Q1 21,696. The text also calls the Table 4 median an 'average'. A reproducibility problem (P.reporting).
- [reader note] Derived by the reader, not in the paper: a GPD with Germany's Table 3 ML values (u 18,000, scale 10,023, shape 0.28) has a median near 25,700 and a third quartile near 35,000, below the Table 4 values 27,450 and 38,957. The tabulated 'quartiles' therefore seem to be summaries of maxima of 36 draws rather than quantiles of the GPD, and are not the distribution of a future monthly count or of the maximum over a stated horizon. Define the target precisely.
- [reader note] The extremal types theorem cited is for maxima of iid or weakly dependent sequences. Monthly exceedances are autocorrelated and clustered (the authors report non-stationarity). Without declustering or an extremal-index correction the GPD likelihood standard errors are too small (Davison and Smith 1990; Ferro and Segers 2003).
- [reader note] The threshold is said to be the 'documented legal migrants' applications' in one place and picked by Anderson-Darling p-values in another. Picking u with a goodness-of-fit p-value over many candidate thresholds is a sequential multiple-testing problem and the AD p-value is invalid when parameters are estimated (use Choulakian and Stephens 2001); no multiplicity control or ForwardStop (Bader et al. 2018) is used. The USA fit is rejected (p 0.00) yet its forecasts are reported.
- [reader note] The ADF test on a set of exceedances above a threshold, which are not equally spaced in time, is not well defined. Also the authors treat Greece's ADF 0.00 as stationary and others as non-stationary using the same table without stating the 5% level.
- [reader note] ML shape for France is -0.57, below -0.5, where the ML regularity conditions fail (Smith 1985); the authors cite this as a reason for Bayes but still use the ML-based intervals. Reported 'significant up to the 10% level' for all estimates, yet Austria's non-stationary shape ξ1 0.25 has SD 0.44, and the USA non-stationary shape of -0.78 flips the sign of the stationary 0.20, which changes the conclusion from unbounded to bounded.
- [reader note] AIC values in Tables 3 and 6 are compared across models with different thresholds and therefore different exceedance sets (for instance Spain 334 vs 438; USA 2,153 vs 1,806); such AIC values are not comparable. A time-varying threshold also changes the data being modelled.
- [reader note] The Bayesian section writes the posterior predictive integral but then simulates from a GPD at the posterior mean, which ignores parameter uncertainty and cannot produce the heavier predictive tail claimed by Coles (2001). Spain's Bayesian upper bound of 33,636 against the ML 19,300 shows how unstable the endpoint is when the shape is near zero; endpoint credible intervals should be reported.
- [reader note] Footnote exponents for the number of bootstrap repetitions are garbled in the extraction; only 36 draws are used per replicate, so Monte Carlo error of tail quantiles is not negligible and none is reported.
- [reader note] US border apprehensions are not first-time asylum applications (they include repeat crossings and non-asylum cases), and the aggregate is pooled with Eurostat applicants; the proxy is untested. The crisis dummy (2014, 2015, 2022) is chosen after looking at the data.
- [reader note] Cross-country conclusions linking positive shape to 'open-border' policy are interpretive; a shape estimate with 60 exceedances cannot support such a reading, and no between-country uncertainty is shown.
