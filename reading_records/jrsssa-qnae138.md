---
paper_id: jrsssa-qnae138
doi: 10.1093/jrsssa/qnae138
title: A Bayesian approach to model local and temporal heterogeneity in repeated cross-sectional health surveys
authors: ["Mattia Stival", "Lorenzo Schiavon", "Stefano Campostrini"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2402.19162
source_version: arXiv preprint (v2, submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (kernel definitions, Section S1 data sources, Figures S1-S4, Table S1, predictive checks in S4, code)", "Figures 1-8 are images; only captions and axis labels are in the text", "Several equations are garbled by extraction (e.g. the induced marginal prior sum in Section 4.2)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can repeated cross-sectional health surveillance data be modelled so that the effects of individual risk factors on several chronic diagnoses vary smoothly by birth cohort and by local health unit, with the local variation informed by external contextual information?

## Setup and estimand
Five binary diagnoses per respondent follow a multivariate logistic model whose linear predictor is B(location, cohort) x plus a scalar latent comorbidity propensity scaled by a loading vector. Targets are the regression coefficient matrix B (national mean B0, local deviations, cohort drift), local morbidity curves, odds ratios by local health unit, and the comorbidity association matrix. Cohort replaces interview year as the time axis (pseudo-panel).

## Data
PASSI (Italian BRFSS-type telephone surveillance system), monthly independent cross-sectional samples of adults aged 18 to 69, about 30,000 respondents per year; analysis uses 2008 to 2020, ages 51 to 62, birth cohorts 1956 to 1960, about 22 thousand respondents. Five diagnoses: diabetes, kidney failure, respiratory, cardiovascular, tumors. External local-health-unit data: altitude and population density, PM10 in 2021, and PASSI-derived aggregated habits. Access: PASSI microdata restricted (available from the national institute on request); external covariates public; code and a synthetic dataset in the Supplementary Material.

## Methods
Logit link, latent term gamma * epsilon_i with variance fixed at 1 and the first loading constrained positive. Coefficients follow a random walk across cohorts (collapsed to a linear trend because only five cohorts exist) with location-dependent Gaussian shifts. Location correlation is a convex combination of five kernels: region membership, spatial moving average on neighbours, and three exponential kernels from distances in geography, air pollution and aggregated habits. Shrinkage priors: over-parameterised gamma-weighted factorisation for the national matrix B0 (Ga(0.3, 0.6)), normal-gamma priors on local scales, Beta(2,2) on association parameters, Dirichlet(2,...,2) on kernel weights. Hamiltonian MCMC in Stan, 3000 iterations with 1500 discarded. Model comparison by LOO-IC and WAIC; posterior predictive checks of LHU prevalences.

## Assumptions (as stated or clearly required)
- Stationary sampling scheme across survey years (needed for the pseudo-panel)
- Non-stationary cohort effects are the main time confounder; period effects are not modelled
- Sampling weights are uninformative given covariates already in the predictor, so they are ignored
- Former smokers are treated like current smokers (claimed to give conservative smoking effects)
- Linear age effect on the logit scale over the narrow age range
- Linear drift of coefficients across cohorts
- Contextual kernels capture similarity between local health units
- Self-reported diagnoses are accurate

## Evaluation design
Application to PASSI only. Posterior predictive checks with Bayesian p-values by LHU (in the supplement). Comparison of the full model with four simpler versions using differences in LOO-IC and WAIC with standard errors, and run time per iteration. No simulation study and no held-out local health units or years.

## Key results (with numbers)
- LOO-IC difference relative to best (Full ST): Full NS 6.09 (4.25); Full NST 13.17 (7.89); IL 16.34 (12.11); FE 117.59 (26.80). WAIC differences 6.39, 13.99, 15.97 and 120.22 with the same standard errors.
- Seconds per iteration: about 73 (Full ST), about 64, about 57, about 56, about 40 (FE).
- Authors say the gain over models that already have local-temporal variation is not strong and run time may not be justified; run takes more than a day for 3000 iterations.
- Comorbidity: all loadings positive; posterior mean of gamma_j gamma_j' for cardiovascular and kidney failure 2.36 (1.9, 2.88); diabetes and kidney failure 2.08 (1.65, 2.54).
- Table 2 national effects, e.g. smoking on respiratory 0.61 (0.34, 0.8) and cardiovascular 0.56 (0.34, 0.82); age on diabetes 0.77 (0.16, 1.15) but on respiratory -0.53 (-0.87, -0.22); sex on tumors -1.05 (-1.33, -0.77).
- Economic-status odds ratios for respiratory diseases concentrate around 0.60 in all areas; diabetes shows more local heterogeneity.
- Entries of Lambda0 are generally larger than those of Lambda1, so cohort-to-cohort change is small except the age coefficient for tumors.

## Stated limitations
- Only five cohorts, so no definitive conclusion on technological and environmental change
- About 22 thousand respondents, small for local-level inference; small local health units rely on prior borrowing
- Heavy computation (more than a day for 3000 iterations)
- Sampling weights not used, so population aggregates are not covered
- Choice of exogenous information is crucial and only partly explored
- Data after COVID excluded

## Stated future work
- Sampling weights in Bayesian modelling for population aggregates
- Variational Bayes and an online monitoring filter
- Further exogenous information and other ways to include it, with domain experts

## Claims and support
- Cohort-based pseudo-panel reduces bias in the age effect relative to interview-year analyses | simulation (illustration on synthetic data, Figure 1) and argument | Section 1, 4.4
- Full model improves predictive capacity over simpler models | application | Table 1 (differences small relative to s.e. except FE)
- Model assumptions are not substantially violated | application | posterior predictive checks in the supplement (not seen)
- Weights can be ignored for coefficient inference | argument | Section 5
- Treating former smokers as smokers gives conservative smoking effects | argument | Section 2
- Exogenous contextual kernels explain local variation and make extra spatial structure unnecessary | application | Table 1 (Full NS vs Full ST)
- Cardiovascular morbidity compression and rising tumor diagnoses in northern regions | application | Figure 8

## Reader notes
[reader note] Age, cohort and interview year are perfectly collinear (period = cohort + age). Moving to cohort fixes the time axis but sets period effects to zero; the claimed bias reduction in the age effect rests on stationarity of the survey scheme and no period effects, which the data cannot test. With a linear cohort drift and a linear age term the classic age-period-cohort identification problem returns for any linear period trend (Holford 1983).
[reader note] Figure 1 is illustrated on synthetic data; there is no simulation study of parameter recovery for the latent comorbidity, the kernel weights or the random-walk scales, and no coverage check of the credible intervals.
[reader note] Table 1 differences for Full NS, Full NST and IL are 6.09 (4.25), 13.17 (7.89) and 16.34 (12.11), i.e. well under two standard errors for the first and about 1.3 to 1.7 s.e. for the others. The sentence that the additional structure enhances fit is therefore supported only against FE. LOO is pointwise over individuals, so it does not assess prediction for new local health units or new cohorts, yet the Discussion says out-of-sample predictions justify the model (Vehtari et al. 2017 caution that elpd differences with small s.e. ratios are unreliable).
[reader note] The text states 21 regions in the kernel (r = 1,...,21), while the same text says Italy has 20 regions; the extra one is presumably the split of Trento and Bolzano, but this is not explained.
[reader note] Air pollution is PM10 averaged in 2021, outside the 2008 to 2020 data window and after the exposure period of cohorts 1956 to 1960; it is a proxy at best and its time mismatch is untested.
[reader note] Diagnoses are self-reported ever-diagnosed; the authors themselves note that tumor results may reflect diagnostic awareness or overdiagnosis, so effects (education on tumors) are not effects on disease. Smoking effects are said to be conservative, but misclassification of former smokers only attenuates if the former-smoker risk lies between never and current smokers and nothing else differs; it ignores reverse causation (quit after diagnosis), which could push the bias in either direction.
[reader note] Weights are dropped because they are near one and functions of demographics in the predictor. This is valid for coefficients only if selection is ignorable given those covariates (Pfeffermann and Sverchkov); it does not cover the contextual kernels, interactions omitted from the predictor, or poststratified local prevalences. A reader using local morbidity curves for policy would need MRP-type poststratification (Gelman 2007).
[reader note] Identification of gamma relies on the fixed unit variance and sign constraint on the first loading; the other loadings are free, so the sign of the whole vector is anchored only by gamma_1, and weak data on one disease can make the comorbidity matrix hard to read. The pairwise gamma_j gamma_j' values are on the logit-latent scale and are not correlations, so the graph in Figure 4 should not be read as correlation strengths.
[reader note] Many local-by-covariate-by-disease credible intervals are displayed (Figures 7 and 8, Table S1) with no multiplicity control; shrinkage helps but the claim about specific named cities with highest increases is a selection of extremes among many.
[reader note] The reported time of about 73 seconds per iteration times 3000 iterations is consistent with the statement of more than a day; with 3000 iterations including 1500 warm-up, convergence diagnostics (R-hat, ESS) are not reported in the main text.
