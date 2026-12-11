---
paper_id: jrsssa-qnag126
doi: 10.1093/jrsssa/qnag126
title: A causal inference framework for spatial confounding
authors: ["Brian Gilbert", "Abhirup Datta", "Joan A. Casey", "Elizabeth L. Ogburn"]
journal: JRSS A
date: 2026-11
source_url: https://arxiv.org/pdf/2112.14946
source_version: arXiv preprint v12 (October 2024), submitted version; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 (simulation summary) and Figure 2 (PM2.5 map) are images not in the text", "Supplement Section S6 text mentions further tables and commentary; regularity conditions of Theorems 1-2 are referred to but not stated", "Figure S3 not visible"]
read_date: 2026-12-11
record_version: 1
---

## Research question
How should spatial confounding be defined in a way that does not depend on the analysis model, when can spatial coordinates stand in for an unmeasured spatial confounder to identify a causal effect of a continuous exposure, and do flexible double machine learning estimators of a shift-intervention effect beat standard spatial regression models?

## Setup and estimand
Point-referenced data (Y, X, S) with outcome Y, continuous exposure X and location S. Spatial confounding is defined as an unmeasured confounder U with Y(x) independent of X given U but not given measured covariates alone. Estimands: E[Y(x)] (dose-response) and the shift effect Delta = E[Y(X+delta) - Y(X)], the mean change if every unit's exposure is moved by a constant delta.

## Data
Simulations: locations uniform on the square [-1,1] x [-1,1], new locations each replicate; 1,000 observations with 500 replicates, and 10,000 observations with 250 replicates (synthetic, code public on GitHub). Application: California Department of Public Health Birth Statistical Master Files, conceptions in 2013, geocoded home addresses (restricted vital records), n approximately 450, 000 live births after exclusions; daily PM2.5 at 1 km resolution from NASA SEDAC averaged over pregnancy (public); peak NDVI at 250 m aggregated to census block (public); census tract income from the 2010 American Community Survey (public). Outcome: birthweight in grams.

## Methods
- Nonparametric identification using S as proxy for U: Proposition 1 (ignorability given S if U = g(S) with g measurable and S does not induce confounding), Proposition 2 (positivity given S follows from positivity given U and X independent of S given U), Proposition 3 (a partially linear data-generating process satisfies the assumptions)
- Shift intervention estimand with weaker shift positivity and shift ignorability assumptions
- Doubly robust estimator of the shift effect based on the ratio of exposure densities tau(X - delta | S) / tau(X | S) and an outcome regression, with a Haneuse-Rotnitzky estimating-equation version used in practice
- Theorem 1 (double robustness, root-n normality) and Theorem 2 (product-rate condition r_n * q_n = o_p(n^-1/2)) under a locally covariant spatial random field with increasing domain asymptotics
- Proposed spatial sample splitting based on Bernstein blocking: fit nuisances on a spatial block M and evaluate on its independent complement M^C beyond the dependence range r
- Review of OLS, partially linear spline models, GP regression, GLS, restricted spatial regression, spatially varying coefficient models, gSEM and spatial+ against the framework

## Assumptions (as stated or clearly required)
- Consistency (no interference, single version of treatment)
- U = g(S) for a fixed measurable g, so the confounder has no non-spatial variation (A3.3)
- Conditioning on S does not induce confounding: Y(x) independent of X given (S,U) (A3.4), or the stronger (Y(x),X) independent of S given U (A3.5)
- Positivity given U (A3.2) and X independent of S given U (A3.7), which requires non-spatial variation in the exposure; or shift positivity (A3.8) with shift ignorability (A3.9)
- Locations sampled randomly; (Y,X,S) follow a locally covariant random field with finite dependence range r and increasing domain
- Nuisance estimators converge with product of rates faster than n^-1/2
- Application: greenspace (NDVI) is a smooth function of location and acts as the spatial confounder

## Evaluation design
Monte Carlo study with eleven or more estimators over scenarios: linear confounding, simple effect, spatially structured heterogeneous effect, non-linear effect, random heterogeneous effect, noisy confounding, less noisy confounding and smooth exposure; metrics bias, sd, MSE and coverage of 95% intervals; bootstrap intervals use 120 resamples with normal approximation. Application: four model families fitted with and without NDVI and spatial location, shift of 0.1 microgram per cubic metre, bootstrap 95% intervals.

## Key results (with numbers)
- Linear confounding, n = 1.000 x 10^3: RSR bias 7.733 x 10^-2 with 0% coverage; spline bias -9.958 x 10^-5 with 96% coverage
- Non-linear effect, n = 1.000 x 10^4: spline bias -1.061 x 10^0 with 0% coverage; DML BART bias 5.706 x 10^-3 with 96% coverage; DML spline bias 1.421 x 10^-2
- Spatially structured heterogeneous effect, n = 1.000 x 10^4: spline interaction bias 2.216 x 10^-3 with 94% coverage; spline bias 1.088 x 10^0 with 0% coverage; DML BART bias 2.832 x 10^-2 with 74% coverage; BART coverage 67%
- Noisy confounding, n = 1.000 x 10^4: every method biased, spline bias 2.879 x 10^-1, DML BART 3.255 x 10^-1 with 0% coverage
- Smooth exposure, n = 1.000 x 10^4: spline bias 2.267 x 10^-1; spline interaction bias 3.150 x 10^-1 with 98% coverage
- Random forest outcome model is biased in most scenarios, for example bias -9.426 x 10^-2 with 0% coverage under linear confounding at n = 1.000 x 10^4
- Application Table 1: PLM with neither adjustment -0.14 (-0.18, -0.09); PLM with both -0.09 (-0.16, -0.02); DML neither -0.42 (-0.49, -0.34); DML spatial location -0.14 (-0.24, -0.04); DML both -0.15 (-0.26, -0.05); BART-smooth both -0.16 (-0.28, -0.03); BART DML neither -0.43 (-0.51, -0.34); BART-smooth spatial -0.30 (-0.42, -0.18)
- Meta-analysis comparison: -27.55 g (-48.45, -6.65) per 10 microgram per cubic metre (Uwak et al., 2021)
- Supplement S5: for X uniform on (0,5) and Y with mean exp(X), the average incremental effect is about 29.5 while the linear regression coefficient is 21.7

