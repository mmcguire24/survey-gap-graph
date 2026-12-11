---
paper_id: ectj-utag006
doi: 10.1093/ectj/utag006
title: Identification and Bayesian inference for synthetic control methods with spillover effects
authors: ["Shosei Sakaguchi", "Hayato Tagawa"]
journal: The Econometrics Journal
date: 2026-09-16
source_url: https://arxiv.org/pdf/2408.00291
source_version: arXiv preprint v4 (submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1 and 2 (simulation bias, RMSE, coverage) are not in the text file; only the prose summary was seen", "Figures 1-7 not seen", "Supplementary appendix (Gibbs full conditionals, Geweke joint distribution test, prior predictive and sensitivity checks) not seen", "Some displayed equations are extracted with line breaks but are legible"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can the synthetic control method be extended to allow spillovers from the treated unit to untreated units, so that both the treatment effect on the treated unit and the spillover effects on the untreated units are identified and estimated, without dropping neighbouring units from the donor pool?

## Setup and estimand
Units i=0 (treated) and i=1,...,N (controls), periods t=1,...,T with T0 pre-treatment periods. Potential outcomes depend on the whole treatment vector. Treatment effect xi_0t = Y_0t(1,0,...,0) - Y_0t(0,...,0); spillover effect xi_it = Y_it(1,0,...,0) - Y_it(0,...,0) for untreated i. Assumption 1 is perfect fit: Y_0t(0)= alpha' Y^c_t(0) for every t. Control outcomes follow a spatial autoregressive (SAR) panel model with spatial weights w (treated to controls) and W (among controls), coefficient rho, covariates X_t and errors u_t. The standard SCM error under spillover is the weighted sum of alpha_i times (Y_it(0) - Y_it(1)).

## Data
Application I: annual state-level US per capita cigarette sales 1970 to 2000, the Abadie et al. (2010) data via Cunningham (2021) on GitHub, public; covariate is average retail cigarette price; W is a row-normalised land-border contiguity matrix from Census TIGER/Line shapefiles. Application II: World Bank DataBank African country panel, GDP per capita (constant 2015 US$), with covariates (exports, merchandise trade, trade, access to electricity, inflation, net migration); N=29 control countries with complete data from 2000 to 2015; pre-period 2000-2010, post-period 2011-2015; 2011 value for the Sudans is not computable; W is average pre-intervention bilateral trade from the IMF, normalised by the country's total trade; public. Simulation: synthetic, N in {16, 36, 64}, (T,T0) in {(30,20),(60,50)}.

## Methods
Identification: with I - rho w alpha' - rho W invertible (Assumption 3), the post-treatment counterfactual Y^c_t(0) = (I - rho w alpha' - rho W)^{-1}(I - rho W)(Y^c_t - rho w Y_0t) is recovered from observed data, giving closed forms (5) and (6) for the treatment and spillover effects that depend only on alpha, rho, w, W (not on beta or the error law). With rho=0 it reduces to standard SCM. Inference: Bayesian, two-step. Step 1 samples alpha with a horseshoe prior (Kim et al. 2020, Gibbs via Makalic and Schmidt 2015). Step 2 samples rho by a random-walk Metropolis step (LeSage and Pace) conditional on the estimated alpha, with horseshoe prior on beta and a latent factor error u_t = eta gamma_t + e_t with AR(1) factors (as in Pang et al. 2022). Effects are computed draw by draw from (5) and (6) and summarised by posterior means. The authors say joint sampling of (alpha, rho) mixed slowly because of the rho w alpha' interaction.

## Assumptions (as stated or clearly required)
- Assumption 1: exact perfect fit of the treated unit's no-treatment outcome by a linear combination of controls, at all periods including post
- Assumption 2: the error term of each control depends only on its own treatment status, so unobserved-factor spillovers are ruled out
- Assumption 3: I - rho w alpha' - rho W is full rank
- Spatial weights w and W are known a priori and correct
- Covariates X_t do not depend on treatment
- Only the single unit 0 is treated; spillover runs through outcome dependence only
- Clearly required: alpha and rho are identified from pre-treatment data (taken as given in Theorems 1 and 2)
- Clearly required: SAR structure is stable between pre- and post-treatment periods

## Evaluation design
Monte Carlo: 1000 replications, each with M=5000 MCMC draws, rook-adjacency network on an r by r board, synthetic weights alpha with large weights on units adjacent to the treated unit (0.5, -0.2, 0.4, 0.4, then 0.1/6 on six units), X and u i.i.d. N(0,1), beta=1.0, treatment effect N(1,1) added to Y_0t(0), rho in {-0.8, -0.3, -0.1, 0.0, 0.1, 0.3, 0.8}. Compared with standard SCM and the Bayesian SCM of Kim et al. (2020) on bias and RMSE of the posterior mean of the treatment effect, plus 95% credible interval coverage for the proposed method. Empirical applications compare with standard SCM.

