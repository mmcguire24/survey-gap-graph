---
paper_id: jrsssa-qnaf052
doi: 10.1093/jrsssa/qnaf052
title: The short-term association between environmental variables and mortality: evidence from Europe
authors: ["Jens Robben", "Katrien Antonio", "Torsten Kleinow"]
journal: JRSS A
date: 2026-04
source_url: https://pure.uva.nl/ws/files/324049833/qnaf052.pdf
source_version: published version, institutional repository (UvA-DARE), CC BY
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-14 (only captions and surrounding text seen)", "online supplementary material A-E (feature engineering, tuning results, alternative learners, deviance comparison, offset check)", "equation typesetting partly garbled in extraction but readable"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Which weather and air pollution characteristics are associated with short-term deviations of weekly mortality of older women from a region-specific seasonal baseline across small European regions, and does the association differ by region and over consecutive weeks (harvesting)?

## Setup and estimand
Weekly female death counts aged 65+ per NUTS 3 region are modelled in two stages. Stage 1: a Serfling-type Poisson baseline per region with exposure offset, linear year trend and two Fourier harmonics, with a neighbour-difference smoothness penalty across adjacent regions. Stage 2: an XGBoost model with Poisson loss and the fitted baseline as offset explains the multiplier of baseline deaths from engineered environmental anomalies, extreme-day indices, one-week lags, season and region centroid coordinates. Estimands are associations (feature importance, accumulated local effects, excess death proportion), not causal effects.

## Data
Eurostat weekly deaths by sex, 5-year age group and NUTS 3 region, 2013-2019, 20 European countries, more than 550 regions, female 65+ aggregated (public). Eurostat female population 65+ on January 1 per region used for exposure (public). E-OBS daily gridded weather (Tmax, Tavg, Tmin, humidity, rain, wind) and CAMS hourly air quality reanalysis (O3, NO2, PM10, PM2.5) at 0.10 degree resolution (public). Germany, the Netherlands and the UK are excluded for lack of weekly NUTS 3 deaths; overseas regions dropped. Code is on GitHub.

## Methods
- Baseline: penalized Poisson GLM over all regions, penalty matrix built from neighbour structure, smoothing parameters chosen by UBRE scores, fitted by penalized IRLS
- Features: weekly averages of daily anomalies against region-week norms, and counts of days beyond high or low quantile thresholds, plus 1-week lags, season, centroid longitude and latitude, giving 56 inputs
- Stage 2: XGBoost with Poisson loss, K-fold cross-validation over a grid; LightGBM and random forest as robustness checks
- Interpretation: gain-based feature importance, ALE main, regional and interaction effects, with 1,000 non-parametric bootstrap resamples of training rows (tuning fixed) for 95% intervals
- Harvesting: observed and fitted excess death proportion (P-score) averaged in grid cells of a feature and its lag
- Back-test: refit on 2013-2018 and project 2019

## Assumptions (as stated or clearly required)
- Weekly force of mortality constant within a week; exposure approximated from January 1 populations of consecutive years
- Baseline treated as known when fitting the second stage
- Traditional K-fold cross-validation is valid for the time series once the offset removes trend and seasonality and the lag structure is adequate
- Observations independent enough for row-resampling bootstrap
- Environmental effects estimated in 2013-2019 are representative for the future (stated by authors)
- Gridded reanalysis aggregated to region is a valid exposure proxy for older women in the region

## Evaluation design
In-sample comparison of baseline and XGBoost fits in three example regions (Barcelona, Milano, Stockholm) with residual plots; bootstrap intervals for importance and ALE; descriptive harvesting grids on observed and fitted data; one-year back-test (2019) with Poisson deviance comparison across regions; robustness with LightGBM and random forest in supplement.

