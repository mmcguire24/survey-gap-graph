---
paper_id: jrsssa-qnae066
doi: 10.1093/jrsssa/qnae066
title: Bias and excess variance in election polling: a not-so-hidden Markov model
authors: ["Graham Tierney", "Alexander Volfovsky"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2206.14570
source_version: arXiv preprint v2 (submitted version, 18 Feb 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-6 (images not in text; only captions and surrounding prose seen)", "Prior and Stan code details only in the GitHub repository, not read", "Possible differences between the preprint and the published JRSS A version"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How can directional error (bias) and excess variance of pre-election polls be estimated without the answer depending on how many days of polling before the election are included, and without mistaking real shifts in voter preferences for polling error?

## Setup and estimand
Poll i in election r, taken t_i days before the election, reports the Republican share of the two-party intended vote y_i with n_i two-party respondents. The election result v_r is treated as known. Estimands are the election-day bias alpha_r (expected overstatement of Republican support by a poll on election day) and the excess variance tau_r (additive, beyond binomial). Preferences theta follow a reverse random walk from the election result.

## Data
Presidential state-level polls: the 100-day sample of Shirani-Mehr et al. (2018) for 2004 to 2012, extended with 2016 and 2020 polls for the 100 days before each election collected by the Economist. US Senate polls from Chen, Garnett and Montgomery (2022), elections 1992 to 2020. Units: individual polls (share, n). Public; the authors say data and code are on GitHub.

## Methods
Three models share y_i ~ N(p_i, p_i(1-p_i)/n_i + tau_r^2). M1 static: p_i = v_r + alpha_r. M2 linear (Shirani-Mehr et al.): logit(p_i) = logit(v_r) + alpha_r + beta_r t_i. M3 random walk (proposed): p_i = theta_{r,t_i} + alpha_r, theta_{r,t+1} ~ N(theta_{r,t}, gamma_r^2), theta_{r,0} = v_r, clipped to [0,1]. Hierarchical normal and half-normal priors on alpha, tau, gamma across elections; fitted in Stan by Hamiltonian Monte Carlo with a reparameterization. Analytic result: with large n_i, the posterior mean of alpha under M3 is a weighted average of y_i - v_r with weights from Sigma = tau^2 I + gamma^2 T, T_ij = min(t_i, t_j); static model gives equal weights; linear model has no such form.

## Assumptions (as stated or clearly required)
- Poll error is normal with variance binomial plus additive tau^2
- Preferences follow a Gaussian random walk with election-specific step size gamma_r
- Bias alpha_r is constant over time within an election
- The election result equals the latent preference at t = 0, so any gap between poll population and actual electorate (turnout) goes into alpha
- Polls are conditionally independent given the latent path (no house effects)
- Third-party and undecided voters are dropped by using the two-party share
- Exchangeability of elections through hierarchical priors

## Evaluation design
Each model is refit for 60 cutoffs T in {1,...,50, 55,...,100} days. Estimates are compared for two example elections (Pennsylvania 2008, Florida 2016), across all contests at T = 21, and through regressions of linear-model error on random-walk error for cutoffs 14 to 28 days, with state, year and cutoff fixed effects. Range of estimates across cutoffs 14 to 28 is compared between models.

## Key results (with numbers)
- Abstract: previously reported bias estimates in Presidential elections were too extreme by 10%, in Senatorial elections by 25%, and excess variability was also overstated.
- Polls overstated Democratic support by approximately 2 percentage points in 2016 and 2020 Presidential elections; no systematic over- or understatement across state-level contests.
- Approximately 19% and 43% of polls conducted in the final 100 days fall in the final 7 and 21 days respectively.
- Linear model implies margin of error for large polls about 2 to 3 times larger than the random walk model in Presidential elections.
- Table 1 (Presidential, 3,186 observations): coefficient on random-walk error 1.108 (0.004), 1.108 (0.004), 1.122 (0.003), 1.129 (0.003); constants 0.568, 0.459, 0.399, 0.283; R2 0.983, 0.983, 0.982, 0.977.
- Table 2 (Senatorial, 2,592 observations): coefficient 1.248 (0.005), 1.248 (0.005), 1.256 (0.005), 1.260 (0.005); constants 0.508, 0.405, 0.497, 0.433; R2 0.977, 0.975, 0.973, 0.965.
- All coefficients differ from 1 with p < 0.001.
- 75% of Presidential and 82% of Senatorial elections have wider ranges of error estimates across cutoffs under the linear model than under the random walk model.

## Stated limitations
- Does not attribute error to poll features (house effects, sample frame) or state features; this would need more data sharing across elections
- Logit transform omitted; clipping used only to protect early MCMC draws
- Simple models can be valid when preferences are constant or linear

## Stated future work
- Decompose alpha into poll-specific indicators or state-level covariates X_r beta_r
- Use the model for forecasting by placing a prior on v_r
- Debias current polls with the estimated error

## Claims and support
Random walk model estimates are much less sensitive to the cutoff window than static or linear models | application | Figures 4 and 6, Section 5
Linear model overstates election-day error by about 10% (Presidential) and 25% (Senate) | application | Tables 1 and 2
Linear and static models conflate preference shifts with bias and excess variance | argument | Section 4.2 and Figure 4 examples
Posterior mean of alpha is a time-weighted average of poll errors | proof | Equations 5 to 8 (large n_i, flat prior, single poll or Gaussian multiple polls)
Bias parameter is interpretable and invariant to the election result | argument | Section 4.1
Polls overstated Democrats by about 2 percentage points in 2016 and 2020 | application | Section 5, Figure 5
Excess variance is much smaller than traditional estimates | application | Figure 5

## Reader notes
[reader note] The Tables 1 and 2 standard errors treat each (state, year, cutoff) row as independent, yet the 15 cutoffs of one election share almost all their polls and both estimates are posterior means from the same data. Clustering by election would inflate standard errors; the p < 0.001 against 1 is therefore overstated. Also, regressing one noisy estimate on another is subject to attenuation, so the slope is not a clean measure of relative extremeness.
[reader note] The linear model's alpha is on the logit scale and is mapped to percentage points with v_r, whereas the random-walk alpha is additive. Part of the ratio of 1.1 to 1.26 may come from this scale mapping and not from preference misspecification. A simulation with data generated from a logit-linear truth would show which.
[reader note] Identification: alpha is separated from preference drift only because theta_0 = v_r is anchored and bias is constant in time. If the poll-versus-electorate gap itself changes in the last weeks (turnout shifts, late deciders), alpha is not separable, and the random-walk variance is the only absorber. The paper does not test this, nor the Gaussian random-walk form (no mean reversion, no jumps).
[reader note] The paper claims low sensitivity to T but shows this on two example elections and by range summaries, with no truth benchmark. Insensitivity is not unbiasedness; a model that heavily down-weights all but the last few polls will be stable by construction.
[reader note] Notation is inconsistent: tau_r^2 gets a half-normal on the variance and the text writes N+(0, sigma_tau) for gamma, and Equation 6 uses variance t_i gamma_r^2 while Equation 3 indexes the walk with t+1 forward from the election. The counts 3,186 and 2,592 are not multiples of 15 cutoffs, so some elections lack some cutoffs; this is not explained.
[reader note] No house effects: Jackman (2005) shows house effects matter when aggregating polls, and omitted house effects would inflate tau. Compared with the linear model, the random walk can absorb house variation into gamma too.
[reader note] Percentage statements (10%, 25%, 2 to 3 times) are summaries read off regression slopes and figures; no interval is given for the 2 percentage point national bias.
