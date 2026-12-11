---
paper_id: srm-v20i2-estimating-reliability-in-cross
doi: 10.18148/srm/2026.v20i2.8525
title: Estimating Reliability in Cross-National Longitudinal Survey Measures
authors: ["Christopher Antoun", "Alexandru Cernat"]
journal: Survey Research Methods
date: 2026-08
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8525/7925
source_version: publisher version (CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (values read only from text)", "appendix tables A1 to A5 and supplementary material", "a garbled Fig. 8 axis label in the text file"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How reliable are frequently asked household-panel survey items, and does reliability differ by question content (factual vs self-assessment), country, calendar time, number of scale points, and reference period of self-rated health?

## Setup and estimand
Reliability per item, country and wave is the share of observed variance due to the latent trait, from a separate quasi-simplex (autoregressive latent trait plus random error) model per variable and country, fitted to five consecutive waves at a time. Reliability estimates are then used as outcomes in descriptive summaries and regressions.

## Data
Comparative Panel File (CPF): harmonized household panels from seven countries (HILDA, SOEP, RLMS, KLIPS, SHP, BHPS/UKHLS, PSID), 2001 to 2020, 6,849,480 observations from 341,506 unique respondents, adults 18 and over, annual waves except PSID biennial (10 waves). 14 indicators: 9 factual and 5 self-assessment items as listed in Table 2. Public access (cpfdata.com); analysis code on GitHub.

## Methods
Quasi-simplex model per variable and country on five-wave windows (2001 to 2005, 2006 to 2010 and so on) with error variance constrained equal over time; ML in lavaan with FIML under MAR; models with convergence problems or negative variances re-run with Bayesian estimation (blavaan). Second stage: bootstrapped confidence intervals for average reliability and linear regressions of the reliability estimates on content, country, variable, year, scale type and reference period, treating the estimates as fixed.

## Assumptions (as stated or clearly required)
- Equal random-error variance across waves within a window (Wiley and Wiley restriction)
- Trait follows a first-order autoregressive process; no correlated errors or memory effects across waves
- Missingness is MAR given the variables in each model (FIML); no survey weights used
- Continuous treatment of ordinal items; harmonized variables mean the same across countries
- Reliability estimates treated as known in the second-stage regressions

## Evaluation design
Descriptive averages with bootstrap intervals by variable and country; regression of reliability estimates on predictors; sensitivity analysis restricted to the five variables present in all countries; no simulation and no randomized comparison of wordings.

## Key results (with numbers)
• 291 models were run, five time points each; 49 did not converge or had negative variances and were re-run with Bayesian estimation; average RMSEA 0.028
- Overall reliability 0.885; household size and education close to 1; satisfaction with life and SRH about 0.70 to 0.85
- Predicted reliability close to 0.94 for factual and close to 0.77 for non-factual items, a difference of 0.17, about 18 percent
- Country averages (Table 3): USA 0.936, Germany 0.911, Australia 0.899, Switzerland 0.893, UK 0.868, Russia 0.859, South Korea 0.853; Russia and South Korea significantly lower in the regression
- Work hours per week ranged from 0.81 in Russia to 0.93 in Germany and Australia; satisfaction with work averaged 0.74
- No general trend over time; South Korea shows an upward trend, the UK a decrease after 2009
- Satisfaction items originally on 10-point scales about 0.81 versus about 0.75 for 5- or 7-point scales
- SRH asked about health in general 0.85 versus current health 0.81

## Stated limitations
- Data collection procedures differ across panels; differences may reflect culture, language, mode, sample design
- Reliability estimates are treated as fixed in the second stage, which may understate uncertainty
- Quasi-simplex model assumptions (reported as robust per Cernat and Sakshaug 2021)

## Stated future work
- Meta-analysis to isolate the effect of survey procedures on reliability
- Randomized experiments with repeated measurements on scale length and reference period
- Replication in multinational surveys with common procedures (ESS, ISSP, Afrobarometer, LSMS)

## Claims and support
Non-factual items about 18% less reliable than factual | application | Section 2.2, Table A2, Fig. 3
Reliability differs across countries, Russia and South Korea lowest | application | Table 3, Table A3, Fig. 4
Reliability does not rise over time except South Korea | application | Table A5, Figs 6 to 8
10-point original scales give higher reliability for satisfaction items | application | Fig. 9, Table A2
SRH about health in general more reliable than current health | application | Fig. 9, Table A2
Quasi-simplex model is robust | citation | Cernat and Sakshaug 2021
Levels generalize to cross-sectional surveys | argument | Discussion

## Reader notes
[reader note] Scale length is determined by country (5-point in USA, South Korea, Russia; 7-point in the UK; 10-point in Australia, Switzerland, Germany) and the reference period of SRH is likewise fixed within country, yet the regressions include country; the scale and wording effects are then aliased with country except through missing cells, so the 0.81 vs 0.75 and 0.85 vs 0.81 contrasts are not identified as causal wording effects.
[reader note] Recoding 5- or 7-point answers to a 10-point scale and fitting linear-Gaussian models is not neutral: coarser categorization mechanically lowers Pearson-type correlations (Bollen and Barb 1981), which would mimic lower reliability for short scales.
[reader note] Second-stage regressions use up to five window estimates per model as independent observations, ignoring their sampling error, serial overlap by variable and country, and the heavy clustering by variable; the stated standard errors are likely too small, as the authors partly concede.
[reader note] 49 of 291 models needed Bayesian re-estimation because of Heywood cases; priors can pull variances away from zero, which biases reliability toward the prior in exactly the low-reliability items that drive the content and country contrasts. Mixing ML and Bayesian estimates in one regression is not examined.
[reader note] The equal-error-variance restriction is untested here; with panel conditioning (the motivation for RQ2b) error variance may change over waves, and the quasi-simplex cannot separate unstable true change from random error under correlated error (Wiley and Wiley 1970; Coenders et al. 1999).
[reader note] No survey weights, no handling of attrition beyond FIML-MAR, and proxy respondents are eligible in some countries but not others; country differences in reliability are confounded with proxy rules, mode and attrition.
[reader note] Reporting: the text says Germany and Australia have the highest averages in the Discussion while Table 3 and Section 2.3 give the USA and Germany; the regression behind Fig. 8 is cited as Table A4 in the caption but Table A5 in the text; Table 3 n values sum to more than the 291 models times five estimates (derived by reader: 5820 versus 1455), so the unit of n is unclear. The appendix tables were not in the text file.
[reader note] Reliability is 'by wave' but the error variance is constant within a window, so within-window variation arises only from trait variance; calendar-time effects are thus mostly between-window.
[reader note] Transfer to survey work is direct: the quasi-simplex is used for item-level measurement quality in panels and could be carried into survey weighting and attrition settings.
