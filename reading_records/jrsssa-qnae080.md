---
paper_id: jrsssa-qnae080
doi: 10.1093/jrsssa/qnae080
title: Mapping socio-economic status using mixed data: a hierarchical Bayesian approach
authors: ["Gabrielle Virgili-Gervais", "Alexandra Mello Schmidt", "Honor Bixby", "Alicia Cavanaugh", "George Owusu", "Samuel Agyei-Mensah", "Brian E. Robinson", "Jill Baumgartner"]
journal: JRSS A
date: 2025-07
source_url: https://europepmc.org/article/PMC/7617442
source_version: publisher version (publishedVersion, hosted on PMC)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 and tables 1-2 not in the text (model comparison WAIC values, credible intervals, maps unseen)", "online supplementary material sections A-E (variable definitions, simulation details, ICAR results, trace plots) not available", "displayed equations are partly garbled by extraction; model structure reconstructed from the prose"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can a single socio-economic status (SES) index for small areas be estimated directly from household-level census records with mixed binary and continuous indicators, with spatial smoothing and uncertainty that reflects how many households each area has?

## Setup and estimand
Households j nested in enumeration areas i. A latent area score theta_i is the SES index. Each indicator k has a latent response equal to an area-specific intercept alpha_ik plus loading beta_k times theta_i plus noise. Continuous indicators are observed directly, binary ones through a probit threshold. Target: the vector of area-level indices theta (higher means lower SES by coding), plus item discrimination (beta) and difficulty (alpha) parameters.

## Data
Publicly available 10% sample of the 2010 Ghana census for the Greater Accra Metropolitan Area, formed by the Ghana Statistical Service by systematically taking every 10th respondent. 2,424 areas, 56,231 households, over 132,000 respondents. 20 household-level variables (5 continuous, 15 dichotomous), complete cases only. Area locations known, household locations within areas not. Access: public.

## Methods
Extension of Quinn (2004) and Schliep and Hoeting (2013) factor analysis for mixed data. Priors: proper CAR on theta with conditional variance fixed at 1 and spatial parameter uniform on (0, 1), or iid standard normal; hierarchical area-level difficulties alpha_ik normal around an overall alpha_k* with variance 1, or constant across areas; half-normal loadings; half-Cauchy error scale for continuous variables, fixed at one for binary. Posterior by Hamiltonian Monte Carlo (NUTS) in Stan. Four model variants compared by WAIC. Simulation study with 100 datasets per scenario.

## Assumptions (as stated or clearly required)
- Single latent factor drives all 20 indicators (unidimensional)
- Household errors independent across observations and areas given theta and alpha
- Continuous variables (after logging for illiteracy and unemployment) are normal
- Prior variance of theta fixed at 1 and variance of alpha_ik fixed at 1 for identification
- Loadings positive, so the sign is fixed
- Complete cases are representative; the 10% systematic sample is treated as ignorable
- Dichotomizations of categorical variables chosen by the authors are adequate

## Evaluation design
Simulation: 100 datasets per scenario, each built from 200 adjacent neighbourhoods of the Ghana data (5,195 observations), 15 binary and 5 continuous variables, true spatial parameter 0.9, true values taken from the fit to the full Ghana data; one MCMC chain of 10,000 iterations. Case study: two chains of 10,000 iterations, convergence by ESS, R-hat and trace plots, comparison by WAIC, Pearson residuals, comparison with known deprived and affluent areas and with earlier PCA and satellite based studies, and with factor analysis on aggregated data (Figure 7). Sensitivity: loadings only partly restricted, logit instead of probit link, ICAR prior.

