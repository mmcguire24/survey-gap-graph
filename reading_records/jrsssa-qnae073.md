---
paper_id: jrsssa-qnae073
doi: 10.1093/jrsssa/qnae073
title: Improving instrumental variable estimators with poststratification
authors: ["Nicole E. Pashley", "Luke Keele", "Luke W. Miratrix"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2303.10016
source_version: arXiv preprint (v3, 28 Jun 2024, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Materials B to E (proofs, CLT conditions C.1-C.5, bias derivations D.1-D.2, extra simulations E.3 and E.5) are cited but not in the text file", "Figures 1-5 are only available as extracted axis labels and captions; plotted values not readable", "Several displayed equations (Assumption 2.3, asymptotic variance expressions) are garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can post-stratifying a randomized experiment with noncompliance on baseline covariates that predict compliance type (and possibly outcome) make instrumental variable estimates of the complier average causal effect more precise, less biased and better calibrated, when the instrument is weak (low complier share)?

## Setup and estimand
Finite-population Neyman framework with N units, randomized assignment Z, treatment received D, SUTVA, exclusion restriction, relevance and monotonicity (no defiers). Estimand: complier average causal effect (CACE), with ITT = pi_c times CACE. Randomness comes only from assignment. Estimators: usual IV ratio of ITT estimate to compliance estimate; IV-within (stratum-specific IV estimates averaged with weights proportional to estimated complier counts, dropping strata with zero estimated compliers); IV-across (ratio of post-stratified ITT and post-stratified compliance estimates); Drop-Small-Strata (DSS, threshold such as 2%), Drop-Small-F (DSF, drops strata with F below 10), DSS0 (drops strata with non-positive estimated compliance), and precision-weighted IV (PWIV).

## Data
Simulation: 432 scenarios from four strata, N of 500, 1000 or 2000, complier share 5%, 7.5% or 10%, one- or two-sided noncompliance, covariate predictive of compliance or not, of outcome or not, never-taker mean below/equal/above, constant or heterogeneous effects; 30% assigned to treatment. Application 1: New Haven 1998 get-out-the-vote experiment (Gerber and Green 2000), door-to-door canvassing, 23,450 households, 17 strata from age quartile, 1996 vote and household size; public replication data (version of Bowers et al. 2008). Application 2: Green et al. (2003) multi-city canvassing experiment, 8,580 assigned treatment and 10,081 control, 150 turfs as strata, 18,661 voters in analysis; public replication data. Code at github.com/lmiratrix/poststratIV.

## Methods
Finite-population CLT and delta method (Li and Ding 2017, Schochet 2023, Pashley 2022) give asymptotic variance of the IV and post-stratified IV estimators; Lemma 3.1 (IV-across equals two-stage weighted least squares), Lemma 3.2 (IV-within equals IV-across when no estimated compliance is zero); bias expressions for one-sided and two-sided noncompliance; Bloom (denominator fixed) and delta-method standard errors; Monte Carlo simulation with winsorizing at 10 standard deviations; two re-analyses.

## Assumptions (as stated or clearly required)
- SUTVA (no interference, one version of treatment)
- Complete randomization with fixed treated share p
- Exclusion restriction, relevance, monotonicity
- Regularity conditions for finite-population CLTs (Assumptions 2.3 to 2.5, C.1 to C.5)
- At least two treated and two control units per kept stratum
- Stratifying covariates are baseline and chosen before looking at the estimation data (prior study, subject knowledge or sample splitting)
- Dropping strata shifts the estimand unless complier effects are homogeneous across strata

## Evaluation design
Monte Carlo comparison of unstratified IV, IV-across, 2SLS with strata as covariate, IV-within, DSS0, PWIV, DSF and an oracle difference in means among known compliers, on absolute bias, true SE, RMSE and calibration of Bloom and delta standard errors; a second simulation holds compliance at 15% while the R2 of compliance on strata rises from none to perfect, with CACE of 0 in the lowest stratum and 4 sigma in the fourth; two empirical re-analyses.

## Key results (with numbers)
- IV-across and 2SLS perform essentially alike and gain almost nothing from compliance-predictive covariates, even at near 100% R2.
- IV-within RMSE can easily be more than 30% smaller than IV-across, with a 13% average reduction across all scenarios; one or more strata had zero estimated compliers about half of the time.
- Dropped trials were less than a tenth of a percent except DSF (near 31%); a bit over 1% of estimates were winsorized for 2SLS, IV-across and baseline, around 0.75% for IV-within.
- Standard errors: in two-sided noncompliance about 5% of trials winsorized; delta SEs can be 15% or more too high at N = 500 under one-sided noncompliance, and average SE regularly 3 or 4 times too large under two-sided; around 20% of SEs winsorized in some scenarios.
- Footnote example: estimated complier rate 51/76 - 104/155 is 8.5x10^-5, giving a CACE estimate 11,780 times the ITT estimate for that stratum.
- New Haven (Table 1): unstratified CACE 0.084, SE 0.0275; IV-within, IV-across, DSS (2%) and DSF CACE 0.095, SE 0.0238 (86.2% of unstratified); PWIV CACE 0.092, SE 0.0226 (82.0%); text reports approximately 14% SE reduction and 18% for PWIV; compliance rates across strata about 16% to 43%.
- Green et al. 2003 (Table 2): unstratified CACE 0.082, SE 0.0228; IV-within, IV-across, DSS 0.055, SE 0.0219 (96.0%); PWIV 0.042, SE 0.0197 (86.1%); DSF 0.047, SE 0.0222 (97.1%) with n of 16,010 instead of 18,661; compliance rates by turf 5% to 69%.

## Stated limitations
- Results concern complier effects and become more local when strata are dropped or down-weighted
- Dropping or down-weighting introduces bias unless effects are homogeneous across strata
- Delta and Bloom standard errors are unreliable with weak instruments, especially under two-sided noncompliance
- Covariates must be fixed before seeing data; consequences of violating this are left to future work
- Sample splitting to select covariates not investigated
- Time-varying exposure not handled
- Post-stratification can amplify bias if the exclusion restriction fails (Supplement E.5)

## Stated future work
- Practical consequences of choosing stratifying covariates from the estimation data
- Detailed study of sample-splitting (cross-fitting) schemes
- Time-varying exposure
- Building post-stratification variables into the design of future get-out-the-vote trials

## Claims and support
- Post-stratifying on complier-predictive covariates gives little gain for IV-across and 2SLS | proof (Lemma 3.2) plus simulation | Section 3, Figure 5
- IV-across equals weighted two-stage least squares and IV-within when no stratum has zero estimated compliers | proof | Lemmas 3.1 and 3.2, Supplement B
- Asymptotic variance of post-stratified IV | proof | Theorem 3.1, Supplement C
- Post-stratification reduces ratio-estimator bias by reducing var of the compliance estimate | argument (Taylor approximation) | Section 4.2, Supplement D
- IV-within beats IV-across and dropping or down-weighting adds precision at a small bias cost | simulation | Section 6, Figures 1 to 5
- Delta SEs are poorly calibrated, Bloom SEs decent | simulation | Figure 4
- Precision gains of about 14% SE in New Haven, about 4% in Green et al. | application | Tables 1 and 2
- Bias from exclusion violations is attenuated in complier-rich strata | simulation in supplement, argument | Section 5
- Stratifying on a covariate unrelated to outcome and compliance does not hurt precision | simulation (supplement), citation | Section 6.2

## Reader notes
[reader note] Table 1 prints IV-within SE 0.0238 against unstratified 0.0275 as 86.2 percent; the ratio of the printed SEs is nearer 86.5 percent, and the DSF row in Table 2 shows 97.1 against a ratio of printed SEs near 97.4. Rounding of SEs likely explains it, but the table is not exactly reproducible from its own entries (P.reporting).
[reader note] The text says stratified Table 2 estimates are 'between 4 and 5%' and 'nearly 50% smaller' than 8%, yet the unstratified and stratified point estimates differ by about 3 SE units of the stratified estimate; the paper does not discuss whether this shift reflects the estimand change from dropping or reweighting strata or only noise. IV-within, IV-across and DSS are identical here, so the shift comes from stratified weighting itself, which is a notable discrepancy for a method claimed to target the same CACE.
[reader note] Section 6.1.1 describes a ratio of 75 percent as a 25 percent variance reduction, but the figure compares standard errors elsewhere in the text; the scale (variance or SE) is ambiguous.
[reader note] Winsorizing estimates and SEs at 10 standard deviations, and discarding undefined trials (31% for DSF), conditions the evaluation on events correlated with performance; RMSE and calibration of estimators with heavy tails (ratio estimators with no finite moments, cf. Fieller and the weak-instrument literature, Staiger and Stock 1997) are partly determined by the truncation rule. Report medians, coverage and Anderson-Rubin or Fieller intervals instead.
[reader note] No coverage of confidence intervals is reported, only SE calibration; with strata dropped by a data-dependent rule the nominal intervals ignore selection of strata, so conditional coverage is untested.
[reader note] Data-dependent dropping (thresholds on estimated compliance in the estimating sample) makes the target a random reweighted CACE; Lemma 3.2 shows IV-across equals a ratio of post-stratified ITT to compliance, so any gain from IV-within comes from the selection rule, not from the covariate, consistent with the simulations where uninformative covariates still helped. This resembles the conditioning-on-first-stage-strength problem (Andrews, Stock, Sun 2019) and pre-test bias.
[reader note] Under one-sided noncompliance the compliance estimate is taken from the treated arm only, so stratum dropping is asymmetric, as the authors note; unbiasedness of IV-within for the kept-strata CACE then needs conditioning arguments that are not proved in the text.
[reader note] Only four strata in the main simulation and two real applications; no multiplicity or specification-search control for choosing DSS thresholds (2%) or F cutoff of 10, which the authors recommend pre-registering.
[reader note] SUTVA is invoked for households; in the multi-city canvassing experiment, spillovers within household or turf would affect exclusion and independence (A.independent_units).
