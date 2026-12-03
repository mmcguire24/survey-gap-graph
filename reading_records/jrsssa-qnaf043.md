---
paper_id: jrsssa-qnaf043
doi: 10.1093/jrsssa/qnaf043
title: Bayesian unit-level models for longitudinal survey data under informative sampling: an analysis of expected job loss using the Household Pulse Survey
authors: ["Daniel Vedensky", "Paul A. Parker", "Scott H. Holan"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2304.07897
source_version: arXiv preprint v1 (submitted version, April 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendix with Gibbs sampler derivations is referenced but not in the text file", "Figures 1-8 are plots; only captions were seen, not plotted values", "Equations partly garbled by extraction (subscripts, tildes)", "Published JRSS A version may differ from this arXiv v1"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can unit-level small area models that use survey weights through a pseudo-likelihood be extended to longitudinal survey data (respondents re-interviewed up to three consecutive weeks), for both Gaussian and binary responses, and do they beat direct estimators and cross-sectional unit-level models?

## Setup and estimand
Finite population split into areas j (states) and times t. Target is the area-by-time population mean or proportion of a response, plus post-stratified estimates over sex by age by state by week cells. Sampling probabilities pi_it are known; the sample can be informative. Households are re-sampled for up to three weeks, giving within-respondent (longitudinal) correlation, distinct from weekly temporal correlation of area effects.

## Data
Household Pulse Survey phase 1 public-use microdata, U.S. Census Bureau, 12 weeks from April 23 to July 21, 2020, contiguous U.S. plus DC. Simulation populations: 729,219 values of weekly food spending (Gaussian, Box-Cox transformed) and 819,509 responses on expected household job loss (binary). Application: 1,065,430 responses and 844,547 unique respondents after item-nonresponse removal as printed (about seven thousand responses). Cell population sizes from the Current Population Survey. Case counts from New York Times via covdata. All public.

## Methods
Pseudo-likelihood (weights scaled to sum to the sample size each week) inside a Bayesian hierarchy. G-TULM: Gaussian, AR(1) within respondent (parameter rho) conditioning follow-up responses on the previous residual, area random effects following an AR(1) over time (parameter phi); Gibbs with a Metropolis step for rho. B-TULM: binomial pseudo-likelihood with logit link, same random-effect AR(1), within-respondent dependence handled through a three-level synthetic covariate (previous response yes, no, or not sampled); Polya-Gamma augmentation gives a full Gibbs sampler. Population predictions drawn at each MCMC iteration and aggregated. Baselines: direct Horvitz-Thompson estimates and cross-sectional pseudo-likelihood unit-level models fitted weekly (G-BULM, B-BULM). Vague priors: a = b = 1, sigma_beta^2 = 10^4.

## Assumptions (as stated or clearly required)
- Selection probabilities are known and the pseudo-likelihood with scaled weights yields a valid pseudo-posterior (Savitsky and Toth)
- Within-respondent dependence is AR(1) (Gaussian) or captured by a three-level lagged-response covariate (binary)
- Area effects follow a lag-1 AR process over weeks
- Unit nonresponse is handled entirely by the survey weights
- Covariates (sex, linear and quadratic age) plus area effects are enough for the mean model
- Population cell counts from the CPS are treated as known

## Evaluation design
Empirical simulation: treat the HPS respondents as a population, draw 100 Poisson PPS samples (Brewer et al.) with expected size 2% and size variable s_i = exp(.1 y_i + .2 w*_i), keep all weekly responses of sampled units. Compare MSE, absolute bias, 95% credible interval coverage and interval score (alpha = .05), averaged over areas, weeks and samples. Gibbs runs of 2,000 iterations (500 burn-in) Gaussian and 8,000 (1,000 burn-in) binary; convergence by visual trace plots on a random subset of parameters. Application: B-TULM on the full phase 1 data with 15,288 post-stratification domains, compared with direct estimates and illustrated against state COVID-19 case counts.

## Key results (with numbers)
- Gaussian simulation (Table 1): Direct MSE 11.14 x 10^-3, absolute bias 8.921 x 10^-3, coverage 89%, interval score 5.280 x 10^-1; G-BULM MSE 4.518 x 10^-3, bias 1.379 x 10^-2, coverage 96%, score 3.352 x 10^-1; G-TULM MSE 3.086 x 10^-3, bias 1.759 x 10^-2, coverage 95%, score 2.628 x 10^-1.
- Binary simulation (Table 2): Direct MSE 6.332 x 10^-3, bias 6.530 x 10^-3, coverage 96%, score 4.127 x 10^-1; B-BULM MSE 1.586 x 10^-3, bias 1.865 x 10^-2, coverage 99%, score 2.103 x 10^-1; B-TULM MSE 7.397 x 10^-4, bias 1.588 x 10^-2, coverage 98%, score 1.324 x 10^-1.
- The G-TULM to G-BULM MSE ratio is below one for all but a single state.
- In the application the ratio of B-TULM to direct standard errors does not exceed 0.3 for any area or time point.
- Direct estimates are noisy (for example near one for young men in Nebraska in week two); model estimates are smooth and generally do not exceed 0.5.
- High expected job loss in week 12 in California, Florida, Georgia, Indiana, Nevada and Texas, discussed against reopening and shutdown events.

## Stated limitations
- Only phase 1 design (re-selection up to three weeks) is handled; later HPS phases do not re-select respondents, so modifications are needed
- Multinomial and ordinal responses are not covered
- Other panel structures (SIPP, CPS, Monthly Retail Trade Survey) need adaptation

## Stated future work
- Extension to multinomial or ordinal responses
- Application to other longitudinal surveys
- Joint analysis of phase 1 with later phases

## Claims and support
- Pseudo-likelihood Bayesian longitudinal unit-level models can be fitted by efficient Gibbs samplers | argument | Section 2 and Appendix (Appendix not seen)
- G-TULM and B-TULM have lower MSE and interval score than baselines and direct estimators | simulation | Tables 1 and 2, Figures 1 to 4
- Direct estimator has the lowest bias, as expected from design unbiasedness | simulation | Tables 1 and 2
- Model-based estimates are more precise than direct estimates in the HPS application | application | Figures 5 to 7
- Models can be fitted on a laptop with moderate resources | none | Discussion, no timings reported
- Estimated expected job loss tracks COVID-19 events | application | Figure 8, narrative only

## Reader notes
[reader note] Table 2 caption says Gaussian response although the table is for the binary response; a reporting slip.
[reader note] In both simulations the TULM has larger absolute bias than the direct estimator and, for the Gaussian case, than G-BULM (1.759 x 10^-2 vs 1.379 x 10^-2); the text mentions bias only for the direct estimator. Bias-variance trade-off is not decomposed.
[reader note] Binary credible interval coverage is 98% and 99% for the models, i.e. over-coverage; the text calls this better predictive coverage via interval score, which rewards width. Over-coverage is not discussed.
[reader note] The interval score evaluates intervals for the finite-population mean against a truth that is itself the realised population, but the posterior predictive draws a fresh synthetic population; the interval covers the predicted finite-population mean, and the link to design-based inference is not shown.
[reader note] The simulation uses a single 2% PPS design with an informative size measure built from y and the weight; no sensitivity to the informativeness strength, sample fraction or number of samples (100) is explored, and no Monte Carlo standard errors are given for the tables.
[reader note] The pseudo-likelihood with weights scaled to sum to n_t treats weighted data as independent; for repeated responses of the same unit the weights are not independent across weeks, and the pseudo-posterior is known to give wrong-width intervals under clustering (Williams and Savitsky 2021 propose a sandwich-type adjustment). The paper does not adjust for this and the Gaussian AR(1) conditional likelihood weights follow-up terms by the current-week weight only.
[reader note] The binary model replaces the missing observation-error AR(1) with a lagged-response covariate; this is a Markov-type approximation. In post-stratification the population is treated as unsampled before week one, a modelling convention without validation.
[reader note] Unit nonresponse and attrition across the three-week panel are assumed handled by weights (A.ignorable style); selection into follow-up depends on prior participation and plausibly on the outcome, so the lagged covariate may itself be selected.
[reader note] Convergence is checked only by visual trace plots on a random subset of parameters; no R-hat or effective sample size is reported, and the 2,000-iteration Gaussian run is short for an AR(1) with a Metropolis step.
[reader note] The COVID events narrative in Section 4 includes a Florida record on July 26, which falls after the last data week (July 21); it cannot explain week 12 estimates. Text calls the age group both 18 to 25 and 17 to 25. The causal reading of Figure 8 is informal and untested.
[reader note] The application gives no validation against an external benchmark (e.g. BLS labour data) and no posterior predictive checks.