## Key results (with numbers)
- Simulation (prose only): SCM and BSCM errors grow with the absolute value of rho, large biases and RMSEs at rho = 0.8; the proposed method has small bias and RMSE in each scenario, not increasing with rho; coverage of the 95% credible interval is close to 95% in each scenario, including T0 = 20 and large |rho|
- California Proposition 99 (1988, 25 cents per pack): proposed method gives larger negative effects than SCM; the 90% credible interval is negative for all post-treatment years; largest negative spillover in Nevada, smaller persistent ones for Idaho and Utah
- Sudan split: decline of approximately 100USD in 2012, about 7.8% of actual GDP per capita; in 2015 synthetic Sudan is about 9.5% above actual; cumulative losses 34% from 2011 to 2015; pronounced negative spillovers on Egypt and Kenya

## Stated limitations
- Assumption 2 excludes spillovers through unobserved factors; handling them would need additional structural assumptions
- Spatial weights must be specified a priori
- Full joint MCMC of all parameters was unstable, so a two-step procedure is used
- Frequentist inference is said to be inaccurate with small N or short T0 (motivation for Bayesian approach)

## Stated future work
None stated in the text.

## Claims and support
- Standard SCM is biased when SUTVA fails | proof | Section 3.1 algebra
- Treatment and spillover effects are identified given alpha and rho under Assumptions 1 to 3 | proof | Theorems 1 and 2
- Standard SCM is the special case rho = 0 | proof | Section 3.3 algebra
- Proposed estimator keeps small bias and RMSE as |rho| grows, while SCM and BSCM do not | simulation | Section 5.2, Table 1
- Credible intervals at the 95% level have close to nominal coverage | simulation | Table 2
- Proposition 99 reduced consumption in California and in neighbouring states | application | Section 6.1
- Sudan split reduced GDP per capita in the Sudans with negative spillovers on trade partners | application | Section 6.2
- Excluding neighbours from the donor pool can worsen fit and bias | argument | Introduction and footnote 6
- Assumption 3 is testable given estimators of alpha and rho | argument | Section 3.3

## Reader notes
[reader note] Theorems 1 and 2 are conditional on alpha and rho being known. Joint identification of (alpha, rho) from pre-treatment data is not shown. In the Sudan application N=29 controls and 11 pre-periods (2000-2010; derived count), so the least-squares weights in equation (2) are not unique without a penalty, and the closed form (5) depends on alpha through the inverse; the identified set of effects is not characterised.
[reader note] Because the Bayesian step 2 samples rho conditional on the estimated alpha, posterior draws of rho do not carry uncertainty in alpha and the two-step posterior is not the full posterior. The simulation coverage is reported only for a sparse alpha and correctly specified W and sum of weights is not one (derived: 0.5 - 0.2 + 0.8 + 0.1 = 1.2).
[reader note] Assumption 1 is imposed at all t including post-treatment, and Ferman and Pinto (2021) show that imperfect pre-treatment fit biases SCM; here imperfect fit also propagates through (I - rho w alpha' - rho W)^{-1}. No treatment of this.
[reader note] Cumulative loss in footnote 9 is defined as the sum over 2011 to 2015 of 100 times xi/Y(0), a sum of annual percentages, yet 2011 is stated to be uncomputable for the Sudans. The 34% figure is therefore a sum of percentages over a window whose first year is missing; the introduction calls 9.5% a decline whereas the results section measures it as synthetic being 9.5% above actual (different base). These are reporting issues.
[reader note] Sudan trade-based W averages pre-intervention trade, but trade partners are the very channel for the claimed spillover; W is treated as exogenous and no sensitivity to W (contiguity versus trade versus distance) is shown. Effects on Egypt and Kenya inherit that choice.
[reader note] Simulation DGP matches the model exactly (SAR with correct W, Gaussian errors), so robustness to misspecification is untested. Credible-interval coverage is a Bayesian-frequentist hybrid; no placebo or permutation inference is offered, and no multiplicity control for the many unit-by-year spillover effects shown in Figures 3 and 5. The 90% interval is used in Application I and 95% in the simulation.
[reader note] Survey relevance: the outcomes are aggregate sales and GDP, not survey estimates. For use with survey-based area outcomes (state estimates from a complex design) the direct estimates carry sampling error that enters both alpha-hat and rho-hat as errors in variables; the paper is silent on this.
