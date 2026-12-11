---
paper_id: jae-jae-70087
doi: 10.1002/jae.70087
title: Small Area Consumption Estimates Combining Survey and Financial Footprints Data
authors: ["Peter Levell", "Lars P. Nesheim", "Gautam Vyas"]
journal: Journal of Applied Econometrics
date: 2026-11
source_url: https://ifs.org.uk/sites/default/files/2026-04/WP202625-Small-area-comsumption-estimates-combining-survey-and-financial-footprints-data.pdf
source_version: IFS working paper 26/25, April 2026 (not the journal version; published version may differ)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 4.1 to 4.9 (maps and plots) not visible in text", "appendix tables A.1 to A.3, B.2, B.3, B.7 and appendix figures not included in the text file", "garbled equation layout in Section 2 (reconstructed from context)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can area-level financial footprints data (bank account outflows, energy use) added to a nested-error small-area model improve estimates of average equivalised household consumption for local authority districts in Great Britain, and how do local rankings change across welfare-motivated consumption definitions and versus income?

## Setup and estimand
Target: area mean of equivalised household consumption (household consumption divided by an equivalence scale) for 367 local authority districts, 2018/2019. The 'population' is the pooled households of the large Annual Population Survey and the small budget survey (no census for that year). Consumption is observed only in the budget survey; covariates are household-level (both surveys) and area-level (bank and energy data). Three consumption concepts: excluding housing (C1), including housing with imputed owner-occupier rents (C2), and deflated by a local housing price Laspeyres index (C3), each tied to welfare under different mobility and amenity assumptions.

## Data
Living Costs and Food Survey (LCFS), pooled 2018 and 2019, 8,744 households after cleaning (top 1 percent trimmed), geocoded secure version; Annual Population Survey (APS) 2018 and 2019, around 387,000 households, no consumption; FINDS bank account data, average expenditure at MSOA level from approximately 1.2 million Natwest accounts, May-December 2019 (provided by data owner, restricted); average electricity use by postal outcode (public, DESNZ); Gross Disposable Household Income by local authority and Income IMD (public); ONS private rents index (public). Access: LCFS and APS via ONS Secure Research Service, FINDS shared with the authors.

## Methods
Empirical Best (EB) predictor of Molina and Rao under a nested error linear model for log consumption with household covariates X, area covariates Z and area random effect; Monte Carlo draws from the conditional lognormal to back-transform; synthetic linear regression estimator and direct sample mean as comparators; EB without Z (no bank data) as the key counterfactual. Model-based MSE by parametric bootstrap (population regenerated from fitted model); design-based MSE by repeated random split of the LCFS sample within areas with more than 20 households; standard errors from a separate bootstrap holding the estimated random effects fixed. Welfare motivation via money metric utility with homothetic preferences.

## Assumptions (as stated or clearly required)
- Nested error model for log consumption with normal area effects and normal individual errors is correct
- Within-area random sampling in the budget survey (direct estimator unbiased)
- Covariates X are observed identically in both surveys and the APS plus LCFS pool stands in for the population
- Homothetic preferences for the cost of living index; non-housing prices equal across areas for C3
- Imputed housing service flow model is correct for C2

## Evaluation design
Model-based simulation: B bootstrap populations drawn from the fitted model, estimators recomputed on the LCFS part, MSE averaged by area and across areas. Design-based check: split LCFS sample in half within areas of more than 20 households and compare estimates with the holdout mean. Area-level MSE split into variance and squared model bias. Comparison of EB rankings across C1 to C3 and against per-capita income, with percentile ratios and rank correlations.

## Key results (with numbers)
- Equivalised weekly deflated consumption (C3) ranges from £279 (Barking and Dagenham) to £478 (Chiltern), median £372.
- Including bank data cuts average model-based MSE by 9.2%; the introduction says the improvement averages 9% across all areas for C1 and C3.
- Design-based holdout version: bank data improves MSE by only 2.3% (areas above 20 households).
- Table 4.1 mean MSE, C3: sample size 30+: EB 150, EB without bank 166, LR 256, sample mean 762; 20-29: 211, 233, 305, 1297; under 20: 308, 339, 360, 3803.
- Table 4.1 C2: under 20: EB 697, EB without bank 721, LR 965, sample mean 4522.
- Sample mean has higher MSE than EB in every area; LR has larger absolute bias than EB in 222 out of 291 reported areas; sample mean more biased than EB in all but 5 areas.
- London is 24.8% above the Great Britain mean with housing included, 0.4% above excluding housing, 2.97% below when deflated.
- Tower Hamlets: 93rd percentile of income per capita, 2nd percentile of deflated consumption.
- Percentile ratios (richest vs poorest, 95:5, 90:10, 75:25): C1 2.07, 1.56, 1.44, 1.21; C2 2.78, 1.87, 1.67, 1.33; C3 1.72, 1.35, 1.27, 1.13; income per capita 16.18, 1.84, 1.65, 1.27.
- Likelihood ratio test rejects no area random effect with p-value below 0.001 for each measure.

