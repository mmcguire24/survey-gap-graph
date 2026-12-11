---
paper_id: poq-nfab066
doi: 10.1093/poq/nfab066
title: How to Catch a Falsifier: Comparison of Statistical Detection Methods for Interviewer Falsification
authors: ["Silvia Schwanh\u00e4user", "Joseph W. Sakshaug", "Yuliya Kosyakova"]
journal: POQ
date: 2022-Spring
source_url: https://europepmc.org/article/PMC/8944307
source_version: publisher version (PMC open copy, publishedVersion)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 (dendrograms, cluster means, meta-indicator distribution) not in the text file", "Supplementary Material tables 1-2 and figure 1 (observed indicator values, indicator correlations, boxplot) not read", "equations 3-7 partly garbled in extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Which statistical methods and falsification indicators best identify interviewers who fabricated whole interviews, when the falsifiers are known? The paper compares cluster analysis with Ward and single linkage against a new summed-z-score 'meta-indicator', and compares single indicators by discriminant analysis.

## Setup and estimand
Unit of analysis is the interviewer. Interview-level indicators (32 in total: 21 person-level, 11 household-level) are averaged per interviewer, standardized across interviewers and signed so that positive means suspicious. A detection rule flags interviewers; performance is false-positive rate, false-negative rate, accuracy, error rate and Cohen's kappa against known falsifier status (3 falsifiers among 98 interviewers).

## Data
IAB-BAMF-SOEP Survey of Refugees in Germany, wave 1, version SOEP.v33: 3,554 households and 4,816 respondents, CAPI, June to December 2016, 98 interviewers with between one and 289 interviews. Sample from the Central Register of Foreigners. Household response rate (RR2) 48.7 percent. Verified falsifications by F1 (all interviews) and F2, F3 (second half of fieldwork, exact number unknown). Access: restricted (SOEP Research Data Center user contract); replication materials on OSF.

## Methods
- Euclidean distance on indicators; Ward linkage and single linkage; number of clusters chosen by dendrogram, Calinski-Harabasz and Duda-Hart indices
- Meta-indicator: z-score each indicator across interviewers, sum over indicators, flag above 1.75, 2.00 or 2.25 SD over the mean
- Leave-one-indicator-out robustness
- Linear discriminant analysis with 32 standardized indicators; canonical structure coefficients used to test the assumed direction of each indicator
- Four new indicators: provided email addresses, relative interview duration, record-linkage consent, interviewer's evaluation

## Assumptions (as stated or clearly required)
- Falsifiers behave rationally (save time, avoid suspicion), so each indicator has a known direction
- Falsifiers are a small minority of interviewers
- Interviewer-level means of indicators are comparable across interviewers regardless of workload
- Respondent mix and region do not drive indicator values (argued via exogenous dispersal policy)
- Known falsifier labels (F1, F2, F3) are complete and correct; honest interviewers contain no undetected falsifier
- No adjustment for area effects or household clustering

## Evaluation design
Single real data set with three known falsifiers. Detection results compared with known labels using Table 4 measures. Robustness by leaving out one of 32 indicators at a time. Discriminant analysis fitted with all 32 indicators on the same interviewers, falsifiers known, not used for detection.

## Key results (with numbers)
- Ward linkage 4-cluster solution (26, 42, 25 and 5 interviewers): false-positive rate 2.1%, false-negative rate 0.0%, accuracy 98.0%, error rate 2.0%, kappa 0.74; the small cluster holds F1, F2, F3 plus I62 and I70
- Single linkage: false-positive rate 3.2%, false-negative rate 0.0%, accuracy 97.0%, error rate 3.1%, kappa 0.65 (I62, I70, I88 falsely suspected)
- Meta-indicator at 1.75 and 2.00 SDs: false-positive rate 2.1%, false-negative rate 0.0%, accuracy 98.0%, kappa 0.74
- Meta-indicator at 2.25 SDs: false-negative rate 40.0%, accuracy 95.9%, error rate 4.1%, kappa 0.31 (F1 and F2 missed)
- Calinski-Harabasz suggests 2 clusters for Ward (90.27) and Duda-Hart suggests 4 (Je(2)/Je(1) 0.777, pseudo T-squared 6.60)
- Leave-one-out: clusters unchanged; meta-indicator at 2 SDs misses F1 or F2 for some omitted indicators; at 2.25 SDs F1 is flagged in only five (out of 32) reduced versions and F2 in nine
- Discriminant analysis: canonical correlation 0.757, Wilks' lambda 0.426, F 2.734 with 32 and 65 df; group centroids -6.461 (falsifiers) and 0.204 (nonfalsifiers)
- 27 of 32 indicators point in the assumed direction, including all 21 person-level ones and all new ones; five household-level indicators (BFL_H, DUR_H, RDUR_H, INR_H, ROUND_H) do not
- Largest standardized discriminant coefficients: DUR_P -12.030 and RDUR_P 10.608, with opposite signs because the two are correlated

