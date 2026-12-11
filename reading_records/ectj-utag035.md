---
paper_id: ectj-utag035
doi: 10.1093/ectj/utag035
title: Building Macroeconomically Relevant Climate Indices via the Assemblage VAR
authors: ["Christophe Barrette", "Philippe Goulet Coulombe", "Tim Reinicke"]
journal: The Econometrics Journal
date: 2026-11-13 (online)
source_url: https://arxiv.org/pdf/2610.10043
source_version: arXiv preprint (submitted version, v1, CC BY-NC-SA); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["all figures (impulse responses, weight profiles, time series) are images and were not seen; only captions and text descriptions", "appendices A to D (bootstrap details, expanding-window weights, rank-to-component mapping, full impulse responses) are not in the text file", "no tables of numeric estimates in the text; peak responses are only reported in prose"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How should a disaggregated panel of climate variables be aggregated into one scalar so that it is maximally relevant for a macroeconomic VAR, and does the aggregation choice change structural impulse responses?

## Setup and estimand
A k-variable VAR(p) in which the benchmark variable x_t is replaced by x*_t(w)=w'X_t, with w on the unit simplex (nonnegative, summing to one). Weights and VAR parameters are chosen jointly by maximizing the Gaussian quasi-likelihood gain of the VAR over a mean-only benchmark fitted to the same assembled series, with a ridge penalty (component-space, shrinking toward equal weights) or a fused first-difference penalty (rank-space, weights on order statistics). Population target w* is defined by predictability, explicitly not a physically true index. Downstream estimands are recursive (Cholesky, climate ordered first) impulse responses to a one-standard-deviation innovation in the assembled index.

## Data
Actuaries Climate Index (U.S., six standardized components: T90, T10, Rx5Day, CDD, WP90, sea level; national and seven-region versions) and a NOAA panel of 82 climate and atmospheric series across ten zones (temperature, precipitation, degree days, four Palmer drought indices, Mauna Loa CO2). Macro series from FRED-MD (INDPRO, PCEPI, UNRATE, EXUSUKx, HOUST) plus the Wu-Xia shadow rate. Monthly, 1975:M1 to 2025:M4 excluding 2020:M1 to 2021:M6 (climate components standardized on 1961-1990). All public.

## Methods
Constrained M-estimation via sequential quadratic programming (solnl, NlcOptimR) with random simplex starts to check the non-convex landscape. Penalty chosen by 5-block contiguous cross-validation, where the held-out criterion uses a VAR estimated on the held-out block alone. VAR(12) with recursive identification. 68% pointwise percentile-t bands from a fixed-weights residual bootstrap (tuning and weights held fixed); a weight-reestimating pairs bootstrap is reported in the appendix.

## Assumptions (as stated or clearly required)
- Gaussian likelihood is only a scoring rule; innovations need not be Gaussian
- Weights lie on the simplex; benchmark weights equal across components serve as the shrinkage reference
- Climate is contemporaneously exogenous to the macro variables (ordered first in the Cholesky ordering)
- Linear VAR(12) with constant weights over the full sample
- Law of large numbers for the sample criterion, and nonsingular covariance matrices for existence of a solution; no formal consistency or asymptotic normality result for the weights is given in the main text
- CDD excluded because it is annual and interpolated

## Evaluation design
Empirical application only; no Monte Carlo. Compare impulse responses of an equal-weight benchmark with six assembled specifications (national, regional, NOAA, each in component- and rank-space). Inspect estimated weights and assembled series, and check robustness by random starts, an expanding-window weight path and the weight-reestimating bootstrap.

## Key results (with numbers)
- Benchmark (equal-weight transformed ACI): peak industrial production decline of 0.16% at month 12; Kim et al. (2025) report a 0.15 percentage-point decline
- Regional and NOAA component-space indices: estimated industrial production contraction from 0.24% to 0.32%, significant, roughly one and a half to two times the benchmark peak
- National component-space: sea level and T10 get 0% each; high winds rise from 20% to around 65%
- Regional component-space: high winds about 40% aggregated weight (29% in the Midwest alone); Rx5Day up to 25%; T90 16% in the Southwest Pacific and around 2% in the Central West Pacific
- NOAA component-space: Ohio Valley thermal block approximately 36% and Northern/Northeast hydroclimate block approximately 27%
- NOAA rank-space: about three-quarters of mass in the two tails; most heavily weighted ranks get 2.95% (left) and 2.58% (right) against 1.2% under flat weighting; only about three percent between the 30th and 55th percentiles
- Only NOAA rank-space gives an economically meaningful contraction among rank-space specifications; national and regional rank-space stay close to the benchmark
- Unemployment and housing starts: mixed; benchmark housing response positive but insignificant, several assembled specifications give a significant decline

## Stated limitations
- Weights are not a physically true index; defined by predictability
- Reported intervals are conditional on cross-validated penalty and, in the main text, on fixed weights, so they exclude penalty and (in the residual bootstrap) weight uncertainty
- Objective is non-convex so SQP may find a local optimum
- Current implementation suits d of tens to low hundreds
- Responses compare shocks to different indices, not a common shock
- Weights are constant over time

## Stated future work
- Time-varying weights
- Mildly nonlinear VAR so propagation can respond nonlinearly to extremes
- Gridded climate data (ERA5, PRISM) and supervised combination of climate model outputs
- Application to core inflation, financial conditions, uncertainty and global activity indices

## Claims and support
- Assembled indices give larger industrial production contractions than the equal-weight benchmark | application | Section 3.2.1, Figures 1 and 2
- Component-space weights favor high winds and de-emphasize sea level | application | Section 3.2.2, Figures 3 and 4
- Rank-space weights concentrate in the tails for NOAA | application | Section 3.2.2
- Solution exists and weights are stable across starting points | argument and simulation (random starts, not reported in numbers) | Sections 2.4 and 2.5
- Sample criterion converges to the population likelihood gain, equal to half the log generalized variance ratio | argument | Section 2.1
- Weight uncertainty does not change conclusions | application | Appendix A (not seen)
- Responses to assembled shocks differ materially across climate measures, so measurement matters for structural inference | application | Section 4

## Reader notes
- [reader note] The weights are chosen to maximize in-sample system fit, and the same sample is then used to estimate impulse responses. Selection of w from 34 or 82 candidates on the full sample is a data-snooping step: larger peak responses than a fixed benchmark are partly expected from optimization alone. The fixed-weights residual bootstrap ignores this; Appendix A.2 is the relevant check but I could not see it.
- [reader note] The criterion rewards predictability of the whole VAR, including predictability of the climate index from the macro variables. That is in tension with ordering climate first on an exogeneity argument; a weight vector that makes the index forecastable by macro lags makes the first-ordered innovation less like an exogenous weather shock.
- [reader note] Responses are for one-standard-deviation shocks to differently scaled indices (the paper says so), so cross-specification magnitudes are not directly comparable; an additional rescaling to a common physical or unit-variance basis is not discussed. The assembled index can also have smaller variance than the benchmark, which mechanically inflates per-unit effects.
- [reader note] Cross-validation fits a separate VAR on a held-out block (about one fifth of the sample) with VAR(12) and up to seven variables, which is a very short sample for 85 parameters per equation; the tuning criterion may be noisy. The text states intervals exclude penalty uncertainty.
- [reader note] Confidence bands are 68% (a convention in this literature), and 'statistically significant' is declared pointwise over many variables, horizons and six specifications with no multiplicity control; significance for the housing and unemployment responses is selective across specifications.
- [reader note] Sampling uncertainty of constrained M-estimators with weights on the simplex boundary (many zero weights) is nonstandard: the limiting distribution is not normal when true weights are at 0 (Andrews 1999, boundary parameters), so a pairs or residual bootstrap is not guaranteed to be valid (Andrews 2000). The paper gives no such result.
- [reader note] Selecting w by maximizing the likelihood gain over a mean-only benchmark evaluated on the same x*(w) is scale-free only because of the simplex plus standardization; with standardized monthly differences, the criterion may favor indices dominated by a few high-variance, heavy-tailed series such as winds, so the high-wind result may reflect outliers rather than macro relevance. A robustness check is easy to run on public data.
- [reader note] The text states a four-degrees-of-freedom national specification but the text also says it reweights five of the six ACI components; consistent (five weights minus the sum constraint). The abstract says assembled responses are 'substantially larger', while the national case is near the benchmark and regional rank-space is mild; the claim holds for 3 of 6 specifications at most.