## Key results (with numbers)
- The six most important features are all temperature related; top three are L1(T'min), Ihot and L1(Icold); wind, humidity and precipitation have limited importance
- ALE effects of hot-week and cold-week indices rise with the index; 95% bootstrap intervals exclude zero
- Higher lagged minimum temperature anomaly lowers the ALE effect (mortality deficit)
- Air pollution anomalies show smaller increasing ALE effects, mostly with intervals excluding zero
- Hot-week effect strongest in southern regions of Spain, Portugal, Italy and some Eastern European countries; Stockholm less affected by cold than Barcelona
- Harvesting: after a very hot week followed by a normal week, observed deaths are lower on average by approximately 5% relative to baseline; no harvesting for cold index, slight for ozone, none for NO2
- Back-test for 2019: environmental features beneficial in about 55% of NUTS 3 regions, southern more than northern; paper says single year so no further conclusions

## Stated limitations
- Back-test relies on a single year
- Past associations may not hold in future because of adaptation, housing, health care, economy
- Influenza and cause-specific mortality not included
- Robustness to other baselines and to station data instead of gridded data not explored

## Stated future work
- Interplay of cold extremes, influenza and excess mortality using country-level surveillance and cause-specific data
- Alternative weekly baseline models
- Station-based weather and pollution data

## Claims and support
- Temperature features are most influential for mortality deviations | application | Figure 8 with bootstrap intervals, Section 5.3.2
- Hot and cold week indices have significant positive effects | application | Figure 9, bootstrap intervals
- Southern regions show larger hot-week effects and more benefit from environmental features | application | Figures 10-11, Section 5.4 supplement E.6
- Harvesting effect after hot weeks | application | Figure 13 descriptive grids, Figure 12a
- XGBoost captures interactions present in the data | application | Figure 13 visual comparison, no formal measure
- Findings robust to learner choice | application | supplement E.3, E.4 (not seen)
- Offset on baseline improves out-of-sample accuracy and robustness | application | supplement E.7 (not seen)
- Penalized baseline gives smooth region parameters useful for low counts | argument | Section 4.1

## Reader notes
- [reader note] Bootstrap resamples individual region-weeks, but counts are strongly dependent across adjacent weeks and neighbouring regions and share common heat waves; the row bootstrap intervals for importance and ALE are likely too narrow, and 'statistically significant' is not backed by a valid test (block or spatial-temporal bootstrap, Politis-Romano style, would be needed). Tuning is also held fixed across resamples.
- [reader note] Gain-based importance of tree ensembles is biased toward features with many split points and is unstable under strong correlation among the 56 features (lags, anomalies and indicators of the same variable); the paper uses ALE for correlation but the importance ranking is not adjusted (cf. Strobl et al. 2007 on conditional importance).
- [reader note] The baseline (trend plus two harmonics, 2013-2019) is fitted to the same years that contain the heat waves, so it can absorb part of the environmental signal; the second stage then treats the fitted baseline as known and its uncertainty is not propagated. Associations are therefore attenuated or distorted in a way not quantified.
- [reader note] The penalized Poisson baseline assumes equidispersion and UBRE assumes a known scale; weekly regional counts are typically overdispersed, which affects the chosen smoothing parameters and the Poisson-loss tuning.
- [reader note] Random K-fold cross-validation with lagged features and spatially correlated neighbours leaks information between folds; the justification (Bergmeir et al. 2018) needs uncorrelated errors after the offset, which is not checked.
- [reader note] Harvesting is shown as grid-cell means with no intervals, no cell counts reported and with cells at extreme corners likely having few observations; the roughly 5% deficit is not accompanied by uncertainty. A deficit after a hot week can also arise from a mis-specified baseline or from regression to the mean, and the comparison with fitted values is visual only.
- [reader note] Back-test: the baseline is refitted with penalty parameters held at the full-sample values, which leaks 2019 information; the claim of benefit in about 55% of regions is close to a coin flip with no test or multiplicity control over the many regions, and a one-year extrapolation of a linear trend penalizes the baseline.
- [reader note] Ecological design: region-level exposure and region-level deaths, no age-sex standardization beyond 65+ women, no adjustment for influenza and for the COVID-free but strongly flu-driven winter peaks; the authors acknowledge influenza but interpret cold effects regionally (e.g. Stockholm tolerates cold) which may reflect unmodelled flu timing or population structure rather than adaptation.
- [reader note] Abstract says harvesting is evidence 'related to heat waves' and the conclusion says 'validate the model's ability' in an out-of-sample year, which is stronger than the section 5.4 text that refrains from conclusions with one year of data.
- [reader note] The framework is predictive; terms such as 'impact' and 'effect' in ALE discussion do not carry causal meaning, and no confounding control (e.g. calendar events, reporting delays in weekly death registration) is attempted. Known approach: distributed lag non-linear models (Gasparrini et al. 2010) give explicit lag-response intervals and confidence bands, which this paper does not compare against.
