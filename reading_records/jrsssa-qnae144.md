---
paper_id: jrsssa-qnae144
doi: 10.1093/jrsssa/qnae144
title: Model determination for high-dimensional longitudinal data with missing observations: an application to microfinance data
authors: ["Lotta R\u00fcter", "Melanie Schienle"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2412.02440
source_version: arXiv preprint (submitted version, v1, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary material (Tables S2-S7, Section S1) not in the text file", "Figures 1-3 are images; only captions seen", "Appendix Tables 11-13 (MIRL comparisons) and the lasso comparison tables were only skimmed, not read line by line; some table columns are garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Which social and financial characteristics of microfinance institutions (MFIs) drive financial sustainability and outreach, when the covariate panel is high-dimensional, highly collinear, heavily but irregularly incomplete, and has unobserved institution effects?

## Setup and estimand
Linear fixed-effects panel model y_it = alpha_i + x_it'beta + eps_it with N = 213 MFIs, T = 6 and p = 136 candidate regressors, estimated on the within-transformed data. Targets are operational self-sufficiency (OSS), breadth of outreach log(NAB) and depth of outreach -log(ALBG). The estimand is the vector of selected linear associations (not causal effects); the paper itself says it identifies variables associated with success of established MFIs.

## Data
MIX Market (World Bank Data Catalog, posted 28 October 2019): inner join of the Financial Performance data set (USD) and the Social Performance data set; self-reported by MFIs. Balanced panel 2009-2014: 213 MFIs in 55 countries, 1278 MFI-year observations, 136 variables (105 financial, 31 social), only variables with under 50% missing kept. Only 58 of 1278 instances fully observed; 95.5% of instances incomplete, 13.7% of cells missing; missingness is nonmonotone. Comparison unbalanced panel 2007-2018: 1026 MFIs, 3846 observations, 177 complete. Access level: public (data and code on GitHub).

## Methods
aMIRL, an adaptation of the multiple imputation random lasso of Liu et al. (2016). Step 1: MICE imputation, M = 10 data sets, C = 20 cycles, RE-EM trees (random-effects regression trees) for continuous variables and classification trees for binary ones, then standardisation and within-transformation. Step 2: B = 100 panel bootstrap samples (resampling whole MFI series) per imputed set, lasso-OLS with lambda chosen by BIC, AIC or Mallows Cp, importance measure as average coefficient. Step 3: second lasso-OLS using floor(p/3) candidate variables drawn with probability proportional to importance, averaged to initial estimates. Step 4: stability selection over a lambda grid (K = 100, delta = 0.001) giving selection probabilities; the threshold is chosen by minimising average BIC across imputed sets. Significance from BCa bootstrap intervals (bcajack); post-selection fixed-effects quantile regressions at tau = 0.25, 0.5, 0.75.

## Assumptions (as stated or clearly required)
- Missing at random given observed data (MICE)
- Linear additive model with strictly exogenous errors and time-invariant heterogeneity captured by fixed effects
- Imputation model (trees plus Gaussian random effect) adequate for nonlinearities; MFIs absent from the estimation sample get random effect zero
- Balanced-panel MFIs (survivors for six years) are informative about the success factors studied
- Self-reported MIX data are accurate
- Selection by in-sample information criteria yields stable sets

## Evaluation design
Single empirical application with no simulation study. Comparison against lasso-OLS on mean-imputed within-transformed data, original MIRL (common intercept) on the balanced and unbalanced panels, correlation preservation check of imputed versus pairwise-complete data, an alternative outcome (-ALBG), and quantile regressions after selection. Goodness of fit judged by overall and within R2 averaged over imputed sets, compared with R2 values quoted from earlier MIX Market papers.

## Key results (with numbers)
- Overall R2 for OSS is 0.88, against 0.34 for Quayes (2015); the authors describe this as 0.54 higher (2.6 times).
- OSS models: Table 8 gives overall R2 0.878 (adjusted 0.853) for BIC and within R2 0.541 (adjusted 0.445); AIC overall 0.880 and within 0.547; final models contain 8 (BIC), 14 (AIC), 11 (Cp) variables.
- log(NAB): overall R2 0.979, within R2 0.529 (BIC), 28 variables under AIC. -log(ALBG): overall R2 0.975, within R2 0.432 (BIC), 25 variables under AIC.
- Largest OSS effects (AIC): Profit Margin 0.484, Financial Revenue/Assets 0.263, Operating Expense/Assets -0.229, Financial Expense/Assets -0.183, with selection probabilities 1.000, 0.972, 0.866, 0.982. % Staff: Managers -0.075.
- Breadth: # Personnel 0.270 (selection probability 0.998), Borrowers/Staff Member 0.229 (0.997), % Staff: Board Members -0.179 (0.992), Av. Loan Bal./GNI p. c. -0.201 (0.992).
- Depth: Borrowers/Staff Member 0.247 (0.995), Av. Salary/GNI p. c. -0.194 (0.982), Financial Expense/Assets -0.189 (0.987).
- Lasso-OLS gives much larger models with comparable or up to 13% (16%) smaller within (adjusted) R2; MIRL overall R2 is lower by up to 25%; for the unbalanced panel MIRL overall R2 is about 0.07 for OSS and 0.5 for -log(ALBG).
- Correlations of imputed data sets have standard deviations between 0 and 0.02; 0.65% of tree imputations of binary variables fell outside 0 to 1 and were truncated.
- Quantile regressions agree in sign with the mean effects in almost all cases.

## Stated limitations
- Unbalanced panels cannot be handled by aMIRL because within-transformation drops single-year MFIs and is unstable for short series
- Only established MFIs (at least six years of reporting) mainly in South America and Asia, so findings are associations for such MFIs and not for new ones
- Choice of M has no criterion beyond literature ranges
- Nonlinear effects and interactions among outcomes not modelled
- Variable selection for fixed-effects quantile regression is not solved

## Stated future work
- Nonlinear effects and simultaneous interactions between outcomes
- Variable selection for fixed-effects quantile regressions in panels (left to a separate statistical paper)

## Claims and support
aMIRL yields robust selection under high dimension, collinearity, missingness and fixed effects | application | Section 4.3 comparisons, no simulation
Staff structure is the main driver of social success | application | Tables 5, 6, 9, 10
Profitability is the main determinant of financial success | application | Tables 4 and 8
Financial sustainability and breadth of outreach can rise together, depth is mixed (mission drift) | application | Section 4.2
R2 far above earlier MIX Market studies | application | Sections 4.1 and 4.2, quoted R2 values from other papers
Imputation preserves the data's linear and nonlinear structure | application | Figure 3 correlations; nonlinear part by assertion
Effects significant at 1% by BCa bootstrap | application | Tables 4, 6, 8-10
Signs robust across the outcome distribution | application | post-selection quantile regressions
AIC/BIC/Cp results essentially the same | application | Tables 8-10 (BIC models are much smaller)

## Reader notes
[reader note] The headline comparison of overall R2 0.88 with 0.34 of Quayes (2015) is not like for like: with institution fixed effects the overall R2 absorbs the between-MFI variance, whereas the paper's own within R2 for OSS is 0.541 (0.547 for AIC); the comparison also pits in-sample fit after selecting among 136 variables with the AIC against pre-specified models. Higher in-sample R2 after data-driven selection is expected and is not evidence of better explanation.
[reader note] Significance claims use BCa intervals computed after selection and tuning on the same data; this ignores selection (post-selection inference problem, Leeb and Potscher 2005; Belloni-Chernozhukov-Hansen double selection or Lee et al. 2016 would be needed). Nothing is said about whether the bootstrap re-runs imputation and selection. Intervals are also not combined across imputations by Rubin's rules, and no multiplicity control is applied over roughly 136 variables times 3 outcomes times 3 criteria.
[reader note] Selection probability is defined as the maximum over the lambda grid of the selection frequency; Meinshausen and Buhlmann (2010) control false selections through the threshold and the per-family error bound, but here the threshold is the BIC minimiser, so no error control (expected false positives) is available. With p/3 random candidates and importance from the same data the procedure is not covered by their theory, and no simulation checks it.
[reader note] No simulation study at all: selection accuracy, bias from MAR violations, and the benefit of RE-EM imputation over MICE with other learners are asserted from one application. Without ground truth, claims of 'robust' selection rest on agreement with the authors' own variants (MIRL, lasso).
[reader note] MAR is assumed for a voluntary self-reported data base where missing items (e.g. social performance items) plausibly depend on the unobserved values; nonignorable missingness is not examined. A tipping-point (delta adjustment) analysis is the standard check. Also, imputing with tree predictions (conditional means) rather than draws understates imputation variance; the paper's M = 10 sets differ in correlations by at most 0.02, which suggests little between-imputation variability is generated.
[reader note] The balanced panel keeps 213 of 1026 MFIs (survivors with data in all six years, 75% sustainable, median over 25 million USD assets). This is a selected sample with survivorship and reporting selection; the paper acknowledges the population limitation but no weights or selection model are used, and the results are associations only, yet the text slides into advice ('MFIs should...').
[reader note] Inconsistencies in the text: Section 4.2 says personnel variables are selected with probability greater than 0.98 and have the largest effects, but Table 6 shows # Personnel at 0.836 and Table 5 shows Av. Salary at 0.757. Table 3 caption says all listed effects are at least 0.01 in absolute value and significant at 1%, but Table 9 flags several log(NAB) effects as insignificant (for example % GLP: Enterprise Finance in the BIC column) and Table 5's caption does not state 1% significance. Text says imputed variables are 'mostly the same' after tuning but BIC and AIC final model sizes differ by almost a factor of two (8 versus 14 for OSS), which sits oddly with 'the essence of the models is the same'.
[reader note] Estimating alpha_i by within transformation after imputing with random effects set to zero for MFIs with no observed value of that variable (Case 2) leaves those imputations at the global mean structure, and the standardisation and demeaning are done after imputation, so imputed values influence the fixed-effect estimates. The comparison against lasso after column-mean imputation is a weak baseline; a fair benchmark would be MICE with PMM or a Bayesian FE model with missing-data-integrated likelihood.
