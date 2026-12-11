---
paper_id: ectj-utag041
doi: 10.1093/ectj/utag041
title: Testing Hypotheses About Ratios of Linear Trend Slopes in Systems of Equations with a Focus on Tests of Equal Trend Ratios
authors: ["Timothy J. Vogelsang"]
journal: The Econometrics Journal
date: 2026-11-24
source_url: https://arxiv.org/pdf/2602.23482
source_version: arXiv preprint (submitted version, v1, 26 Feb 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1 to 5 (simulation rejection rates, power, trend slopes, trend ratios, pairwise differences) are not in the text file, so reported rejection rates and estimates could not be read", "Equations partly garbled by extraction; theorem limits read from the proof text", "Data for the empirical application not available (supplied by a coauthor of a companion paper)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How can one test linear restrictions across ratios of linear trend slopes in several pairs of trending time series, in particular equality of the ratio between two pairs, in a way that stays usable when slopes are small relative to noise?

## Setup and estimand
n pairs of series y1t and y2t each equal intercept plus linear trend plus covariance stationary noise, t = 1,...,T. Parameter: theta(i) = beta1(i)/beta2(i). Null: R theta = r, with the special case theta(1) = theta(2) (equal amplification ratios of observed and model temperature series).

## Data
Simulated AR(1) noise (Monte Carlo). Application: annual temperature series for the tropics, 1958 to 2024 (67 years), surface plus pressure levels 850, 700, 500, 400, 300, 200, 150, 100, 70, 50, 30, 20 hPa, from five sets (three radiosonde: RAOBCORE v1.9, RICH v1.9, RATPAC-A v2; two reanalyses: ERA5, JRA3Q). Data were supplied by a collaborator and are described in a companion paper; access level unclear (treated as not directly public in this paper). RATP has no 20 hPa data.

## Methods
Ratios estimated by instrumental variables with time as instrument (equal to ratio of OLS slopes). Wald and t statistics with a kernel long run variance of IV residuals under fixed-b asymptotics (Type 1, Type 2 and Bartlett kernels handled). Alternative 'product approach' for two pairs: test g = beta2(2)*beta1(1) - beta2(1)*beta1(2) = 0 using OLS slopes, a delta-method variance from a 4x4 long run variance, t statistic t_prod. Asymptotics under three regimes: slopes of order T to the minus kappa with kappa below 3/2, kappa equal to 3/2, and zero slopes. Local alternatives of order T to the minus 3/2 plus kappa.

## Assumptions (as stated or clearly required)
- Linear deterministic trend plus covariance stationary noise (functional CLT for partial sums of the 2n-vector of noise, long run variance not diagonal)
- Noise ergodic for first and second moments
- Trend slopes fixed or local to zero at stated rates; denominator slope nonzero for theta to be defined
- Fixed-b bandwidth ratio b = M/T
- Daniell kernel in simulations and application

## Evaluation design
Monte Carlo with AR(1) noise, within-pair noise correlation, independent pairs; T = 50, 100, 200 with 10,000 replications for size at the 5% level, power at T = 100; slopes 10, 2, .2, .05, 0.25, .005, 0 (as printed); bandwidths b = A91 (Andrews plug-in), 0.25, 0.5, 1.0; Daniell kernel with the Bunzel-Vogelsang fixed-b critical value polynomial. Empirical application to five observed temperature data sets with all pairwise comparisons by pressure level.

## Key results (with numbers)
- Theorem 1: with slopes of order T to the minus kappa (kappa below 3/2) the IV ratio estimator is consistent and T^(3/2-kappa)(theta-hat - theta) is asymptotically normal; at kappa = 3/2 it is inconsistent (weak instrument); with zero slopes it converges to a random limit.
- Theorem 2: Wald and t statistics have nonstandard fixed-b limits depending on b and the kernel; under the null they coincide with Bunzel and Vogelsang (2005); for very small or zero slopes the limits are nonpivotal.
- Theorem 3: under the null the limits of t_prod and t_IV coincide for large to small slopes but they differ under local alternatives because variance parameters differ.
- Simulations: with iid noise and large slopes both tests reject close to 5%; both become conservative as slopes shrink, t_IV sooner than t_prod. With serially correlated noise (phi values 0.3, 0.7, 0.5, 0.9, within-pair correlation 0.5) both over-reject for large slopes, more so with the A91 bandwidth; t_IV over-rejects less. A bandwidth ratio of b = 0.25 gives non-trivial reductions in over-rejection relative to A91. Power cannot be ranked for medium to small slopes and is low for small slopes; power falls as b grows.
- Application: pairwise comparison across the five observed sets; among the three balloon sets there are rejections of equal ratios for 8 to 11 of the 12 hPa levels, and between ERA5 and JRA3Q rejections for only 3 of 12 levels.

## Stated limitations
- Product approach is not fully robust to very small or zero slopes, unlike Fieller for a single ratio
- Both tests can over-reject with positive serial correlation, mitigated by larger T and bandwidth
- Low power for small slopes
- Limits for very small and zero slopes depend on nuisance parameters; the theory does not say how the tests behave in finite samples there

## Stated future work
None stated beyond practical recommendations.

## Claims and support
IV ratio estimator consistent and asymptotically normal for slopes not too small | proof | Theorem 1
Fixed-b limits of Wald_IV and t_IV, including local alternatives | proof | Theorem 2 and appendix
t_prod has the same null limit as t_IV but different local power | proof | Theorem 3
Both tests are conservative when slopes are very small, so rejections are robust to small slopes | simulation | Table 1
t_IV over-rejects less than t_prod with small bandwidth and large slopes | simulation | Table 1
Power of the two tests cannot be ranked for medium to small slopes | simulation | Table 2
Using both tests is recommended | argument | Sections 6 and 8
Observed temperature data sets differ in amplification ratios, except the two reanalyses | application | Table 5

## Reader notes
[reader note] Tables 1 to 5 are absent from the extracted text, so every simulation and empirical statement above rests on the prose summary only.
[reader note] The robustness claim that any rejection is robust to very small slopes rests on simulations over a few AR(1) designs; Theorem 2 and 3 give nonpivotal limits for small slopes, so conservativeness is not proven and may fail for other nuisance parameter values (for example other noise correlation or ratios of noise scales).
[reader note] The application uses the Andrews A91 bandwidth, which the simulations show over-rejects under positive autocorrelation, with only 67 annual observations; the reported rejections may be partly size distortion. The author's own advice (b = 0.25) was not used there.
[reader note] Pairwise comparisons across five series at 12 pressure levels, with two statistics recommended in tandem, is a large family of tests with no multiplicity control (Holm or Benjamini-Hochberg would be natural). The pairwise tests also share series, so they are dependent.
[reader note] Recommending both t_IV and t_prod and acting on either rejection inflates size; the correlation between the two statistics is not studied.
[reader note] Fieller-type inference (Anderson-Rubin logic) is size-correct under weak instruments; for equality of two ratios a common-theta Anderson-Rubin test with theta profiled out is a possible fix (Staiger-Stock 1997 weak-instrument setting); the paper states Fieller cannot be applied but does not consider this.
[reader note] Cross-pair independence is assumed in the simulation design, while observed and model temperature series are plausibly correlated; the theory allows it but the simulations do not check it.
[reader note] The trend model is linear; nonlinear or broken trends in temperature series would invalidate the stationarity-around-trend assumption and are not examined.
