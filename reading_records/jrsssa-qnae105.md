---
paper_id: jrsssa-qnae105
doi: 10.1093/jrsssa/qnae105
title: Efficient statistical inference methods for assessing changes in species' populations using citizen science data
authors: ["Emily B. Dennis", "Alex Diana", "Eleni Matechou", "Byron J. T. Morgan"]
journal: JRSS A
date: 2025-07
source_url: https://kar.kent.ac.uk/107274/1/EFFICI~1.PDF
source_version: author accepted manuscript (submitted version), Kent Academic Repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (Sections S1, S2, Figures S1 and S2) not in the text file", "Figures 1 to 4 are visible only through captions; plotted values not seen", "Equations extracted with line breaks; reconstructed by reading context"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can computationally cheaper inference (concentrated likelihood, variational Bayes) give valid trend and distribution-change estimates for butterfly citizen-science data, including a one-stage replacement for the two-stage abundance index, a phenology adjustment for snapshot counts, and a fast occupancy fit for opportunistic records?

## Setup and estimand
Counts y at site s, visit v (and year r) are Poisson with mean N_s a_{s,v}, where a describes seasonal flight-period shape. Targets: annual abundance indices and linear trends from year effects beta_r, a yearly abundance index for mass-participation counts, and year-specific occupancy probabilities with detection probability from presence/absence records.

## Data
(i) UK Butterfly Monitoring Scheme, 1976-2022, weekly transect counts, two species (Chalk Hill Blue, Gatekeeper); the paper reports about 900,000 and over 3.3 million individuals; public example code on GitHub, raw data held by scheme. (ii) Big Butterfly Count, 15-minute counts pooled to 1km x 1km squares, 17 species in the companion paper, more than 11 million butterflies counted since 2011; aggregate/partner access. (iii) Butterflies for the New Millennium, opportunistic records, Ringlet 1970-2014, over 2 million records from about 140,000 sites; non-detections inferred from lists of other species; example code public, records held by Butterfly Conservation.

## Methods
- Concentrated (profile) likelihood: site abundance N_s replaced by y_s / a_s in closed form, leaving only seasonal parameters theta
- Extended GAI: annual model N_{s,r} = exp(alpha_s + beta_r) put inside the likelihood, alpha concentrated out, theta and beta maximised, standard errors from the inverse Hessian, scaled for overdispersion
- Snapshot adjustment: multiple entries per 1km square handled by a count of entries kappa; flight curve a_v taken from UKBMS and treated as common across sites; yearly index is the average of N_m
- Occupancy model with logistic occupancy and detection; observed-data likelihood (z marginalised out); Gaussian variational family with Cholesky factor; stochastic gradient ascent on the ELBO with the reparameterisation trick

## Assumptions (as stated or clearly required)
- Poisson counts (overdispersion handled only by scaling the standard errors)
- Flight period identical across sites within a year
- Multiplicative site-by-year abundance (annual model), with intercept fixed by setting beta_1 = 0
- For the Big Butterfly Count, the UKBMS flight curve applies to Big Butterfly Count sites
- Occupancy: closure within unit, independence between sites, no spatial or temporal autocorrelation in the fitted example
- Gaussian posterior approximation; non-detections derived from other species' records are true absences of recording

## Evaluation design
Two UKBMS species compared between extended and two-stage GAI (indices, interval widths, run time). Big Butterfly Count phenology adjustment shown on Marbled White against UKBMS (visual). Occupancy: simulation for coverage of 95% credible intervals, 500 replications, n in 500, 1000 and 2000 sites, psi = p in 0.25, 0.5 and 0.75, 4 occupancy and 4 detection coefficients set to -1 or 1; real-data fit for Ringlet.

## Key results (with numbers)
- Extended GAI indices are virtually indistinguishable from the two-stage GAI, but intervals from the Hessian are much narrower than the bootstrap intervals of the two-stage GAM
- Run time: extended GAI 42 minutes against 98 minutes for the two-stage bootstrap with 1000 replicates (Chalk Hill Blue); 1.3 hours against approximately 7 hours with only 200 replicates (Gatekeeper)
- Variational occupancy coverage of 95% intervals ranged from 0.948 to 0.961 across the nine settings (Table 1: 0.950, 0.949, 0.961 at n=500; 0.961, 0.953, 0.952 at n=1000; 0.951, 0.948, 0.951 at n=2000)
- Ringlet fit took approximately 1 hour, against around 19 hours of MCMC in earlier work for acceptable effective sample sizes
- 95% posterior credible interval for the relative list length coefficient is (0.881, 0.883)
- Phenology adjustment makes the Big Butterfly Count index for Marbled White track the UKBMS index more closely (shown in Figure 2C only)

