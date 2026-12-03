---
paper_id: jrsssa-qnae108
doi: 10.1093/jrsssa/qnae108
title: Extreme-value modelling of migratory bird arrival dates: insights from citizen science data
authors: ["Jonathan Koh", "Thomas Opitz"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2312.01870
source_version: arXiv preprint (submitted version, v4, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (1-12) not visible, including the appendix simulation results (Figure 11), trace plots (Figure 12) and land-cover maps (Figure 10)", "appendix not in the text file", "reference list truncated in the extract"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can first spring arrival dates of migratory birds at breeding sites be estimated free of the bias that heterogeneous citizen-science sampling effort induces (more observers lead to earlier observed first sightings), by fusing a protocol-based survey (BBS) with opportunistic checklists (eBird)?

## Setup and estimand
Study area is nine northeastern US states on a 20km pixel grid. Per pixel-year the observed first arrival date is the minimum of reported occurrence dates, modelled as a Generalised Extreme-Value (GEV) maximum of the negated, transformed date. Latent Gaussian fields represent species niche, sampling preference (checklist intensity) and the GEV location and scale. The estimand is the true first arrival date (median of the GEV) under infinite sampling effort, only where the estimated species presence probability is not tiny.

## Data
eBird Basic Dataset (checklist records with location, date, duration; EBD relNov-2022) and North American Breeding Bird Survey (counts by route and year), 2001-2021, nine states, aggregated to D = 1268 pixels over T = 21 years. Ten migratory species with the most eBird presences, results shown for four. Covariate: March North Atlantic Oscillation index; 2021 National Land Cover Database used only for post hoc correlation. Data and code are public (GitHub repository named in the paper). Access: public.

## Methods
- Four-equation Bayesian hierarchical model: Poisson for BBS route counts, Poisson (log-Gaussian Cox process discretised) for eBird checklist counts, binomial with complementary log-log link for species presence in checklists, GEV for first arrival
- Latent Gaussian processes with exponential covariance and Penalised Complexity priors, sum-to-zero constraints; shared across equations
- Effort index x_effort combines log checklist intensity (preference) and median checklist duration (activity); enters the GEV location through a saturating bounded link g = exp(x_bound)/(1+exp(-x_effort))
- Inference by custom MCMC: Vecchia approximation with 5 conditioning neighbours, MALA updates for latent fields, Gibbs for hyperparameters
- Simulation study with 100 replicates and overdispersed checklist counts (negative binomial, r = 10) to check identifiability
- Bias-corrected prediction by setting checklist intensity and duration to near infinity; GEV-only model (no niche, no effort) as comparator; excursion-set credible regions; correlation of posterior field means with land cover

## Assumptions (as stated or clearly required)
- Pixel-year observation dates are effectively independent enough for the GEV approximation, even if sample sizes are small and dates dependent
- Species not on a checklist are true absences (pseudo-absence), flyovers counted as absences
- Observer skill is averaged; detectability is absorbed into the niche field
- Effort effect on first arrival is monotone and saturating, and additive in preference and activity
- Spatial effects are stationary Gaussian processes with exponential covariance; shape parameter xi constant
- Infinite-effort extrapolation reveals the true arrival date

## Evaluation design
Simulation of 100 datasets mimicking the application (same domain, covariates, structure, parameters like those fitted to Chimney Swift), compared posterior means of median first arrival with truth. Application to ten species with results for four; comparison to a GEV-only model; visual checks of model against observed checklist counts and presence probabilities; no held-out validation or external ground truth.

## Key results (with numbers)
- Study dimensions: D = 1268 pixels, T = 21 years, 20km pixels, around 50 migratory species identified, ten modelled
- Posterior means of theta_pref are positive for all species shown: 0.191 (0.184,0.202), 0.204 (0.199,0.21), 0.187 (0.183,0.191), 0.2 (0.178,0.217)
- theta_act: -0.15 (-0.217,-0.061), -0.818 (-0.911,-0.696), -0.548 (-0.619,-0.454), -0.03 (-0.269,0.236) for Chimney Swift, Great Crested Flycatcher, Chestnut-sided Warbler and Purple Martin
- theta_niche-GEV posterior means mostly in the range [0, 0.15]; NAO coefficient posterior means around [0.01, 0.03], with credible intervals often but not always excluding zero
- GEV shape parameters negative for all species, posterior means around -0.6 to -0.9
- Table 1 example 2022 pixel for Chimney Swift: GEV-only predicted 28/05, full-model predicted 09/05, debiased 03/04
- Purple Martin at the second pixel: observed 29/06, GEV-only predicted 19/05, full model 12/05, debiased 07/04
- MCMC: 80'000 samples, first 60'000 burn-in, thinning one of four, 5'000 kept; roughly 6 seconds per iteration; k = 5 conditioning locations
- Simulation: posterior means of median first arrival are essentially unbiased and the truth is mostly recovered (no numeric summary in text)

## Stated limitations
- Detectability cannot be separated from the niche
- Direct validation of latent processes is difficult; no external validation done
- Effort structure is additive and other effort attributes (area, distance travelled) are ignored
- Pixel size fixed; effect of mesh choice not explored
- Some parameters (theta_act, intercept of GEV location) still autocorrelated after burn-in and thinning
- EVT asymptotics may not be reached; dependence conditions hard to validate

## Stated future work
- Explore mesh size and multi-resolution combination
- Validate with BBS overlap, radar or camera-trap data
- Joint multi-species models and climate projections
- More detailed seasonal modelling of effort and presence
- Machine learning architectures with shared latent effects

## Claims and support
- Higher sampling effort leads to earlier observed first arrival dates | application | Figures 1-2, Table 1 sharing parameters
- Latent components (niche, effort, first-arrival location and scale) are identifiable | simulation | Section 4.3, Figure 11 (not seen)
- Model bias-corrects first arrival dates by predicting at infinite effort | argument | Section 5.3, Table 1, Figure 9; no ground-truth check
- Corrections are often substantial | application | Table 1 differences between observed, predicted and debiased dates
- Data fusion with BBS improves niche estimation | argument | Section 1.4 and Figure 8; no ablation shown
- Vecchia with k = 5 is reasonable | simulation | Section 4.1 and 4.3, no direct comparison with larger k
- Weak or no consistent NAO effect on first arrival | application | Table 1 credible intervals

## Reader notes
- [reader note] Identifiability is claimed from a simulation that uses the same model as the generator (apart from negative binomial overdispersion with r = 10). It does not show identifiability of the effort-saturation link g from the data when effort is never near its saturation; a structural argument (profile likelihood or Fisher information of x_bound versus theta_eff) is missing.
- [reader note] The debiased arrival dates in Table 1 (e.g. 28/03, 03/04, 07/04) lie close to the stated earliest possible arrival at the end of March, and are weeks before any observed date. With no validation against independent data (BBS timing, radar) the correction is untested extrapolation; GEV with xi near -0.6 to -0.9 implies a finite bound whose estimate is itself sensitive to the prior.
- [reader note] Table 1 is captioned as 2022 predictions but the study period is 2001-2021, and the text says Table 1 reports sharing parameters for the species, yet only four of ten species are tabulated. The text also states beta GEV-mu 1 in the range [0.01, 0.03] while the table gives it in units of 10^-1; reporting should be reconciled.
- [reader note] Pseudo-absence from unreported species on checklists confounds nondetection with absence; detectability depends on effort too (activity enters the binomial), so niche, detectability and effort are only separated by functional-form assumptions. This is the occupancy-detection problem (MacKenzie et al. 2002), where repeat visits are needed to identify detection.
- [reader note] The minimum of a random number of dated sightings depends on the sample size N and the effort, and the GEV is applied to a minimum over a count that is itself random and covaries with the response. The convergence needs n large, but many pixel-years have few occurrences; a conditional or censored-sample (order statistics) model would be the exact approach.
- [reader note] Pixel-years with no sighting are dropped from the GEV layer, so the arrival layer is conditioned on at least one detection, a selection effect not modelled; this is the sort of selection that preferential-sampling models (Diggle et al. 2010) address only for the checklist layer.
- [reader note] Derived by reader: 80'000 iterations at roughly 6 seconds each is about 133 hours of computation per species chain; the effective sample size is not reported and the authors note residual autocorrelation, so Monte Carlo error of the credible intervals is unquantified.
- [reader note] Ten species are modelled and several correlations and sharing parameters are interpreted with 95% intervals without multiplicity control; land-cover correlations use posterior means of spatially autocorrelated fields, so significance is overstated without spatial adjustment (Clifford-Richardson effective sample size).
