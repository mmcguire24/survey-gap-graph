---
paper_id: jrsssa-qnaf004
doi: 10.1093/jrsssa/qnaf004
title: Methods for estimating the exposure–response curve to inform the new safety standards for fine particulate matter (Discussion Paper)
authors: ["Michael A. Cork", "Daniel Mork", "Francesca Dominici"]
journal: JRSS A
date: 2025-10
source_url: https://europepmc.org/article/PMC/12433667
source_version: publisher version (PMC open access copy of the published version)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 (bias/RMSE plots, balance plots, estimated ERCs) not in text; results read only from prose", "Online supplementary material (Figures S1-S11, Section S3 on second-moment entropy balancing, CausalGPS details) not available", "Mathematical notation extracted one symbol per line; equations reconstructed by reading", "No numerical bias/RMSE tables exist in the text"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Which estimators of the exposure-response curve (ERC) for a continuous exposure recover the truth under plausible confounding and effect heterogeneity, and what shape does the PM2.5 to all-cause mortality ERC have in Medicare data?

## Setup and estimand
Continuous exposure E, potential outcome Y(e); estimand is the population ERC R(e)=E[Y_i(e)]. Identification by unconfoundedness given X, positivity of the conditional exposure density over the exposure range, and SUTVA. Seven estimators: linear, GAM (spline with four degrees of freedom), change-point regression, each with and without entropy-balancing continuous-treatment weights (top 0.5% of weights truncated), plus GPS caliper matching (CausalGPS, gradient-boosted GPS).

## Data
Simulation: six covariates (four standard normal, one discrete uniform on minus 2 and 2, one continuous uniform on minus 3 to 3); four exposure models (linear, heavy-tailed with t(3) noise, nonlinear, interaction); six outcome means (linear, sublinear 5log(E+1), threshold 1.5E[E>5], each with and without exposure-confounder interaction), Gaussian noise with standard deviation 10; N = 200, 1000, 10,000; 1,000 replicates per scenario; 72 scenarios. Application: Medicare enrolees 2000 to 2016, over 68 million people in 31,414 ZIP codes, over 500 million person-years; annual PM2.5 predicted by an ensemble model (Di et al. 2019), range 0.01 to 30.92, 5th and 95th percentiles 4.26 and 15.04, top and bottom 5% trimmed; 10 ZIP/county confounders plus four meteorological variables, region and year indicators. Access: simulation code and processing code public on GitHub; Medicare individual data restricted (the paper reuses a previously identified dataset).

## Methods
Simulation scores absolute bias and RMSE of the estimated curve averaged over M=100 equally spaced exposure points in 0 to 20, averaged over S=1,000 replicates. Covariate balance judged by mean absolute weighted correlation below 0.1. Application: ZIP-code-year log mortality rate outcome (zero rates replaced by half the minimum rate), weighted by person-time, balancing weights at ZIP-year level, second-moment entropy balancing, point-wise Wald 95% bands from an M-out-of-N block bootstrap (blocks are ZIP codes, M=N/log(N)) that recomputes weights and outcome model each time. A data-informed simulation draws N=10,000 Medicare records with observed exposure and six covariates and generates outcomes from the six mean models.

## Assumptions (as stated or clearly required)
- Unconfoundedness given measured covariates (stated as unverifiable)
- Positivity of exposure density (handled by 5%/5% trimming)
- SUTVA, no spillover
- Region and year indicators adequately absorb residual spatial and temporal confounding
- Exposure measurement error in the predicted PM2.5 is ignored
- ZIP-level exposure assigned to all individuals in the ZIP code

## Evaluation design
Full factorial simulation (4 exposure x 6 outcome x 3 sample sizes), 1,000 replicates each; additional data-informed simulation; application to Medicare comparing estimators visually (ERC and relative mortality versus 12 ug/m3). No coverage of the bootstrap bands is evaluated and no Monte Carlo error is reported.

