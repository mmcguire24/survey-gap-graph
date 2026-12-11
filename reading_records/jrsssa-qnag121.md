---
paper_id: jrsssa-qnag121
doi: 10.1093/jrsssa/qnag121
title: Measuring frailty in older adults: an indicator based on a super-classifier
authors: ["Sara Rebottini", "Margherita Silan", "Pietro Belloni"]
journal: JRSS A
date: 2026-11
source_url: https://arxiv.org/pdf/2506.22349
source_version: arXiv preprint v5 (submitted version, October 2026); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 2, 3 and S1 (only captions and axis text extracted)", "supplementary tables S1 to S16 are mostly numeric and were skimmed, not checked line by line", "Figure 1 equations garbled in extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can a single individual frailty score be built from administrative healthcare records by combining several outcome-specific logistic classifiers, weighting each by its sensitivity and specificity, while letting each outcome use its own small set of determinants?

## Setup and estimand
Frailty is treated as latent and defined operationally through exposure to six adverse events (death, maximum-priority emergency room access, hip fracture, hospitalisation, onset of disability, onset of dementia). For each outcome j a logistic classifier f_j(x) gives a predicted probability. The score is I = sum_j (f_j(x) - c_j) log alpha_j + log gamma_j, rescaled to (0,1) by min-max, where alpha_j = sens*spec/((1-sens)(1-spec)) and gamma_j = sens(1-sens)/(spec(1-spec)). It is derived as a Dawid-Skene style likelihood-ratio rule for a binary latent state under conditional independence of classifiers, then relaxed to continuous f_j by dropping the sign operators. Target: a ranking/stratification score for the population aged 65 and over, validated by AUC for each outcome.

## Data
Administrative healthcare data of ULSS6 Euganea (province of Padova, Italy), eight linked flows (regional registry, hospital discharges, ER admissions, psychiatry registry, home care, drug exemptions, pharmaceutical registry, dependent-elderly service). Two cohorts of residents aged 65 or over: 213689 (determinants 2016-2017, outcomes 2018) and 216757 (determinants 2017-2018, outcomes 2019). 75 candidate determinants and 9 outcomes, 6 outcomes used. Many people are in both cohorts. Individual-level data restricted (privacy); repository provides only model-predicted values, so selection and estimation steps are not reproducible.

## Methods
Determinant screening: drop 9 redundant variables, 19 with prevalence below 1 percent, and those with a significantly protective univariate odds ratio; sex always kept. Then XGBoost (stumps claimed) with 2000 iterations and an exact binomial test of split frequency against 1/P at 5 percent; lasso and random forest tried as alternatives. Outcome-specific logistic regressions fitted on 75 percent of the first cohort, each on an undersampled set with 20 percent positives. Variables with sign reversals or nonsignificant protective effects are removed after a collinearity diagnostic. Thresholds c_j, sensitivity and specificity come from 10-fold averaging over 500 candidate cut-offs in the estimation set. Score computed on the held-out test set and on the second cohort; benchmarks are an age-class indicator (Age-N) and the POSET index FI-POS.

## Assumptions (as stated or clearly required)
- Observations iid draws from a common marginal distribution of x
- Prediction errors of the m classifiers are conditionally independent given the latent state (Dawid-Skene)
- f_j is monotone non-decreasing in the covariates so the sign operators can be dropped
- Sensitivity and specificity measured against each observed outcome stand in for those against the latent state (needed, not stated)
- Administrative codes identify diseases and events without error (needed, not stated)
- Training cohort relationship carries over to later years and, prospectively, to other health authorities

## Evaluation design
Criterion validity by AUC against each of six outcomes: on the 2016-17 to 2018 test set; on the 2017-18 to 2019 cohort; on subsets of people present in both cohorts; and with the 2016-17 indicator applied to 2019 outcomes. Benchmarks Age-N and FI-POS on the same test set. Monotone growth of the score with number of outcomes (Figure 3). Dichotomised version assessed by F1 and false negative rate. Prevalence of determinants among false negatives checked with Wilson intervals. Residual clustering to check classifier independence. No confidence intervals on AUCs.

## Key results (with numbers)
- Table 2 parameters, death: c 0.196, sensitivity 0.793, specificity 0.800, AUC 0.868, alpha 15.324, gamma 1.026; hospitalization: sensitivity 0.581, specificity 0.699, AUC 0.691, alpha 3.220, gamma 1.157; hip fracture alpha 8.398, gamma 0.728.
- Indicator AUC on 2016-17 to 2018 test set: death 0.858, ER access 0.820, hip fracture 0.785, disability onset 0.760, dementia onset 0.818, hospitalisation 0.655.
- Second cohort (216757 observations): death 0.857, hip fracture 0.776, ER 0.828, hospitalisation 0.657, disability 0.807, dementia 0.823.
- Using the 2016-17 indicator for 2019 outcomes: death 0.832, ER 0.816, hip fracture 0.750, hospitalisation 0.642, disability 0.784, dementia 0.796.
- Benchmarks in Table 3 (same test set): Age-N AUC 0.779 for death and 0.590 for hospitalization; FI-POS 0.854 for death and 0.664 for hospitalization.
- Mean indicator 0.186 (women 0.197, men 0.172), variance 0.043, median 0.097; about half below 0.1.
- Dichotomised indicator, Table 4: F1 0.200 for death, 0.029 for hip fracture; FNR 0.205 for death, 0.585 for hospitalization, 0.628 for disability onset.
- Without sex the AUC is 0.857 for death and 0.654 for hospitalisation; hip fracture rises to 0.787.

