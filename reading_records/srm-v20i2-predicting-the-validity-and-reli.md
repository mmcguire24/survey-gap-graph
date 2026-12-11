---
paper_id: srm-v20i2-predicting-the-validity-and-reli
doi: 10.31219/osf.io/hkngd
title: Predicting the Validity and Reliability of Survey Questions: An Update of the Prediction Algorithm in the Survey Quality Predictor
authors: ["Barbara Felderer", "Lydia Repke", "Wiebke Weber", "Jonas Schweisthal", "Ludwig Bothmann"]
journal: Survey Research Methods
date: 2026-08
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8453/7914
source_version: publisher version (open access, CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (scatter plots and importance plots) not visible in text", "Appendix Tables 5-7 (importance of all characteristics, summary statistics) not in text file", "Supplementary material not read"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Which machine-learning algorithm best predicts the reliability and validity coefficients of survey items from coded formal and linguistic item characteristics, for use in the new SQP 3.0?

## Setup and estimand
Items are attitudinal questions with reliability and validity coefficients estimated from MTMM experiments under the true-score MTMM model of Saris and Andrews (quality = reliability x validity). Target: predict each coefficient (bounded in zero to one) for a new item from its coded characteristics. Each coefficient has its own model.

## Data
6218 attitudinal items from MTMM experiments (mostly European Social Survey rounds 1 to 7), with TS-MTMM estimates recomputed by Revilla et al. (2021); 55 coded item characteristics (73 in total in the coding scheme, 20 to 60 coded per item), 173 variables after dummy coding; seven items dropped for missing values. Underlying database spans over 600 MTMM experiments, 56 core designs, up to 28 languages and 32 countries. Item database is open via sqp.gesis.org (public); the item-level file for the analysis was not inspected.

## Methods
Four learners: LASSO, elastic net, random forest, extreme gradient boosting. Tuning by grid search with 5-fold CV; generalisation error by nested resampling (inner 5-fold, outer 3-fold), MSE as criterion; mlr3 in R. Final random forests refit on all data; prediction intervals are the 25% to 75% quantile range of single-tree predictions; predictions outside zero to one are set to the bounds; permutation feature importance on the fitted forests.

## Assumptions (as stated or clearly required)
- Reliability and validity are meaningful for attitudes
- MTMM experiments are suitable for generating the estimates
- Memory effects between repeated measurements are negligible
- The SEM approach for TS-MTMM parameters is appropriate
- Outcome estimates are treated as exact (variance taken as zero)
- Items are exchangeable across experiments, countries and languages for CV purposes (implicit)

## Evaluation design
Out-of-sample MSE from nested CV for the four learners; final model fit and coverage of the interquartile prediction intervals evaluated on the training data; permutation importance for the 15 most important characteristics.

## Key results (with numbers)
- Reliability MSE: LASSO 0.00621, elastic net 0.00608, random forest 0.00461, extreme gradient boosting 0.00479
- Validity MSE: LASSO 0.00637, elastic net 0.00635, random forest 0.00459, extreme gradient boosting 0.00455
- Final random forests: R2 = 0.82 for reliability and R2 = 0.84 for validity; tuned MSE 0.00460 (reliability) and 0.00443 (validity)
- 94% of prediction intervals cover the MTMM estimate for reliability and 99% for validity
- Very low MTMM estimates are severely overestimated and some very high ones underestimated
- Domain and concept are the two most important characteristics for both coefficients; no layout characteristic is in the top 15

## Stated limitations
- Point estimates of reliability and validity used without their variance
- Only some characteristics were experimentally manipulated, others merely observed
- No causal interpretation of characteristic effects
- Most experiments are from the ESS, generalisation to other topics and designs unclear
- Predictions rest on formal and linguistic features without semantic understanding

## Stated future work
- Improve prediction of extreme items, e.g. by adding syntactic features, readability metrics or domain-specific characteristics

## Claims and support
- Tree ensembles clearly beat penalised regression for predicting reliability and validity | application | Table 3
- Random forest chosen because prediction intervals are available, performance similar to boosting | argument | Section 4
- Prediction intervals cover 94% (reliability) and 99% (validity) | application | Section 4.1, on the training data
- Domain and concept are the most influential characteristics | application | Fig. 3
- Overlapping important characteristics mean improving one quality dimension need not harm the other | argument | Section 5
- Predicted quality could be used to correct measurement error in substantive analyses | citation | Saris and Revilla 2016

## Reader notes
- [reader note] The 94% and 99% interval coverages are computed after the forests were refit on the whole data set, so they are in-sample; with R2 of 0.82 and 0.84 this is optimistic. Out-of-sample coverage is not reported.
- [reader note] The interquartile range of tree-level predictions describes spread among trees, not the conditional distribution of the target; a nominal 50% interval covering 94% to 99% shows that the interval is not calibrated in any probabilistic sense (compare quantile regression forests, Meinshausen 2006, and conformal prediction, Lei et al. 2018).
- [reader note] Random 5-fold and 3-fold CV over items ignores that items come in MTMM experiments with shared topic, country, language and design; correlated items across folds inflate accuracy. Grouped CV (leave-experiment-out) is the relevant check for the stated aim of predicting new items. Text and Table 4 differ slightly from Table 3 (0.00460 vs 0.00461 for reliability), presumably due to different tuning runs; not explained.
- [reader note] The outcome is itself an SEM estimate with sampling error; the MSE of 0.00461 includes that noise floor, and apparent failures on extreme items may partly be regression to the mean of noisy labels. The paper acknowledges the variance is set to zero but does not quantify it.
- [reader note] Permutation importance with 173 correlated dummies (e.g. fixed reference points bounded by number of categories) is biased toward correlated features (Strobl et al. 2008); also domain and concept are probably confounded with ESS round, country and experiment. The paper's inference that overlap of important features implies no trade-off between reliability and validity is not supported by importance, which gives magnitude not direction.
- [reader note] No difference tests or standard errors on the MSE gaps (random forest vs boosting) are given; the 3-fold outer CV gives few replicates. The choice of random forest rests on interval availability rather than accuracy, which is fine as practical but should be said explicitly.
- [reader note] Method has direct use in survey work only as a pretesting aid; the paper's fourth benefit (correcting measurement error using predicted quality) would propagate prediction error into corrected estimates, which is not analysed.
