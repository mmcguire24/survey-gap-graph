---
paper_id: jrsssa-qnae131
doi: 10.1093/jrsssa/qnae131
title: Joint modelling of national cultures accounting for within and between-country heterogeneity
authors: ["Veronica Vinciotti", "Luca De Benedictis", "Ernst C. Wit"]
journal: JRSS A
date: 2025-10
source_url: https://arxiv.org/pdf/2311.14367
source_version: arXiv preprint v2 (submitted version, 21 Dec 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 (maps, heatmap, latent space plots, posterior densities of beta) are not readable from the text; only captions and the authors' description were seen", "no supplementary material or code seen", "equation (2) and the DIC formula are partly garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How heterogeneous are national cultures, measured as dependence networks among survey-based cultural traits, and can geographic and linguistic proximity explain that heterogeneity, once within-country composition (age, gender) is adjusted for?

## Setup and estimand
For each country k, ten ordinal traits follow a Gaussian copula graphical model with precision matrix Omega(k) and conditional independence graph G(k). Marginals are ordinal regressions on age and gender. The graphs of all countries are tied together by a latent probit random-graph model with country intercepts, proximity covariates (coefficient vector beta) and a 2-dimensional latent position c_k per country. Targets: country graphs, latent positions, and beta.

## Data
Joint EVS/WVS Wave 7 (2017-2021), 10 ordinal cultural traits (happiness, trust, respect for authority, petitions, importance of God, justification of homosexuality and abortion, national pride, post-materialism, obedience vs independence) for 84 of 90 countries, on average 1740 respondents per country; public. Respondent covariates age and gender from the same survey. Country-pair proximity from the CEPII gravity database (1/log distance between most populated cities, shared primary language, shared major language, same continent); public.

## Methods
Marginals fitted first by ordinal regression (R polr) to give truncation intervals; then Gibbs sampling of the latent probit network parameters, truncated Gaussian latent data, G-Wishart precision matrices, and birth-death MCMC for graphs. Priors N(0, 10) on alpha_k, c_k and beta; G-Wishart WG(3, I_p). Chain of 2 million iterations with the first 500k discarded. Model comparison by DIC over four random-graph specifications. Missing values handled by sampling the latent Gaussian data under missing-at-random.

## Assumptions (as stated or clearly required)
- Gaussian copula with a country-specific dependence structure that does not depend on age or gender
- Missing at random within country
- Ordinal traits comparable across countries (same question meaning)
- Respondents treated as independent and equally weighted (no survey weights or design effects discussed)
- Edge probabilities across countries follow the latent probit form, with pairwise proximities entering linearly
- Marginals are estimated in a first step and treated as fixed in the MCMC

## Evaluation design
Application to real data only. Posterior edge probabilities are displayed as a heatmap, the latent space is compared to World Bank regions and spoken languages, posterior distributions of beta are plotted, and four model variants are compared by DIC. No simulation study and no held-out validation.

## Key results (with numbers)
- 84 countries and p = 10 traits, with on average 1740 respondents per country.
- Missingness below 10% on average across traits, with exceptions of 50% for obedience vs independence in Cyprus and 52.5% for national pride in Andorra.
- Table 2 DIC: country intercepts only 3,116,506; intercepts plus latent space 3,115,201; intercepts plus proximity 3,095,245; intercepts plus proximity plus latent space 3,100,461. The proximity-only model is lowest.
- Posterior edge probabilities are mostly near 0 or 1; the homosexuality-abortion edge is present in all country networks.
- Geographic proximity and same continent show strong association with shared network structure, shared primary language plays a role, shared official language is not significant.
- Age is more strongly associated with traits than gender; mean respondent age is 57.7 in New Zealand and 30.7 in Kenya.
- In Hong Kong the correlation between the two justification traits is 0.38 for young, 0.49 for middle-aged and 0.42 for elderly respondents.

## Stated limitations
- No explicit limitations section in the paper.

## Stated future work
- Use all seven survey waves for a dynamic model of cultural change
- Add other surveys and other generative graph models

## Claims and support
Joint modelling of country graphs gives more accurate estimation than separate analyses | none | asserted in the conclusion, no simulation or comparison of accuracy
Latent space is informative when no drivers are included | application | DIC in Table 2, 3,115,201 against 3,116,506
Geography and language proximity explain much of the cultural network heterogeneity | application | DIC in Table 2 and beta posteriors in Figure 6, residual latent space in Figure 7
Adjusting marginals for age and gender is essential for comparison across countries | argument | Hong Kong example and distribution of age across countries; no sensitivity run without adjustment
Model handles missing data without imputation | argument | missing-at-random assumption stated, not tested
Cultural networks recovered with little uncertainty | application | heatmap of posterior edge probabilities near 0 or 1

## Reader notes
[reader note] The DIC formula in the text is D(theta-hat) + 2 Var(D); the standard Gelman et al. form is D(theta-hat) + 2 p_D with p_D = Var(D)/2, i.e. D(theta-hat) + Var(D). As printed it is internally inconsistent with the cited reference, so the Table 2 values may be on a different scale from standard DIC.
[reader note] Var(D) is computed on only 50 MCMC draws, so the penalty is noisy. The DIC gap between intercepts-only and intercepts-plus-latent-space is small relative to the totals, and no Monte Carlo error is given, so selecting the latent space model on this gap is not well supported.
[reader note] DIC is known to behave poorly for latent-variable and mixture models with posterior non-normality and focus ambiguity; the graph G and latent Gaussian data are augmented, so which likelihood (conditional or marginal) enters D is unclear.
[reader note] The text calls the full model (2) the one with proximity and latent space, but the lowest DIC is for proximity without latent space; the claim that the latent space becomes superfluous rests on a DIC difference and on visual comparison of Figure 7, not on a formal test.
[reader note] Marginals are fitted in a first plug-in step and fixed, so uncertainty in eta and gamma does not propagate to the graph posterior, contrary to the claim that the procedure fully accounts for uncertainty at all components.
[reader note] Equation (1) is written as F = eta + gamma x without a link function; presumably a probit link is used, but this is not stated.
[reader note] Equation (2) is an auto-probit conditional (pseudo-likelihood style) specification; compatibility of the full conditionals with a valid joint distribution over graphs is not discussed, and the regression on 1{G=1} minus 1{G=0} of other countries makes edges across countries mutually dependent.
[reader note] Pairwise proximity covariates between countries are not independent observations (84 countries give many non-independent pairs); posterior intervals for beta may be overconfident, though the model uses country-level latent structure only partly to absorb this.
[reader note] Survey weights, clustered sampling, and different fieldwork modes across the 84 countries are not discussed; age and gender are only two of the composition variables (education, urban residence are omitted), and age-gender adjustment of marginals does not correct nonresponse bias in the copula dependence.
[reader note] The text says missingness is under 10% on average, but two countries have about 50% on one trait; MAR in those cells is a strong assumption and a sensitivity analysis is absent. Also the survey covers 90 countries but 84 are used because of complete trait coverage, a selection that is not discussed.
[reader note] The cultural traits are ordinal with 2 to 10 categories; the Gaussian copula for discrete margins is only partially identified (rank-based latent correlation not point-identified for coarse categories, Fan et al. 2017 type results), which matters for the binary trust item.
[reader note] The claim that joint modelling increases accuracy is not backed by simulation. With a known data-generating graph, a small simulation would test it.
[reader note] The latent space is identified only up to rotation and reflection (and the inner-product form constrains scale); posterior means of c_k therefore need Procrustes alignment, which is not described.
