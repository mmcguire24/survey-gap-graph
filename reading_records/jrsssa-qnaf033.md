---
paper_id: jrsssa-qnaf033
doi: 10.1093/jrsssa/qnaf033
title: Estimating racial and ethnic healthcare quality disparities using exploratory item response theory and latent class item response theory models
authors: ["Sharon-Lise T. Normand", "Katya Zelevinsky", "Marcela V. Horvitz-Lennon"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2305.02818
source_version: arXiv preprint (submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary tables 1-5 and supplementary figures 1-2 not in the text", "Figures 1 and 2 are only axis labels in the extraction", "some equations (1-2, 10-11, 16) are garbled in extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How can racial and ethnic differences in healthcare quality be estimated when quality is a latent, possibly multidimensional construct measured by many discrete metrics, and when patient health status differs across groups?

## Setup and estimand
Quality is a latent trait (or several) inferred from discrete quality metrics for each Medicaid beneficiary. The disparity is the minority versus White difference in latent quality (Normal trait model) or in latent class membership log odds (latent class model), after balancing health status by template matching. The Institute of Medicine definition excludes adjustment for socioeconomic differences.

## Data
Medicaid billing claims for beneficiaries aged 18 to 64 with schizophrenia in five U.S. states (California, Georgia, Michigan, Mississippi, New Jersey), index years 2010 to 2013, 12 months of follow-up; 93,311 persons (Black 41,297, Latinx 14,301, White 37,713); 23 quality metrics in Table 1. Matched template sample of 24,000 (8,000 per group). Access: restricted (purchase from CMS under a data use agreement).

## Methods
Exploratory unidimensional and multidimensional 2PL, graded and nominal IRT models with Normal latent traits (mirt, EM with quadrature, QMCEM above 3 traits), varimax rotation; latent class IRT models with 1 to 5 classes and 1 or 2 dimensions (MultiLCIRT), class number by AIC/BIC, dimension by BIC and likelihood ratio test; multinomial logit link from race and ethnicity to class probabilities; cardinality template matching (designmatch cardmatch) constraining covariate means; comparison with a standardized average-score linear regression.

## Assumptions (as stated or clearly required)
- Local independence of items given the latent trait
- Monotonicity of item response probabilities in the trait
- Normal latent trait (3a) or discrete latent classes (3b)
- Identification by fixing trait variance to 1 and mean to 0, or one discrimination to 1 and one difficulty to 0
- Observed covariates in claims data suffice to balance health status (no unmeasured confounding)
- Binary collapsing of items keeps the item meaning
- Quarterly psychosocial services is a valid criterion for quality

## Evaluation design
Application only. Normal trait fit via AIC, BIC, RMSEA (below 0.05 desirable), Q-Q plots and residual correlations; latent class fit via AIC, BIC and likelihood ratio test; validation by the held-out item 22 (quarterly psychosocial services); comparison of disparity estimates with the observed-score regression. No simulation.

## Key results (with numbers)
- Black, Latinx and White beneficiaries are 44%, 15% and 40% of the cohort; matched template sample has 24,000 persons
- Table 3 two-factor model on the 8 binary items: RMSEA 0.015 (one factor 0.026)
- Latent class fit, 8 binary items: BIC 131543.3 for 3 classes, AIC 131389.5 for 4 classes versus 131389.7 for 3 classes
- Two-dimensional 3-class model: -2LogL 340.9 on 1 dof; 4-class: 1178.3 on 1 dof, rejecting unidimensionality
- 3-class class probabilities 0.09, 0.26, 0.65; support points for ambulatory care -3.31, -4.28, -2.89 are not ordered
- Quarterly psychosocial services 39% in Class 1, 8% in Class 2, 55% in Class 3
- Observed score regression: Black -0.092 (se 0.020), Latinx 0.010 (se 0.020)
- 3-class latent model, Black vs White: 0.32 (se 0.074) for class 2 vs 1, -0.18 (se 0.064) for class 3 vs 1; Latinx vs White: 0.03 (se 0.073) and 0.07 (se 0.063)
- Normal latent trait model rejected because latent traits were non-normal, so no structural regression was fitted

## Stated limitations
- Support points for the ambulatory construct are not ordered and the class 2 location is imprecise
- Few quality items compared with education and health assessments
- Unmeasured confounding possible; sensitivity analysis for IRT with structural regression is not available
- No patient preference information
- Some metrics reflect patient behavior (adherence) rather than service quality
- Models remain parametric

## Stated future work
- More work needed on the ambulatory care quality construct
- Sensitivity analysis to unmeasured confounding in matched IRT analyses

## Claims and support
- Quality is multidimensional, unidimensionality rejected | application | Tables 3, 5
- Latent class IRT is a robust alternative when Normal traits fail | argument | Conclusions
- Black beneficiaries less likely to be in the highest quality class than White | application | Table 7
- No Latinx-White difference | application | Table 7
- Template matching removes parametric dependence and allows more confounders | argument | Conclusions
- Observed-score approach may bias disparities | argument | Introduction, no direct test
- Latent classes are valid quality measures | application | validation with item 22, only partly monotone

## Reader notes
- [reader note] Table 2 reports psychiatric disorders as 37 for White against 25 overall, 24 Black, 26 Latinx and 25 template; with White 40% of the cohort the overall figure cannot be 25 if White is 37, so one entry is likely a typo. Reporting problem.
- [reader note] Text says Black beneficiaries are 4/5 as likely to be in the highest versus lowest class; the Table 7 coefficient -0.18 gives an odds ratio near 0.84 (derived by reader), so 4/5 is a loose rounding.
- [reader note] The validation check is not monotone: psychosocial use is 8% in Class 2 against 39% in Class 1, which contradicts the claimed ordering of classes by quality. Together with unordered ambulatory support points, labelling classes as low, middle and high quality is not supported on the ambulatory dimension.
- [reader note] With two dimensions, classes are only partially ordered; a single 'highest quality class' needs both support points to be ordered. Class ordering is an identification problem, not only an estimation one.
- [reader note] The text says BIC chose 4 classes for the 2D model (Table 5) yet the 3-class model is used on the basis of item fit; the choice is a judgment, with no sensitivity of the disparity estimate to 4 classes reported.
- [reader note] Standard errors in Table 7 treat the matched sample as an iid sample; they ignore matching, the one-step latent class uncertainty is included but the matching and template sampling variability are not. Coverage is unknown. Matching on covariate means (cardinality matching) balances only marginal means, not joint distributions.
- [reader note] No multiplicity control across the two coefficients by two class contrasts, and no sampling-weight use although the cohort is a claims population from five states chosen for minority counts, so generalisation beyond them is not warranted.
- [reader note] Table 3 AIC is not comparable across the one-, two- and three-factor columns because categories were combined for some models (footnote), so the dimensionality choice there rests on RMSEA and interpretability.
- [reader note] Collapsing nominal and ordinal items to binary discards the information that motivated IRT over the score approach; the final 8 binary items with 2 traits leaves 3 and 5 items per trait, near the minimum for stable estimation (Bartolucci et al.).
- [reader note] Latent classes with covariates in a one-step model let race shape class definition; the three-step bias-corrected approach (Vermunt 2010) or a fixed-measurement-model check would test this.