## Stated limitations
- Identification fails if the confounder has non-spatial variation (noisy confounding) or if the exposure is a smooth function of space
- Application is exploratory because multiple models were fitted; live-birth bias and resolution mismatch of NDVI and PM2.5 remain
- BART could not adjust for raw spatial location in the application; an estimated GAM smooth was substituted and large n makes posterior sampling difficult
- Shift of only 0.1 microgram per cubic metre was used because positivity fails for larger shifts
- Areal data, preferential sampling and sensitivity analysis for partially spatial confounders are left open

## Stated future work
- Quantify bias reduction when the confounder is only associated with, not a function of, location, and sensitivity analysis
- Handle perfectly smooth exposures such as distance to a source using scale assumptions
- Areal-data version and non-parametric treatment of preferential sampling

## Claims and support
- Spatial confounding is best defined as an unmeasured spatially structured confounder, agnostic to the analysis model | argument | Sections 2 and 4
- Measurability of the confounder in S gives ignorability given S | proof | Proposition 1
- Non-spatial exposure variation gives positivity given S | proof | Proposition 2
- Partially linear data-generating process satisfies the identification assumptions | proof | Proposition 3, Supplement S1
- Shift estimand needs weaker positivity than the dose-response curve | argument | Section 3.4
- Doubly robust shift estimator is root-n normal under spatial dependence | proof | Theorems 1 and 2, Supplement S2 (sketch, regularity conditions not shown)
- Linear and homogeneous spatial models are biased under non-linearity or heterogeneity, flexible DML is not | simulation | Section 6 and Tables S3 to S10
- All methods fail when the confounder is noisy or the exposure is spatially smooth | simulation | Section 6.3
- Estimated effect of PM2.5 on birthweight is concordant with the meta-analysis | application | Section 7, Table 1
- Spatial sample splitting by independent complements is asymptotically valid | argument | Section 5.2 (no proof, not simulated)

## Reader notes
- [reader note] The simulations draw errors independently given S and locations i.i.d. uniform, so the spatial-dependence setting of Theorems 1 and 2 and the proposed Bernstein-block splitting are never tested; the bootstrap intervals also resample points as if independent. Coverage under a locally covariant field is untested.
- [reader note] DML in the simulations is described as a spline exposure model with i.i.d. errors and an outcome model; the text does not say whether cross-fitting or the block splitting was used, and the exposure variance is misspecified in the heterogeneous scenarios (footnote 1). The claim that DML beats single ML is mixed: DML BART still has 74% coverage and bias 2.832 x 10^-2 in the heterogeneous scenario, and coverage of 100% for several BART entries signals over-wide bootstrap intervals.
- [reader note] Theorem 1 condition (1) and (2) are stated with arbitrary limit functions g and t, but the first-order argument in S2 needs both nuisance limits to be consistent for the true quantity for the influence function; as written, condition (1) misses that one nuisance must be consistent for the truth. Also the exposure density tau(X - delta | S) requires shift positivity, which is not listed in the theorem statements.
- [reader note] Units in the application: the shift is 0.1 microgram per cubic metre, the estimates are in grams for that shift, yet the text compares -0.15 and -0.16 directly to a meta-analysis interval defined per 10 microgram per cubic metre without displaying the rescaled numbers; the text also says to multiply by 10 'to recover the implied effect of a 0.1 shift', which reads as a slip (a 1 microgram shift). Reader derived: scaling by 100 would be needed for 10 micrograms, and linear extrapolation is exactly what the paper argues against.
- [reader note] Bootstrap intervals in the application use independent resampling of 450,000 births with spatial dependence and shared tract-level covariates; no spatial block bootstrap. Fitting twelve model variants with no multiplicity control and picking 'most reliable' after seeing results is acknowledged as exploratory.
- [reader note] NDVI is the claimed confounder but is itself measured and included; the finding that spatial adjustment shrinks the DML estimate more than NDVI does (-0.42 to -0.14 versus -0.35) is read as space proxying other confounders, but equally consistent with violation of A3.4 or with spatial-scale mismatch, since PM2.5 is at 1 km and the shift positivity is only plausible for tiny shifts.
- [reader note] Section S6.9 gives X = C^3 + cos(2 pi Sa*Sb) and Y with mean 3C + X, using C where U appears in other scenarios; this looks like a notation slip. Table S9 text for 'less noisy confounding' shows spline coverage at 6% yet the summary says small departures from smoothness were not severely harmful; coverage fell sharply.
- [reader note] The framework is the standard proxy-confounder problem (Kuroki and Pearl 2014; Ogburn and VanderWeele 2012), and the positivity requirement echoes the overlap issue for continuous treatments (D'Amour et al. 2021). A sensitivity analysis such as Cinelli-Hazlett partial R-squared bounds would be a natural way to handle the non-measurable case left open.
- [reader note] Proposition 1 as proved is nearly tautological (a measurable one-to-one map preserves the sigma-algebra); the substantive content is the assumption A3.3 itself, which is untestable. Randomness of the confounding surface is discussed (S4) but the paper does not quantify estimator behavior when confounder surface roughness is increased, apart from two noise levels.