## Stated limitations
- Standard errors of the extended GAI may be underestimated under overdispersion
- Only two univoltine species tested for the extended GAI
- Flight periods fixed across sites
- Ringlet occupancy fit ignores spatial autocorrelation and spatial variation in detection
- Mean-field or sparse variational families can understate variance; full-covariance family does not scale to Gaussian-process models
- Non-random sampling, preferential sampling and spatial and temporal biases are not treated

## Stated future work
- Alternative discrete distributions (negative binomial, zero-inflated) for the extended GAI
- Spatial covariates for flight curves and detection
- Joint likelihood integrating UKBMS and Big Butterfly Count
- Variational inference for other ecological models and hidden Markov likelihoods using automatic differentiation
- Sparse Cholesky factors for spatio-temporal occupancy models

## Claims and support
- Extended GAI gives the same indices as the two-stage GAI | application | Figure 1(ii), two species
- Extended GAI propagates variance without bootstrap and is faster | application | run times for two species; no formal argument that Hessian variance is valid under model misspecification
- Narrower intervals reflect model differences, not the variance method | argument | text only, no experiment separating the two
- Phenology adjustment removes bias from inter-annual flight period shifts in snapshot counts | application | one species graphically; full evidence cited to Dennis et al. (2024)
- Variational Bayes on the observed-data likelihood gives nominal coverage | simulation | Table 1, 500 replications per cell
- Observed-data likelihood avoids the independence assumption between parameters and latent states | argument | explanation in text
- Variational fit is much faster than MCMC | application | about 1 hour versus about 19 hours, different data and machines

## Reader notes
- [reader note] The concentrated likelihood is a profile likelihood. Inverting the Hessian of the profile in (beta, theta) is valid for the profile information (Schur complement), but the paper does not say whether the Hessian is of the profiled function, and it does not check that site abundance estimates (which have error) are properly accounted for in finite sites per year.
- [reader note] Intervals are scaled for overdispersion by a factor the paper does not define. A quasi-Poisson scale on a Poisson Hessian is not a sandwich variance and ignores within-site serial correlation across visits and years; the claim of 'greater parameter precision' rests on this.
- [reader note] The text itself concedes that the narrower intervals come from model differences, so the comparison of 42 minutes versus 98 minutes is a comparison of different estimators, not of two ways of computing the same one. No coverage simulation is given for the extended GAI at all.
- [reader note] Run times compare 1000 bootstrap replicates for one species with 200 for the other, so the speed ratio is not like for like; the bootstrap could be done at a cost proportional to the number of replicates.
- [reader note] The Table 1 simulation has 500 replications per cell, so the Monte Carlo standard error of a coverage near 0.95 is about 0.01; the entries 0.948 to 0.961 are all consistent with 0.95 and cannot show coverage is exactly nominal. The design has independent sites, a correctly specified model and covariates fixed to -1 or 1, which is the case where Gaussian variational approximations are most likely to work; it does not test the misspecified, spatially dependent regime of the real data.
- [reader note] The Ringlet credible interval (0.881, 0.883) is extremely narrow because the fit assumes independent sites and no spatial autocorrelation; with clustered records the Bernstein-von Mises variance is anti-conservative and a cluster-robust (sandwich) variational posterior adjustment is needed.
- [reader note] Non-detections are created from lists of other species, so detection and occupancy identification depends on list-based absences being true; relative list length is used as a detection covariate, which makes detection depend on the same effort proxy that defines absences. Identification of psi and p with one visit per unit relies on functional form of the logistic covariates (known issue in single-visit occupancy models, Lele et al. 2012).
- [reader note] The Big Butterfly Count adjustment divides counts by a UKBMS-derived flight curve treated as known; uncertainty in a_v and any difference between volunteers' counting at 1km squares and transect walkers is not propagated (the paper delegates uncertainty to a bootstrap in another paper). Participation in a snapshot scheme is self-selected, so only a relative index is identified, under a stable-selection assumption not tested here.
- [reader note] Comparison of two ecological indices is purely visual in Figures 2C; no correlation or error measure is reported.
