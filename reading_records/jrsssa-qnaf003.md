---
paper_id: jrsssa-qnaf003
doi: 10.1093/jrsssa/qnaf003
title: A calibrated BISG for inferring race from surname and geolocation
authors: ["Philip Greengard", "Andrew Gelman"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2304.09126
source_version: arXiv preprint (v4, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (scatterplots of county errors, cumulative miscalibration curves) are only partly legible as extracted axis numbers; bar-plot values in Figures 1, 2, 6, 8, 9, 10 are unlabeled lists and cannot be matched to subpopulations with certainty", "no supplementary material or code seen (code is on GitHub, not read)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Does the conditional independence of surname and geolocation given race/ethnicity, which underlies Bayesian Improved Surname Geocoding (BISG), cause systematic errors, and can raking BISG output to known margins (race from a survey; surname-by-geolocation from voter files) fix them?

## Setup and estimand
The target is the three-way contingency table of registered voters by surname, county and race/ethnicity (six categories). BISG gives cell counts as a product of race-by-geography and race-by-surname margins divided by the race margin. The proposal multiplies BISG by the voter-file surname-by-geography count and a factor exp(theta_r + theta_sg), fitted by iterative proportional fitting so that the race margin matches the Current Population Survey (CPS) registered-voter distribution and the surname-by-geography margin matches the voter file. Evaluation targets are county subpopulation sizes and individual-level probability vectors.

## Data
Florida voter file December 2020 and North Carolina voter files November 2010 and November 2020 (public, self-identified race, name and address; inactive registrants and race nonrespondents removed; nonresponse on race is high in North Carolina and rare in Florida). Decennial census surname list and redistricting files (public aggregates). CPS Voter Supplement race distribution of registered voters (public survey aggregates). Geolocation is county. Predictions without labels are also released for New York, Ohio, Oklahoma, Vermont and Washington. All inputs public or aggregate.

## Methods
BISG built either from voter-file factors (exact factors, to isolate the independence assumption) or adjusted to the registered-voter population using the voter-registration conditional independence assumptions of Imai and Khanna. Raking of BISG cell counts to two margins. Two ways to reconcile the CPS margin with the voter-file test set: subsample the voter file to match the CPS distribution, or apply a 6x6 stochastic calibration matrix closest to the identity in Frobenius norm that maps the CPS distribution to the voter-file distribution (convex program in cvxpy). Metrics: county absolute and relative errors, mean absolute deviation, l1, l2 and negative log-likelihood per region, and Kuiper cumulative-miscalibration statistics.

## Assumptions (as stated or clearly required)
- BISG: surname and geolocation conditionally independent given race/ethnicity
- Raking margins (CPS race distribution, voter-file surname-by-geography counts) are accurate; discrepancies from deadwood, CPS over-reporting and nonresponse are not modeled
- Self-identified race in the voter files is the truth; race nonrespondents removed
- Registration status independent of geography and of surname given race (for the registered-voter BISG)
- Race categories from different sources can be mapped to six groups

## Evaluation design
Fit and test on the same labeled voter file (Appendix A) to isolate the independence assumption; then compare raking and adjusted BISG on the same voter files under two calibration strategies. Errors reported per county and region; no repeated sampling, no standard errors or intervals.

## Key results (with numbers)
- Exact-factor BISG, Florida 2020: statewide error is small (Hispanic relative error 1.88%) but Hispanic populations are underestimated in 88% of counties and API in 90% of counties; nearly half of counties underestimate Hispanics by at least 25%.
- Exact-factor BISG, North Carolina 2020: AIAN statewide relative error 15.52%.
- Mean absolute error with subsampling: Florida 2020 raking 4% versus BISG 10%; North Carolina 2020 3% versus 7%; North Carolina 2010 3% versus 5%.
- In Florida 2020, BISG overestimates API by over 25% in counties with small Hispanic populations as stated, and AIAN by over 100%; raking recovers statewide totals exactly by construction but its county errors remain correlated with county population.
- Individual-level errors, Florida 2020 subsampling: l1 0.323 raking versus 0.327 BISG; negative log-likelihood 0.250 versus 0.257. North Carolina 2020 with calibration map: l1 0.354 raking versus 0.341 BISG.
- Kuiper miscalibration, Florida 2020 subsampled: Hispanic 0.0128 raking versus 0.0322 BISG; White 0.0112 versus 0.0371. North Carolina 2020 subsampled Black 0.0047 versus 0.0305. North Carolina 2020 calibration map AIAN 0.0019 raking versus 0.0018 BISG.

## Stated limitations
- Accuracy depends on the accuracy of the CPS and voter-file margins
- Race-by-geography margin of registered voters is unavailable, so it cannot be raked to
- Raking errors still correlate with county population; causes of correlation not investigated
- Only county geography and surname plus geolocation used; no first name, age, sex
- Validation only on the training population (registered voters in two states); transfer to other populations untested
- Medicare-BISG style models and finer geographies not compared

## Stated future work
- Combine with logistic-regression BISG variants and extra features (first name, sex)
- Rake on the logistic scale
- Adjust for train/test population differences
- Other application domains and finer geography

## Claims and support
BISG independence assumption causes systematic, same-signed county errors for minorities | application | Appendix A, Tables 1-2, Figures 3-5
Raking recovers the statewide race distribution and the surname-by-geography margin exactly | argument | Section 2, equation (3)
Raking solution is unique and minimizes KL divergence to BISG among margin-matching tables | citation | Bishop et al; Darroch and Ratcliff
Raking has lower mean absolute county error than BISG | application | Figures 1, 2, 9, 6, 8, 10
Raking is better calibrated than BISG | application | Figure 7, Table 7
Raking is more accurate at the individual level | none | Tables 3-5 show near ties and some losses for raking

## Reader notes
[reader note] Zero statewide mean error for raking is a property of the fitting (the race margin is an input), not evidence of accuracy; with the calibration-map design the margin used is the CPS one, so the zero is relative to a mapped target.
[reader note] The voter-file surname-by-geography margin comes from the same file that supplies the test labels, so raking uses the test population's own counts; the gain over BISG partly reflects using exact cell weights rather than a better race model.
[reader note] In the raked table, m_sgr / m_sg+ is BISG's P(r|s,g) tilted by exp(theta_r) and renormalised, because theta_sg cancels when normalising over race. Individual-level probabilities therefore change only by one global six-vector tilt, which fits the near-ties in Tables 3-5 (for example 0.323 versus 0.327). County gains come from reweighting by x_sg+, not from a new conditional model. This is a derivation by the reader.
[reader note] By the Pythagorean property of I-projections, if the target margins are exact then the true table lies in the constraint set and KL(truth, raked) is no larger than KL(truth, BISG). That explains the consistent negative log-likelihood gains, but the guarantee fails when the CPS margin is inexact, and l1 is not covered by it (North Carolina 2020 calibration map).
[reader note] No uncertainty is attached to any comparison: county errors, mean absolute errors and Kuiper statistics are single realisations, there is no resampling or interval, and the CPS margin has its own sampling error and known over-reporting that is not propagated.
[reader note] Subsampling the voter file to match CPS discards data and changes the test population; the two validation designs give different numbers, so the choice is a researcher degree of freedom. No multiplicity control over five groups, three state-years and several metrics.
[reader note] Table 2 BISG l1 for Florida (0.175) and Table 3 BISG l1 (0.327) differ greatly because the factors differ; the text should state that the gap between exact-factor and census-factor BISG is larger than the gap between BISG and raking.
[reader note] The introduction cites Hispanic and API undercount shares from Figure 3, but statewide Hispanic error is positive in Table 1; both can hold (many small counties under, a few large over), which shows that county counts and statewide totals tell different stories.
[reader note] Relevant known results: raking to inconsistent margins does not converge or converges to a boundary solution when cells are structurally zero (Bishop, Fienberg and Holland); ecological inference and misclassification-in-covariate bias for downstream disparity estimates (Chen et al. 2019; Kallus et al. 2022) are not addressed by better margins.
