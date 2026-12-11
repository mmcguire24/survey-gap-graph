---
paper_id: jae-jae-70093
doi: 10.1002/jae.70093
title: Partial Identification of Population Average and Quantile Treatment Effects in Observational Data Under Sample Selection
authors: ["Dimitris Christelis", "Julian Messina"]
journal: Journal of Applied Econometrics
date: 2026-09-29 (online)
source_url: https://eprints.gla.ac.uk/396156/1/396156.pdf
source_version: submitted version, institutional repository (CC BY-NC-ND); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supporting Information appendices A.1-A.7 and B.1-B.4 (proofs, PISA-D evidence for MTR/SD, derivation of k) not in the text file", "Appendix Tables A.1 and A.2 (25th and 75th quantile results) not seen", "Footnote 18 is cut off at the end of the text", "Equations extracted with some garbled symbols; read against surrounding prose"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How large is the causal effect of maternal education on a child's math score in the whole population of 15-year-olds when treatment is not randomly assigned and the test sample leaves out children who dropped out or lag behind? Can bounds on average and quantile treatment effects be built that allow for both treatment selection and sample selection?

## Setup and estimand
Potential-outcome response functions y(d) with treatment d (three levels of maternal education), selection indicator S (takes the PISA test or not), outcome observed only if S=1, treatment possibly observed when S=0. The population mean and CDF of y(d) are split into selected and non-selected parts weighted by P(S=1) and P(S=0); each part is bounded under its own assumption set, and quantile bounds come from inverting the CDF bounds. Targets: ATE and alpha-QTE of moving from primary to tertiary maternal education.

## Data
- PISA 2015 Brazil: 17,984 children aged 15 tested at school; math score, mean 385.8, median 380.5, standard deviation 91.3; public (OECD)
- PNAD (Brazilian household survey) 2013-2015 pooled: 9712 children aged 15; gives selection indicator, maternal education, paternal education, car and computer ownership; public
- PISA for Development (Guatemala, Honduras, Paraguay) with in-school and out-of-school scores, used only to judge assumptions and choose k; public
- Replication data in the JAE Data Archive

## Methods
- Manski-type worst-case (NA) bounds on E[y(d)] and F[y(d)] with different infima and suprema in selected and non-selected subsamples (yINFN set to zero)
- Selected subsample: monotone treatment response (MTR), monotone treatment selection (MTS), both stated as stochastic dominance
- Non-selected subsample: MTR, stochastic dominance of selected over non-selected (SD), bounded variation (BV, lower bound of non-selected mean is k times that of the selected)
- Monotone instrumental variables (father's education; car and computer index)
- Propositions 1-4 and Lemma 1 give sharp quantile bounds; proofs in supplement
- Inference: Imbens-Manski CIs without MIV; bias-corrected percentile bootstrap (Kreider-Pepper correction) with MIV, 80 replications using PISA balanced replicate weights; PNAD not bootstrapped in main results

## Assumptions (as stated or clearly required)
- Potential outcomes bounded by observed min and max of the score (acknowledged as an assumption)
- MTR and MTS hold in the selected subsample; MTR holds in the non-selected subsample
- Selected children weakly dominate non-selected children in the score distribution at each treatment level (SD)
- Bounded variation with k = 0.62 chosen from external data
- Father's education and asset index are monotone instruments in the population
- Selection probabilities from PNAD (pooled over 2013-2015) carry over to the PISA population of 2015
- Selection into PISA in PNAD is correctly constructed from enrolment and grade

## Evaluation design
Empirical illustration only; no simulation. Bounds under growing assumption sets are compared with exogenous-treatment-and-random-selection (ETS) estimates and with bounds that ignore sample selection (Panel B).

## Key results (with numbers)
- Share of eligible 15-year-olds not in PISA: 13.9%; by maternal education 21% (primary), 7.7% (secondary), 4% (tertiary)
- ETS effect: 59.8 points at the mean, 62.7 at the median
- NA bounds on the ATE: -459.6 to 501.8; median: -741.9 to 741.9
- MTR+MTS with MTR+SD in non-selected, no MIV: 0.0 to 110.0 (mean), 0.0 to 78.2 (median)
- With MIV2 and BV: upper bound 38.6 (mean) and 30.7 (median), described as about 0.42 and 0.34 standard deviations; lower bounds 0.0
- Selected-only MTR+MTS+MIV2: 1.2 to 23.1 (mean), 2.6 to 20.7 (median)
- 10th quantile: upper bound stays large (37.5 at best with MIV2 and BV) against ETS 24.6; lower bound always 0.0
- 90th quantile: narrowest upper bound 45.1 against ETS 89.0
- Discussion says narrowest population upper bounds are about 0.48 (0.36) standard deviations at the mean (median)

## Stated limitations
Authors note that no-assumption bounds depend on observed score extremes, so the label is an abuse of language; MTR, SD and the MIV conditions are untestable for the non-selected group; Brazil non-selected outcomes are never observed so the support comes from PISA-D in other countries; population bounds are wide and cannot exclude a zero effect.

## Stated future work
Not stated explicitly.

## Claims and support
- Sharp bounds on population ATE and QTE under selection and treatment endogeneity | proof | Propositions 1-4, Lemma 1 (supplement)
- Bounds reduce to Manski 1994/1997, Pepper-Manski and Giustinelli bounds when P(S=1)=1 | proof | Section 2
- MTR and SD hold in non-selected samples | application | PISA-D evidence in supplement, three countries
- ETS overstates the effect of maternal education | application | Tables 1 and 2
- Sample selection widens the bounds and the population effect cannot be distinguished from zero | application | Table 1 Panel A vs Panel B
- Bias-corrected CIs are valid with MIV and PNAD error ignored | argument | Section 3.2, robustness check not shown

## Reader notes
- [reader note] The text says the narrowest bounds are 0.42 and 0.34 standard deviations for 38.6 and 30.7, but the Discussion says about 0.48 (0.36); the two do not match, and the Discussion figure seems to match no table entry.
- [reader note] The ETS comparison at the mean depends on BV with k=0.62: the MIV1 upper bound with SD is 86.0, above the ETS 59.8, and only BV brings it to 58.4. k is the most conservative of 48 estimates from other countries, so transport to Brazil and the set of 48 estimates (not independent) are untested.
- [reader note] Selection probabilities come from PNAD, a different survey with its own design, reference period (2013-2015 pooled for a 2015 test) and misclassification of grade eligibility, and are treated as known in the main results; the PISA balanced replicate weights do not capture that variance. The reported robustness bootstrap with 80 PNAD replicates is not shown.
- [reader note] Bootstrap CIs for MIV bounds use only 80 replicate-weight replicates, and percentile bootstrap for minimum/maximum functionals is not generally valid (non-differentiable); see Chernozhukov, Lee and Rosen 2013 and Stoye 2009 for the issue. Imbens-Manski intervals assume a superefficient or regular bound estimator and do not cover this multi-instrument case.
- [reader note] The quantile result (10th quantile lower bound not identified when P(S=0) exceeds 0.1) is an expected feature of worst-case quantile bounds; statements about the lower tail depend on yINFN=0, an arbitrary floor.
- [reader note] Whether the PISA two-stage cluster design and student weights are used in the point estimates is not described in the text; in survey terms the bounds are population functionals that need weights.
- [reader note] The method is a partial-identification treatment of unit nonresponse and coverage error; for survey work the analogue is Manski-type bounds on means and quantiles with a known response rate and monotone auxiliaries, with SD and BV as nonrespondent-vs-respondent restrictions (cf. Kreider-Pepper 2007 on nonresponse with misreporting).