## Stated limitations
- Hospitalisation is weakly predicted (AUC 0.655) because it has many causes unrelated to frailty
- Binomial test on split counts ignores the loss decrease at each split; very few determinants retained for hip fracture and dementia
- Age and sex included, so part of the score is non-modifiable demographic risk
- Single health authority; robustness on other data untested
- Weights alpha and gamma would need updating over time, raising dependence on the data used
- Survivor selection may flatten the score at many outcomes

## Stated future work
- Test the pipeline on administrative data from other health authorities and systems
- Update alpha and gamma yearly with new batches
- Use a selection method better suited to low-prevalence outcomes

## Claims and support
- The score predicts five of six outcomes with AUC between 0.760 and 0.858 | application | Table 3, Section 5
- Performance is comparable to FI-POS and above an age-only benchmark | application | Table 3, no intervals
- Classifier errors are conditionally independent | application | residual clustering, Figure S1; no formal test
- The combined classifier is more accurate than an individual classifier | argument | Section 3.3; not tested
- Performance is stable over time and under alternative validation subsets | application | Table 3 rows
- Binomial test on stump split counts identifies informative determinants | argument | Section 3.2 and S2; no simulation
- Score rises with number of adverse events | application | Figure 3

## Reader notes
- [reader note] Sensitivity and specificity in Equation (10) are defined against each classifier's own observed outcome y_j, but the likelihood is a Dawid-Skene model conditional on one latent binary state I. These are different quantities, and the derivation never links them. Different outcomes have prevalences and meanings (death versus hip fracture), so a single common latent class with conditionally independent classifiers is a strong, untested model.
- [reader note] Each logistic model is trained on a sample with 20 percent positives and the thresholds c_j (0.181 to 0.218 in Table 2) sit near that sampling fraction, which suggests c_j mostly reflects the undersampling. The score is linear in the uncalibrated probability f_j, so it depends on the arbitrary prior shift; a King-Zeng or intercept correction would change the combined ranking even though each single AUC is unchanged. The sign-dropping step in Equations (13) to (14) is a heuristic, not a consequence of the likelihood.
- [reader note] The paper says the super-classifier should classify more accurately than single classifiers. Table 2 shows classifier AUCs (death 0.868) that exceed the indicator AUCs for the same outcome (death 0.858), and similar for ER, hip fracture and dementia. The combination does not beat the outcome-specific model on its own outcome; its value is a single ranking, which is a different claim. Also the cross-validated parameters in Table 2 are computed on the estimation set, so they are not independent of the weights.
- [reader note] Section 4.2 contains an inconsistency: the supplement fixes max depth at 2 in Table S3 while the text relies on stumps (one split) so that selection of a null variable is independent across splits. With depth 2 and colsample by node, the Binomial(N_split, 1/P) null is not justified, and with thousands of splits the test rejects for tiny departures. No multiplicity correction is applied across 43 to 47 candidates per outcome; Ishwaran et al.'s null is for random forest, not boosting, where later trees fit residuals.
- [reader note] Screening out variables with a significantly protective univariate odds ratio, then removing variables with sign reversals in the multivariable model, selects on the sign of the estimated effect. This biases the retained set toward risk factors, yields post-selection p-values in Table 1 that are not valid, and is justified by interpretability, not by prediction.
- [reader note] Table 4 text says false negative rates are low and most errors are false positives, but FNR values are 0.585 for hospitalization and 0.628 for disability onset. F1 is described as the harmonic mean of sensitivity and specificity, but F1 is the harmonic mean of precision and recall; the tiny F1 of 0.029 for hip fracture points to very low precision. Section 6.1 says women more often have dementia onset, while Table 1 reports sex odds ratio 0.90 without significance for dementia.
- [reader note] Validation: the second cohort overlaps heavily with the first, the same health authority and coding are used, and no AUC confidence intervals or DeLong tests against FI-POS are reported, so differences of a few thousandths (death 0.858 versus 0.854) cannot be called better. FI-POS is higher for hospitalization (0.664 versus 0.655). The residual-clustering check does not test conditional independence given the latent state; marginal dependence between outcomes is expected under a common latent class. Death as competing risk for other outcomes is not handled.
- [reader note] The method is a naive Bayes or one-coin latent class aggregation (Dawid and Skene 1979; Parisi et al. 2014 spectral meta-learner). A joint latent class or IRT model on the six outcomes, estimated by EM, would test the independence and give uncertainty on the weights; a stacked logistic regression of a composite outcome on the six f_j is the standard alternative.