## Key results (with numbers)
- Simulation: parameters recovered, credible intervals give coverage rates around 95%, but variables with low discrimination may be over-estimated.
- Simulation: p free variances for the hierarchical difficulty could not be estimated, so the variance is fixed at one; the CAR precision could not be estimated either.
- Case study: all parameters had R-hat less than 1.01 and ESS of at least 10,000.
- Best model by WAIC is the hierarchical intercept model with spatial prior on the index (HS).
- Spatial parameter estimated at 0.998 (sd = 0.001), so an ICAR prior is suggested.
- Moran statistics on area-level variables ranged from 0.02 to 0.33 with an average of 0.16; spatial independence rejected (p-values < 0.05) for all variables except unemployment.
- Illiteracy and persons per room best separate low and high SES areas among continuous variables; unemployment does not.
- Among binary variables, no flushable toilet (WC) and no indoor piped water have the highest slopes; not owning the house and monoparental households among the lowest.
- ICAR run: smallest ESS was 276; 44.5 h for two chains of 20,000 iterations each.
- Abstract and discussion name people per room, water piping and flushable toilets (the discussion also illiteracy) as the best discriminators.

## Stated limitations
- Dichotomization of categorical variables and the use of the median to split low and high SES were subjective choices
- Convergence under ICAR prior is slow; long chains are time-sensitive for 56 K observations
- Variables with low discrimination may be over-estimated
- Neighbourhood-level covariates (greenery, density, elevation, flood risk) not included

## Stated future work
- Add neighbourhood-level variables such as greenery index, population density, elevation and flood risk
- Consult specialists to better capture mid-income areas
- Run both proper CAR and ICAR priors and long chains for this class of models

## Claims and support
Model recovers latent parameters with near-nominal credible interval coverage | simulation | Section 2.3, Figure 1, supplement D
- Precision of the CAR prior and free variances of alpha cannot be estimated, so they must be fixed | simulation | Section 2.2 and 2.3
- Hierarchical-intercept spatial model fits best | application | WAIC, Table 2
- Index agrees with known deprived and affluent areas and earlier studies | application | Figure 5, discussion
- Hierarchical model improves on aggregated factor analysis by reflecting household counts in uncertainty | application | Figure 7
- Uniform or predefined variable weights could be misleading | argument | discussion
- Results insensitive to logit versus probit and to the sign constraint on loadings | application | stated, not shown

## Reader notes
[reader note] Abstract lists people per room, water piping and flushable toilets as best discriminators; Results name illiteracy first among continuous variables, then people per room; the Discussion lists illiteracy as well. The abstract omits illiteracy, so the text is internally inconsistent.
[reader note] The data are a systematic 10% sample of respondents; n_i is the sample count, not the census count, and no weights, design variance or finite-population view is used. Posterior width therefore reflects the sampled households only, and the claim of accounting for the number of households is relative to the sample.
[reader note] Complete-case only (item nonresponse ignored) with no check of how many records were dropped or whether missingness is related to SES.
[reader note] The spatial parameter estimated at 0.998 sits at the boundary of its U(0,1) prior, and the simulation used a true value of 0.9; recovery near the boundary was not shown in the text. With proper CAR conditional variance fixed at 1 the estimate is essentially ICAR, and the paper states the precision cannot be estimated, so smoothing strength is set by assumption.
[reader note] Alpha_ik variance fixed at 1 and theta variance fixed at 1 are identifying choices that also act as informative priors; the sensitivity of area ranks to these was not reported in the text. See Geweke and Zhou (1996) and Bollen on factor indeterminacy.
[reader note] Simulation uses one MCMC chain per dataset, true values from the fit to the same data, and only 200 neighbourhoods; coverage 'around 95%' is not given by parameter class, and no rank or MSE comparison against PCA, polychoric PCA or aggregated factor analysis is reported.
[reader note] WAIC compares models with different latent-level structure; with areas as the unit of prediction and hierarchical intercepts, pointwise WAIC at household level may favour flexible models. No cross-validation at the area level.
[reader note] Probit single-factor structure assumes local independence within households given theta, though household members of one area share unobserved neighbourhood traits beyond theta; residual correlation is not tested beyond Pearson residual inspection.
[reader note] The sentence about using a median to split low and high SES is unexplained in the text read (it seems to refer to the dichotomization of continuous or categorical variables); the claim is vague.
[reader note] Area counts: 2,424 areas with 56,231 households; the average sample per area is small, so area-level thetas for tiny areas are mostly prior-driven; shrinkage should be quantified.