## Stated limitations
- One data set; results may differ elsewhere
- Mostly complete falsifications, which are easier to detect than partial ones
- Methods applied only at the end of fieldwork, not in real time
- Cluster analysis needs many analyst decisions; both methods may fail if most interviewers falsify; meta-indicator hard to interpret with a small interviewer staff
- Respondent type or area could affect results (argued unlikely)

## Stated future work
- Evaluate on other data sets and thresholds for the meta-indicator
- Partial falsification
- Real-time use during fieldwork
- Machine-learning methods such as random forests and boosting

## Claims and support
- Multivariate methods identify all three confirmed falsifiers | application | Table 6, leave-one-out
- Ward linkage and meta-indicator perform about the same and slightly better than single linkage | application | Table 6
- Meta-indicator is simpler and gives less ambiguous results than cluster analysis, suitable for initial screening | argument | Discussion
- Most indicators, including all new ones, point in the assumed direction | application | Table 8 structure coefficients
- Time-related indicators are most important | application | Table 8 (but standardized and structure rankings disagree, see reader notes)
- Premature removal of suspected data without confirmation can cause serious bias | argument | Discussion, no analysis

## Reader notes
- [reader note] Table 6 false-negative rate of 40.0% at 2.25 SDs does not fit the text. Three falsifiers, two missed, gives 2/3 (my computation), and accuracy 95.9% matches 2 false positives plus 2 false negatives out of 98. The 40% looks like 2/(3+2), i.e. a wrong denominator in equation 4, so kappa 0.31 should also be rechecked.
- [reader note] The text says the 4-cluster solution has 26, 42, 25 and 5 interviewers 'rather than 68 and 30 interviews'; this should be interviewers. The single-linkage index discussion cites table 6 but means table 5. Table 1 gives 218 falsified household interviews for F1, the text says 217.
- [reader note] Evaluation is in-sample and tuned with knowledge of the truth: cluster count chosen by inspecting which cluster holds the falsifiers, thresholds 1.75/2/2.25 compared against known labels. With 3 positives among 98, one interviewer changes sensitivity by a third; no uncertainty is given for any accuracy or kappa value.
- [reader note] Interviewer means are averaged over between one and 289 interviews but standardized as if equally precise. Interviewers with fewer than five interviews are exactly the false positives (I62, I70, I88). A precision-weighted or shrinkage standardization (funnel-plot logic, Spiegelhalter 2005; empirical Bayes) would address this; so would interviewer-level intraclass correlation, which the paper ignores (A.independent_units).
- [reader note] Mean and SD for z-scores are computed over all interviewers including the falsifiers, so the meta-indicator is exposed to masking: the more falsifiers, the larger the SD and the harder the 2 SD rule. Median/MAD standardization (Rousseeuw and Croux 1993) is the standard remedy; the F1/F2 misses at 2.25 SDs are consistent with this.
- [reader note] A sum of 32 z-scores with unequal reliability and strong correlation (duration and relative duration, ERS and MRS) is not a calibrated null; the 2 SD rule has no stated false-alarm rate. Equal weights are a choice, and are not compared with the discriminant weights.
- [reader note] Discriminant analysis uses 32 predictors on 98 units with 3 positives; Table 8 coefficients such as -12.030 and 10.608 are classic collinearity artifacts, and the standardized and structure rankings disagree (DUR_P 1 vs 6, FILT_P 3 vs 27). The Wilks' lambda p-value is one-tailed and rests on normality, with no check. The claim that time indicators are most important depends on which ranking is read.
- [reader note] The directional test (27 of 32 in the assumed direction) has no sampling distribution: with three falsifiers, sign agreement for a correlated indicator is likely by chance for many indicators. A permutation null over falsifier labels would show this.
- [reader note] F2 and F3 fabricated only part of their interviews, so their interviewer means mix genuine and fabricated interviews; the label 'falsifier' is interviewer-level, and interview-level detection accuracy is not evaluated. Exogenous dispersal as a reason to ignore area effects does not remove interviewer-by-area confounding when workloads are regional.
- [reader note] Method has direct survey use (interviewer effects and quality control); no transfer from another field is needed.
