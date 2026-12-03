---
paper_id: jrsssa-qnae072
doi: 10.1093/jrsssa/qnae072
title: Receiver operating characteristic analysis for paired comparison data
authors: ["Ran Huo", "Mark E. Glickman"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2211.15622
source_version: arXiv preprint v1 (submitted version, 28 Nov 2022); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (ROC curves, Figures 1 and 3) seen only as extracted axis text", "some equations garbled by extraction (e.g. 4.9 and 4.10 radicals, Appendix B.2 inequality B.4)", "journal version not read; may differ from arXiv v1"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How can ROC curves and AUC be defined for paired comparison models (Bradley-Terry, Thurstone-Mosteller), where 'success' depends on which object is taken as reference, and what do they say about league parity?

## Setup and estimand
m teams with strengths mu_i; P(i beats j)=F(mu_i-mu_j) with F a symmetric CDF; no ties; games conditionally independent Bernoulli. Estimands are the true and limiting ROC curves and c-statistics under two labelings: winner versus loser (WL) and stronger-estimated-team-wins versus weaker-team-wins (SW).

## Data
Regular-season game results from shrpsports.com (public): MLB 2017 with 30 teams and 2430 games; NHL 2017-18 with 1271 games (text says '31 games' for teams, apparently a typo for teams); NFL 2017 with 256 games among 32 teams; NBA 2017-18 with 30 teams and 1230 games. Plus simulated data with 10 teams, n games per pair from 5 to 50 in steps of 5.

## Methods
Fit Bradley-Terry by MLE (Ford partition condition for existence). WL: each game recorded twice (winner as reference gives success, loser as reference gives failure), design matrix stacked as 2N rows; ROC knots from sorted predicted probabilities. SW: each game relabeled with the estimated stronger team as reference; success if the stronger team wins; ties in estimated strength split wins half-half. AUC equals Mann-Whitney statistic on predicted probabilities. Convergence is stated in an ROC metric d_{rho,z}. Closed-form identity linking the two c-statistics, an inequality between limiting versions, a standard error formula for the true WL c-statistic and a Taylor (delta-method) approximation for the true SW c-statistic.

## Assumptions (as stated or clearly required)
- Linear paired comparison model with correct F and no ties
- Games conditionally independent given p_ij
- Ford partition condition so the MLE exists and is unique
- For limiting results, fixed design ratios d_r and all counts n_ij going to infinity
- Equal n_ij=n for every pair in the comparison of limiting c-statistics
- Estimated ranking of pairwise probabilities equals the true ranking (distinct p) in the proof

## Evaluation design
Simulation with 10 teams comparing standard errors of true and estimated WL and SW c-statistics against n; application of Bradley-Terry plus both ROC analyses to four leagues; comparison with the relative standard deviation (RSD) of win percentages.

## Key results (with numbers)
- Identity (4.1): N^2 c_wl = 2 W (N-W) c_sw + W^2, with W the number of games won by the estimated stronger team
- Limiting WL c-statistic is at least the limiting SW c-statistic, equality only when all true strengths are equal (inequality 4.6)
- Simulation: standard errors of both c-statistics shrink at rate n^(-1/2)
- AUWLC and AUSWC: MLB 0.609 and 0.568; NHL 0.662 and 0.584; NBA 0.735 and 0.633; NFL 0.825 and 0.747
- MLB curves lie close to the diagonal; strongest predicted team (Cleveland Indians) won 63% of games versus 80% for Houston Rockets in the NBA
- Table 1 (ASD, ISD, RSD): MLB 0.071, 0.039, 1.812; NHL 0.100, 0.055, 1.819; NBA 0.149, 0.055, 2.699; NFL 0.200, 0.125, 1.601
- Table 2 standardized AUWLC, standardized AUSWC, RSD: MLB 1.387, 0.865, 1.812; NHL 1.467, 0.761, 1.819; NBA 2.128, 1.204, 2.699; NFL 1.300, 0.988, 1.601
- Authors conclude the NBA has the least parity of the four leagues

## Stated limitations
- Only binary outcomes considered; ties and three-class (ROC surface, VUS) left as extensions
- Exact standard errors of estimated c-statistics not derived (complicated by estimated probabilities); only true-c-statistic formulas and simulation
- SW ranking differs from RSD ranking and 'requires further analysis'

## Stated future work
- Extension to outcomes with ties (models with ties)
- ROC surfaces and volume under the surface for three-class outcomes

## Claims and support
- WL and SW ROC curves resolve the reference ambiguity of paired comparison coding | argument | Section 3.2-3.4
- Estimated ROC curves converge in probability to true and limiting ROC curves (Theorem 3.1) | proof | Appendix A
- c_wl and c_sw are linearly related (4.1) | proof | Appendix B.1
- Limiting WL c-statistic is at least the limiting SW c-statistic | proof | Appendix B.2 (m=2 analytic, m=3 via a plotted check, general m via piecewise-linear bound)
- Standard errors of c-statistics shrink at rate n^(-1/2) | simulation | Figure 1
- AUWLC exceeds AUSWC in all four leagues | application | Figure 2
- Standardized AUWLC gives the same parity ranking as RSD; NBA has least parity | application | Table 2

## Reader notes
- [reader note] ROC curves and c-statistics are computed on the same games used to fit mu; this in-sample AUC is optimistically biased, increasingly so when n_ij is small (NFL has 256 games among 32 teams, so most pairs never meet). No cross-validation or out-of-sample check is given.
- [reader note] Theorem 3.1 is stated for every epsilon with a single N*, but the proof needs epsilon below half the minimum gap between distinct true probabilities. If some pairs have equal true p (including the equal-strength null, where q=0.5 for all pairs) the ordering of estimated probabilities never stabilizes and the argument for equality of knots fails. Also the proof's inequality for the metric (A.1, A.5 constants) look inconsistent (A.5 states probability less than 1-epsilon/2 where the bound should be less than epsilon/2), and A.7 uses N6=max{N5,N6}.
- [reader note] The proof of (4.6) for m=3 relies on a plotted comparison (Figure 3) rather than an algebraic proof, and the closing sentence of B.2 states the result for the estimated statistics while (4.6) is about the limiting ones. The text also states a general-m bound with knots that I could not verify from the extraction.
- [reader note] Under symmetry of p-hat and 1-p-hat, WL c-statistic is at least 0.5 by construction and is a monotone transformation of the SW statistic through (4.1) given W; the two summarize largely the same information, so the claim of two distinct approaches is weaker than presented. WL also doubles the data and the Mann-Whitney pairs are strongly dependent, so standard U-statistic variance formulas do not apply directly.
- [reader note] No standard error or interval is given for any league AUC in Table 2 or Figure 2, yet league rankings (for example NHL versus MLB, 0.662 versus 0.609) are interpreted. Four leagues, each a single season, with unbalanced schedules: no multiplicity or sampling-variation control. Conditionally independent games with constant strengths ignores home advantage and within-season strength drift, both known in sports data.
- [reader note] The standardization (AUC minus 0.5, divided by 1/sqrt(G)) is ad hoc: the null sd of an in-sample AUC depends on m, the schedule and fitting optimism, not only on games per team G. The parity ranking from standardized AUSWC (0.865 for MLB, 0.761 for NHL) disagrees with RSD (1.812 versus 1.819) on MLB/NHL/NFL order, and the paper calls it 'slightly different'.
- [reader note] Text inconsistencies: the NHL sentence reads '31 games and 1271 game' (teams meant); the text says the AUWLC ranking matches the ASD ranking 'but not RSD', then says standardized AUWLC matches RSD; in the table, NFL standardization uses G=16, consistent with 1.300 from (0.825-0.5)/(1/sqrt(16)) only if computed that way (my check, not stated). The Appendix B.2 heading states the inequality for estimated quantities.
- [reader note] The SW construction conditions on estimated strength, so its TPR/FPR are random in definition (W-hat is random), and the Taylor approximation in (4.10) treats estimated moments of W as known, ignoring the dependence of W-hat on mu-hat. Related literature: AUC variance for Mann-Whitney (DeLong et al. 1988) and out-of-sample ranking accuracy for Bradley-Terry would apply.