## Key results (with numbers)
- Covariate balance with CausalGPS (mean absolute correlation below 0.1): 26% of simulations at N=200, 67% at 1,000, 93% at 10,000; entropy weights balanced almost always.
- No interaction, linear ERC: linear model has least bias and RMSE; CausalGPS has highest bias and RMSE.
- With exposure-confounder interaction, causal methods beat regression in bias for linear and heavy-tailed exposure; first-moment entropy weights increase bias when exposure is nonlinear in confounders; CausalGPS has low bias there but high RMSE and variability.
- Sublinear ERC: GAM lowest RMSE even when biased; GAM entropy stays biased under interaction, attributed to knot placement with four knots; only CausalGPS captured the curve in nonlinear and interaction exposure settings.
- Threshold ERC: change-point estimators least biased without interaction; few estimators capture the threshold under interaction.
- Second-moment entropy balancing removes the bias in nonlinear and interaction exposure settings (supplement); may fail to converge in small samples.
- Application: change-point models failed to converge on the full data; GAM entropy and CausalGPS show steep rise in mortality at low PM2.5, plateau at higher; CausalGPS has a more gradual decrease from 9 to 12 ug/m3 and a sharp decrease below 9; all estimators project lower relative mortality below the current 12 ug/m3 standard.
- E-value from prior work on the same data: unmeasured confounder needs at least a 1.32-fold risk ratio to explain away the effect.

## Stated limitations
- Conclusions rest on simulations of a limited set of data-generating processes
- Estimator choice restricted to widely available software
- Unconfoundedness is unverifiable; unmeasured confounding may remain despite region and year indicators

## Stated future work
- More knots near the nonlinear region for GAM estimators (suggested, not done)
- Higher-moment entropy balancing with a flat-ERC diagnostic as balance check

## Claims and support
Regression not in a causal framework is unsuitable when effects are heterogeneous | simulation | Section 3.1, Figures 1-4
Second-moment entropy balancing fixes the bias for nonlinear exposure models | simulation | supplement S3 (not seen)
CausalGPS or GAM entropy recommended for large N with unknown ERC form | simulation | Section 4.1.5
CausalGPS performs poorly at small N | simulation | balance 26% at N=200, Figures S3-S4
GAM entropy bias in sublinear case is due to knot placement | argument | Section 4.1.3, not tested
Data-informed simulation corroborates main simulation | simulation | Section 3.1.5
PM2.5-mortality ERC is sublinear at low concentrations and a threshold model is unlikely | application | Figure 6 (change-point failed to converge)
Stricter standards could avert premature deaths | argument | Section 4.2, no counterfactual death count computed
Results robust to unmeasured confounding | citation | E-value of 1.32 from earlier papers

## Reader notes
[reader note] Abstract and Discussion state that change-point and threshold models are unlikely, yet change-point models did not converge in the application, so a threshold is not tested; the evidence is only the shape of other fits.
[reader note] The text says 'five statistical approaches' were applied to Medicare data, while seven estimators are described; five are plotted since two change-point estimators failed.
[reader note] The Discussion cites Figure 2 for entropy balancing eliminating correlation, but Figure 2 is the sublinear bias plot; balance is Supplementary Figure S1. Reporting inconsistency.
[reader note] The recommendation of second-moment entropy balancing rests on supplement S3, and the application uses it while the simulation main figures use first-moment weights, so the application method was not the one evaluated in the main simulation.
[reader note] The bias metric averages the absolute bias over exposure points and the linear model is claimed unbiased under nonlinear exposure with interaction in the outcome; that holds only if the interaction terms are uncorrelated with E in the sense that additive OLS recovers the average slope; no derivation is given, and the heterogeneity here is mild (coefficients 0.1).
[reader note] RMSE is mean over points of the root MSE; single summary metrics hide the shape error, as the authors admit. No Monte Carlo standard errors, no interval coverage of the M-out-of-N bootstrap Wald bands (Politis and Romano subsampling, Bickel et al. m-out-of-n) although the application reports 95% bands; the m-out-of-n bootstrap with rescaling requires known convergence rate, and Wald bands with m=N/log(N) need a variance rescaling that is not described.
[reader note] Unconfoundedness is the only identification route; ZIP-level exposure assigned to individuals, and outcome is log of a rate with zeros replaced by half the minimum rate, a data-dependent substitution that shifts the log scale; Jensen bias between mean of logs and log of mean mortality is ignored in an ERC defined on the mean potential outcome.
[reader note] The simulation outcome is Gaussian homoskedastic with a 20-point intercept and a single covariate coefficient set, so it is a narrow design with weak confounding; four-knot GAM tests may be undermining GAM rather than the estimator class.
[reader note] The policy statement about preventing premature deaths is not supported by any computed estimate in the paper; relative mortality curves compared to 12 ug/m3 are estimated only for the Medicare population aged 65 and over, which limits transport to the general population.
[reader note] Exposure is a modelled prediction with error; classical-type error attenuates or distorts the low-exposure slope, relevant to the sharp rise claimed at low concentrations.
