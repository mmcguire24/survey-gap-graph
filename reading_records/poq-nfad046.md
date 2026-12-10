---
paper_id: poq-nfad046
doi: 10.1093/poq/nfad046
title: Bias and Variance in Multiparty Election Polls
authors: ["Peter Selb", "Sina Chen", "John K\u00f6rtner", "Philipp Bosch"]
journal: POQ
date: 2023-Winter
source_url: https://kops.uni-konstanz.de/server/api/core/bitstreams/d23681c6-43c3-49cb-bc00-c4c4845d42a5/content
source_version: submitted version (author manuscript, KOPS repository); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-4 (plots)", "Supplementary Material (prior specification, regional and AfD results)", "equations partly garbled in extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can systematic (bias) and random (excess variance) errors in election polls be separated when there are several parties rather than two, and how large are they in German Bundestag polls?

## Setup and estimand
Each poll j reports vote shares for K parties (five major parties plus 'others', K=6) that sum to one. Targets: party-by-election average election-day bias, its absolute and relative (relbias) form, party-institute (house) effects, and total variance relative to the SRS variance. The election result is treated as the true population value.

## Data
5,240 national German polls from eight Bundestag elections, 1994-2021, scraped from wahlrecht.de and dawum.de (nine firms) plus earlier data shared by Jochen Gross; vote shares in percent; also 1,754 regional polls (71 Landtag elections) in the Supplementary Material. Replication data public (Harvard Dataverse DOI 10.7910/DVN/SRU6IT). Missing sample size imputed for 251 polls; 11 undated and 40 incomplete polls excluded.

## Methods
Hierarchical Bayesian model extending Shirani-Mehr et al. (2018): normal likelihood for each party's poll share around a normalised (inverse multinomial link) mean; log mean = log true vote share + party-election bias + party-institute effect + cubic B-spline time trend varying by party and election; variance = SRS multinomial variance plus a party-election deviation modelled on the log scale; multivariate normal priors on bias terms, hierarchical priors elsewhere (details in the Supplementary Material).

## Assumptions (as stated or clearly required)
- Election result is the true target of every poll in the cycle (no true opinion change after the poll beyond the spline trend)
- Spline trends and extrapolation to election day capture the shifts in mood
- Bias terms are multivariate normal and sum to zero across parties
- Excess variance is constant within party and election
- Redundant parametrisation with the last category fixed at 0 identifies parameters
- Published sample sizes are correct

## Evaluation design
Fit to all polls in each legislative period; posterior summaries of election-day bias, relbias, party-institute effects and variance ratios; comparison with Shirani-Mehr et al. (US) and Schnell and Noack (design effects). No simulation or out-of-sample check of the model is reported in the main text.

## Key results (with numbers)
- Average absolute election-day bias per party about 1.5 percentage points (abstract); by party: CDU/CSU 3.167, SPD 1.296, GRUENE 0.918, FDP 1.298, LINKE 0.938, Others 1.020
- Relbias: CDU/CSU 0.095, SPD 0.051, GRUENE 0.098, FDP 0.140, LINKE 0.147, Others 0.169
- Total variance: 0.029 (CDU/CSU), 0.032 (SPD), 0.013 (GRUENE), 0.008 (FDP), 0.005 (LINKE), 0.011 (Others) against SRS variance 0.013, 0.012, 0.006, 0.004, 0.004, 0.004
- Variance ratios 2.137, 2.627, 2.158, 2.120, 1.570, 3.101; average 2.3; Schnell and Noack design effects 1.4 to 2.0
- 2005 largest miss: all institutes overestimated CDU/CSU
- House effects weak relative to election-day bias; no clear mode pattern; common biases suggest industry-wide effects or herding

## Stated limitations
- Model is ad hoc relative to compositional data analysis
- Cannot directly assess design effects without individual-level data
- Past bias does not predict the size or direction of errors in current polls
- Smaller house effects of newer online institutes may be an artifact of smoothing
- 'Others' category composition varies by election

## Stated future work
- Add predictors at several levels to anticipate polling misses
- Include past errors in election forecasts

## Claims and support
Average absolute bias per party 0.9 to 3.2 points | application | Table 1, Fig. 2
Variance about twice SRS margin implies | application | Table 1, Fig. 4
Little evidence of house or mode effects | application | Fig. 3
Common biases indicate industry effects | argument | Fig. 3, conclusion
Model adapts Shirani-Mehr to multiparty and improves temporal flexibility | argument | Methods; splines claimed to improve fit dramatically, no fit statistics shown
Poll averaging cannot remove systematic error | argument | Conclusion

## Reader notes
[reader note] Text says 1,751 regional polls in the abstract and Data section but 1,754 in the introduction and Data Availability: reporting inconsistency.
[reader note] Text says 'slightly higher' than Schnell and Noack's design effects, while ratios in Table 1 include nonsampling variance; the ratio mixes design effect and excess nonsampling variance and is not a design effect.
[reader note] Units of the variances in Table 1 are not stated (percent versus proportion); the ratio of printed total to SRS variance does not always reproduce the printed ratio (rounding, or the ratio is a posterior mean of ratios).
[reader note] Bias is defined against the election result using extrapolation to election day; a late swing is thus counted as bias, and bias and spline trend are weakly separated, especially for the 135 polls of 1994. Sensitivity to spline knots (deciles) is untested.
[reader note] With 0.9 to 3.2 points, bias is estimated with posterior sd of 0.2 to 0.5, only 8 elections per party; hierarchical shrinkage of the party-election bias is not reported as a sensitivity analysis. No multiplicity or calibration check (posterior predictive, simulation recovery) is given.
[reader note] Ignored: polls are not independent across institutes (overlapping fieldwork, herding) and the model treats polls as independent given the mean; this likely understates the variance of bias estimates. Imputing sample size for 251 polls affects the SRS variance directly.
[reader note] The approach relates to the total survey error decomposition and to Xiao-Li Meng's (2018) data-defect correlation, which gives a bias-variance split for non-probability data and could benchmark the estimates.
