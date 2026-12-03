---
paper_id: jrsssa-qnaf061
doi: 10.1093/jrsssa/qnaf061
title: The analysis of criminal recidivism: a hierarchical model-based approach for the analysis of zero-inflated, spatially correlated recurring event data
authors: ["Alisson C. C. Silva", "Fabio N. Demarqui", "Braulio F. Silva", "Marcos O. Prates"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2405.02666
source_version: arXiv preprint (v2, 29 Aug 2024, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-9 (maps, schematic diagrams, intensity curves) not visible in text", "online dashboards with extra simulation scenarios not accessible", "some equations garbled in extraction (likelihood, ICAR conditional)", "no reference list in the text file"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can recurrent offending after a first recorded aggravated assault be modeled with a Poisson-process model that handles the excess of individuals who never reoffend and the spatial clustering of offenders by area, with either a power-law or a flexible Bernstein-polynomial baseline intensity?

## Setup and estimand
Each person has a counting process of recorded reoffences. A latent indicator separates people who can reoffend from those who never do (zero inflation). Among those who can, events follow a non-homogeneous Poisson process whose intensity is a baseline times exp(covariates plus an area random effect). Area effects follow an intrinsic CAR prior over neighbouring weighting areas. Estimands are baseline intensity shape, covariate (sex) effects on intensity or on the probability of recidivism, the proportion without recidivism, and area-level spatial effects.

## Data
Records of Social Defense Events (RSDE), police records of aggravated assault, Belo Horizonte and four neighbouring municipalities (Betim, Contagem, Ribeirao das Neves, Santa Luzia), January 2013 to December 2019; 23,700 individuals recorded as offenders, principals or suspects; 133 IBGE weighting areas used in the model; only sex available as a covariate; individual IDs randomized for data protection. Access: restricted (the paper does not release the data). Simulations use the same area map; R package spnhppzi is public.

## Methods
Four models: ZI-NHPP-SE and ZI-NHPP-SE-COV (power-law baseline, constant or logistic-regression zero-inflation probability) and their semiparametric versions SZI-NHPP-SE and SZI-NHPP-SE-COV with a Bernstein polynomial baseline of degree d. ICAR random effects for areas. Bayesian fitting by Hamiltonian Monte Carlo in Stan (2 chains, 2,000 iterations, 1,000 burn-in), Rhat for convergence, WAIC and PSIS-LOO for model comparison, degree chosen by PSIS-LOO.

## Assumptions (as stated or clearly required)
- Events of a person form a Poisson process given the latent state and area effect (no renewal, events do not affect later events)
- Zero-inflation indicator independent of the intensity process
- ICAR dependence over adjacency of weighting areas
- Censoring at end of follow-up is uninformative; no terminal events
- Randomized IDs identify the same person across records
- Baseline intensity is shared by all individuals up to covariate effects

## Evaluation design
Monte Carlo study with 300 replications per scenario, sample sizes n = 300, n = 500 and n = 1000, expected event counts 6.3, 12.5 and 25.0 from a power-law generator, covariates x1 Bernoulli(0.70), x2 and z1 standard normal, tau = 1; metrics are average estimate, mean estimated SE, empirical SD, relative bias and 95% coverage. Second study with the non-monotone baseline in Equation (14), degrees d = n^0.4, and a polynomial-degree sensitivity run. Application to RSDE with parametric and semiparametric fits compared by PSIS-LOO.

## Key results (with numbers)
Simulation, power-law generator: relative bias of tau for ZI-NHPP-SE falls from 20.32% to 11.83% as expected events rise from 6.3 to 12.5; at E{N(t)} = 25 all biases are under 7.90%. Coverage mostly near 95%, with lower values such as 89.67% for pi and 86.33% for psi0 in some cells. For SZI-NHPP-SE, tau bias is 14.07%, 7.75% and 3.28% across the three scenarios. PSIS-LOO preferred the parametric model in 53.12% of replications in the smallest scenario and more than 92.00% in C25/300. Non-monotone generator: the semiparametric model fit better in 100% of comparisons at n = 300, 87.37% at n = 500 and 82.32% at n = 1000; degree 25 chosen by PSIS-LOO, WAIC pointed to d = 30. Application: 93.31% of individuals did not reoffend, mean of 1.12 occurrences; PSIS-LOO 488816.23 for NHPP, 62163.92 for ZI-NHPP, 62158.41 for ZI-NHPP-SE, 62091.52 for ZI-NHPP-SE-COV, 62141.75 for SZI-NHPP-SE and 62075.29 for SZI-NHPP-SE-COV (best, degree 4). Estimate of pi about 0.91; sex coefficient on intensity 0.31788 (0.17408;0.46071), reported as men 40.15% higher; sex coefficient on probability psi1 = -0.63182 (-0.77388;-0.49697) in the ZI-NHPP-SE-COV model, reported as men 1.48 times more likely to reoffend; area effects 0.9919 versus 1.1064 reported as 11.54% higher.

## Stated limitations
- Computational cost limited the scenarios simulated
- No simulations with non-increasing baseline intensity (only the sine generator was added) or terminal events
- Only sex is available as a covariate
- Spatial effect on the probability of recidivism not yet modeled
- Predictive power for individual risk assessment not evaluated

## Stated future work
- Random effects in the logistic part for the probability of recidivism
- Multiple crime types and escalation in severity (competing or multistate events)
- Individual risk assessment, e.g. femicide data of the Federal District Security Secretariat

## Claims and support
Models recover parameters with small bias and near-nominal coverage, improving with events and n | simulation | Tables 1-3, Section 6
Semiparametric version fits non-monotone intensities better than power law | simulation | Section 6.3
Zero inflation, spatial effects and sex in the logistic part give the best fit | application | Tables 4-5, PSIS-LOO
Men reoffend more often and with higher probability than women | application | Section 7
Peripheral areas have higher recidivism than the centre | application | Figure 9 and Section 7
Proposed models outperform traditional models and have them as special cases | application | PSIS-LOO comparison; special-case statement is asserted without proof

## Reader notes
[reader note] Equation (5) as printed multiplies the n>0 term by pi and the n=0 term is exp(-Lambda) pi + (1 - pi). That is the right mixture only if pi is the probability of being in the event-generating state; yet Section 7 interprets pi as the probability of non-recidivism and compares 0.91 with the observed proportion 0.93. The role of pi (or 1-pi) needs to be stated and the likelihood checked.
[reader note] The reported odds statement is inconsistent with the table: psi1 = -0.63182 gives, by my own calculation, exp(0.63182) of about 1.88 as the odds ratio for men versus women on the non-recidivism odds, not 1.48; the 52.0% non-recidivism for men also is not reproducible from psi0 = 2.88003 without stating the sex coding. Derived by the reader, not a paper number.
[reader note] Area ratio 1.1064/0.9919 is about 1.1154 (derived by the reader), so the text quoting 11.54% and then 11.15 expected crimes is internally inconsistent.
[reader note] Tables 4 and 5 report the same models with different estimates (tau 8.13368 versus 87.08068; 1.01647 versus 3.6530) yet an identical PSIS-LOO value 62091.52 for ZI-NHPP-SE-COV; the text refers only to Table 5 and says results come from Table 5. The tau posterior is extremely wide (0.00047 to 25.26446), so the spatial precision is weakly identified with 133 areas and a Gamma(0.01,0.01) prior; spatial conclusions rest on posterior means of effects with little shrinkage control.
[reader note] Simulation labels contain errors: C3.6 appears in text for C6.3, psi1 is stated as 1.00 in the text but 1.20 in tables, and the SDE formula omits the square root. The SE column is orders of magnitude smaller than the SDE column (for example 0.0030 versus 0.1955), which suggests the SE reported is a posterior SD of a different quantity or a unit mismatch; coverage of about 94% with such a gap is not credible without explanation.
[reader note] Simulation settings use only 2 chains with 1,000 post-warmup draws each and 300 replications, so Monte Carlo error of coverage is about 1.3 percentage points (derived by the reader); the lower coverages (89.67, 86.33) are probably real but multiplicity over many cells is not addressed.
[reader note] Individuals enter the data because they have at least one recorded crime; zero reoffences then partly reflects short follow-up after a late first offence, and time origin and entry date are not described. Without left truncation or entry-time handling, a power-law intensity on calendar time conflates recidivism with the start date. This selection by first recorded event is not modeled.
[reader note] ICAR priors are improper; the sum-to-zero constraint and the intercept confounding with the baseline scale are not discussed. Spatial and non-spatial heterogeneity are not separated (no BYM2-style term). Comparing the parametric and semiparametric models by PSIS-LOO on 23,700 individuals with differences of tens of points lacks standard errors of the difference (Vehtari et al. 2017 recommend them), and Pareto k diagnostics are not reported.
[reader note] The sex covariate placed either in the intensity or in the logistic part is fitted separately because of identifiability concerns (Diop et al. 2011); the paper never tests both parts jointly, so the conclusion that sex acts on the probability rather than the rate is model-selection, not identification.