## Stated limitations
- Confidence intervals can be wide; some estimates fall outside their bootstrap intervals because of bias; not suitable for exact rankings
- LCFS not representative of APS population within areas; own propensity weights did not fix small-area bias
- Bank data less informative for housing-related spending
- Income and consumption measures differ (per capita vs equivalised, survey undercoverage versus national accounts)
- Welfare interpretation requires a full spatial equilibrium model, left out; non-housing local prices assumed constant

## Stated future work
- Other financial footprints data (card transactions) and annual updating
- Full spatial equilibrium model to measure welfare with finite mobility costs

## Claims and support
EB improves on sample mean and regression-only estimator in MSE in all areas | simulation | Section 4.3, Table 4.1, Figures 4.6 to 4.8
Bank account data reduces MSE by 9.2% | simulation | Section 4.3 (model-based); only 2.3% in design-based check
EB estimator is optimal (minimum MSE) | citation | Molina and Rao 2010, valid only under the nested error model
Bank outflows are a highly significant predictor | application | Table A.3 (not seen)
London looks rich in nominal consumption but not when deflated | application | Section 4.1, Figure 4.4
Rankings of local authorities are sensitive to the measure and differ from income rankings | application | Sections 4.1 and 4.4, Figure 4.9, Table 4.2
Bootstrap standard errors give valid intervals | none | authors note estimates outside intervals

## Reader notes
[reader note] The model-based MSE bootstrap draws populations from the fitted nested error model and evaluates estimators under that same model, so the 9.2% gain is conditional on the model being correct; the design-based check gives 2.3% on a subset, a fourfold shrinkage that the abstract's 'substantially improves' does not reflect.
[reader note] The design-based check splits LCFS in half, so estimators use half the sample and the target is a noisy holdout mean of n/2 households; the squared deviation includes holdout sampling noise, which inflates all MSEs equally but compresses relative gains.
[reader note] Z (bank spending, May to December 2019, Natwest only, MSOA level) is not matched in time to the 2018/2019 target and the bank customer base is not representative; the model treats Z as exogenous area covariate and does not allow for measurement error in Z (Ybarra and Lohr 2008 show naive use of error-prone covariates biases and can erase efficiency gains).
[reader note] The introduction attributes the 9% average gain to C1 and C3 while Section 4.3 gives 9.2% for C3 and footnote 15 says gains are smaller for C2; Table 4.1 gives for C1 EB 187 vs 208 without bank data for sample size 30+, which is a larger relative reduction than C2 (236 vs 249). Reporting is consistent in direction but the percentage is reported for different aggregations (unweighted mean over areas) and not recomputed from Table 4.1 by bin.
[reader note] The introduction says the budget survey has an annual sample of 5,000 households while 8,744 households are used over two years; the paper is also not clear whether the 367 areas all have positive LCFS counts (291 areas reported, areas below 10 households omitted for disclosure), so MSE comparisons exclude exactly the areas where synthetic prediction matters most.
[reader note] Standard errors condition on estimated area effects (û_a fixed) and ignore parameter estimation uncertainty in beta, pi and the variance components; this explains intervals that miss the estimates. Molina and Rao's parametric bootstrap MSE already provides a correct alternative and is used elsewhere in the paper but not for the published intervals.
[reader note] The nested error model with design weights ignored is not design-consistent under informative sampling (Pfeffermann and Sverchkov 2007); the authors' own finding of nonzero area-level bias of the sample mean indicates the LCFS is not self-weighting within areas, and the EB shrinks toward a biased direct mean.
[reader note] The 'population' is the union of APS and LCFS households, so N_a is a sample count, not a population count; the area mean is therefore a mean over that pool, and the sampling fraction n_a/N_a is defined on a mixture of two designs with different weights.
[reader note] The area MSE comparison averages squared errors in raw pound units; with a lognormal back-transformation the EB predictor is sensitive to the normality of both error terms, and no residual diagnostic or posterior predictive check is reported in the text. No multiplicity or rank-uncertainty control is given for statements about rankings (Tower Hamlets at the 2nd percentile) although intervals are wide; rank confidence sets (Mogstad et al. 2024) are the standard tool.
[reader note] The income comparison mixes per capita GDHI with equivalised household consumption; the percentile ratio comparison therefore partly reflects scale differences, as the authors acknowledge.
