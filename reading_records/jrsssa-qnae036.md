---
paper_id: jrsssa-qnae036
doi: 10.1093/jrsssa/qnae036
title: COVID-19 vaccine fatigue in Scotland: how do the trends in attrition rates for the second and third doses differ by age, sex, and council area?
authors: ["Robin Muegge", "Eilidh Jack", "Nema Dean", "Duncan Lee"]
journal: JRSS A
date: 2025-01
source_url: https://eprints.gla.ac.uk/323927/1/323927.pdf
source_version: author accepted manuscript, institutional repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-4 (boxplots, maps, posterior density plots) not visible in text", "online supplementary material S1-S9 (simulation, prior sensitivity, adjacency sensitivity, covariate refit, posterior tables) not seen", "some equations garbled by extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How do attrition rates between successive COVID-19 vaccine doses (dose 1 to 2, dose 2 to 3) in Scotland vary by age group, sex and council area, and do these patterns differ between the two transitions?

## Setup and estimand
Cumulative counts Y_sgkd of people with dose d by sex s, 10 age groups, 32 council areas, as of 19th April 2022. Observed attrition A = 1 - Y_d / Y_(d-1). Target: the underlying attrition probability alpha for each sex x age x area x transition cell, and odds ratios for sex, transition, age group and area relative to averages.

## Data
Public Health Scotland open data on daily vaccinations by dose, sex (2), age group (10 bands, mixed 5- and 10-year widths, 18 to 29 up to 80+) and council area (32); only cumulative counts at 19th April 2022 used; adults who received at least a first dose (4,013,535 first dose, 3,879,067 second, 3,397,185 third). Public, aggregate only. Vaccine type not recorded.

## Methods
Sequential binomial model Y_d | Y_(d-1) ~ Binomial(Y_(d-1), 1 - alpha) with logit = intercept + sex + transition + age random effect + area random effect, the random effects sex- and transition-specific. Age and area effects have BYM2 priors (ICAR on a chain of adjacent age groups and on the border adjacency graph of councils, with island links added by hand), hyperparameters shared across sex and transition, PC priors, N(0, 1000) fixed effects. Fitted by INLA with full Laplace approximation. Model choice by WAIC and DIC with forward selection. Moran's I with 10,000 permutations for exploratory spatial autocorrelation.

## Assumptions (as stated or clearly required)
- Dose 3 count depends only on dose 2 count, not dose 1 (Markov)
- Binomial sampling variation within cell with no extra dispersion beyond the random effects
- Cells independent given random effects
- Adjacency matrices correctly describe smoothness (binary border adjacency, adjacent age bands)
- Non-receipt of dose by cutoff reflects fatigue, not ineligibility or timing
- Population at risk is stable between doses (no migration, ageing, death)
- Same variance and mixing hyperparameters for all sexes and transitions

## Evaluation design
Model comparison with WAIC and DIC across main-effect and interaction models; plot of observed against fitted attrition; prior and adjacency sensitivity analyses, refit with income deprivation and population density, and a proof-of-principle simulation (all in the supplement, not seen).

## Key results (with numbers)
- Average odds ratio of attrition male vs female: posterior mean 1.099, 95% credible interval (1.079, 1.120).
- Average odds ratio of transition 2 to 3 vs 1 to 2: 4.071, 95% credible interval (3.710, 4.473).
- Highest observed median attrition: males aged 18 to 29, 8.84% (doses 1 to 2) and 32.75% (doses 2 to 3).
- Highest area rates: males in Glasgow City, 5.87% and 19.28%.
- Mixing parameter for age effects, Model 1: 1.0, 95% credible interval (0.998,1.000); for area effects, Model 2: 0.337, interval (0.144, 0.579).
- Moran's I: -0.0576, -0.0176, 0.0888, 0.0361 with p-values 0.5746, 0.4250, 0.1426, 0.2653.
- WAIC: Model 1 17,930.90 (lowest); DIC: Model 2 17,389.36 (lowest).
- Highest-odds areas: Glasgow City, West Dunbartonshire, Dundee City; lowest: Shetland Islands, Orkney Islands, East Dunbartonshire, East Renfrewshire.
- Attrition odds fall smoothly with age; sex difference reverses at older ages.

## Stated limitations
- Movement between councils, age-group change or ineligibility between doses ignored
- Covariates not used because of aggregation and ecological bias; only 32 areas
- Binary adjacency forces smoothing across borders (Glasgow City 11.47% vs East Dunbartonshire 5.27%)
- Shared hyperparameters across sex and transition; sex- and transition-specific ones fitted worse

## Stated future work
- Local (non-stationary) smoothing of the spatial effects
- Other multi-dose vaccines (MMR, varicella, influenza)
- Multi-country comparison
- Covariate analysis at smaller areal units

## Claims and support
Attrition odds decrease smoothly with age | application | Section 4.2, Figure 3
Males have about 1.1 times higher odds of attrition than females | application | Section 4.1
Odds of attrition are about 4.1 times higher for dose 2 to 3 than 1 to 2 (increased fatigue over time) | application; argument for the later-advice explanation | Sections 4.1, 5
Age effects differ by sex and by transition | application | Table 1 WAIC, Figure 3
Council area effects differ by transition; sex differences smaller | application | Table 1, Section 4.3
Deprivation drives area differences | argument | Section 5 (not tested in main model)
Results not sensitive to omitting income deprivation and density | application | supplement S9, not seen
Observed attrition is an unbiased estimator of alpha | proof | supplement S2, not seen
Method gives reliable estimates for this data type | simulation | supplement S5, not seen

## Reader notes
[reader note] The binomial model has no observation-level overdispersion term; with counts in the thousands per cell, the age and area random effects must absorb all extra-binomial variation, so credible intervals for the sex and transition odds ratios may be too narrow. A beta-binomial or observation-level random effect check is needed.
[reader note] Table 1 DIC values are far from WAIC values in the early rows (for example sex: WAIC 87,182 vs DIC 523,164), and WAIC and DIC disagree on the best model; effective-parameter counts are not reported, so the model choice rests on unreported penalties.
[reader note] Text and exploratory results are inconsistent about age cut-points: Section 2.4 says males exceed females at 54 and younger and reverse at 75 and older, Section 4.2 says 59 and younger and 70 and older. The Moran I results (none significant) argue against a spatial effect but the area mixing parameter is estimated at 0.337, so the spatial part is weakly identified with 32 areas.
[reader note] Attrition is computed from cumulative counts at one date, so it mixes delay with refusal, and the denominators (people with dose d-1) differ in timing across ages because of staged rollout; the youngest were eligible for boosters only from 15th December 2021. The 'fatigue' interpretation is therefore partly timing and eligibility (for example, booster interval of several months).
[reader note] The 4.1-fold odds ratio is a comparison of two different programmes (primary course vs booster), not a within-person fatigue trend; it is not causal.
[reader note] Ecological inference: associations with deprivation are discussed from area rankings, not estimated; Wakefield and Salway ecological bias applies. No multiplicity control across the many area-by-sex-by-transition comparisons, though the hierarchical shrinkage partly handles this.
[reader note] ICAR age effects with mixing parameter near 1.0 imply an almost purely random-walk age profile; the unequal age band widths (5 and 10 years) violate the equal-spacing implied by the adjacency matrix W. Sum-to-zero constraints make the odds ratios relative to arbitrary averages (identifying constraint).
[reader note] Derived: a 2 x 2 count of 1,280 binomial cells (2 sexes x 10 ages x 32 areas x 2 transitions) is the effective data size, small for the number of random effects in the most general model.
