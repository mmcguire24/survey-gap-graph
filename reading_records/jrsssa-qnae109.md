---
paper_id: jrsssa-qnae109
doi: 10.1093/jrsssa/qnae109
title: Spatio-temporal quasi-experimental methods for rare disease outcomes: the impact of reformulated gasoline on childhood haematologic cancer
authors: ["Sofia L. Vega", "Rachel C. Nethery"]
journal: JRSS A
date: 2025-10
source_url: https://arxiv.org/pdf/2307.09546
source_version: arXiv preprint (v2, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (Tables S1-S10, Figures S1-S4, Sections S.1-S.4) not in text file", "Figures 1 and 2 not visible (only captions)", "bold formatting of best results in Table 2 lost in extraction", "some equations are garbled by extraction (Eq. 1, ATT formula)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do standard quasi-experimental panel methods (matrix completion, synthetic control) break down when the outcome is a rare count, and can Bayesian matrix completion with spatial and temporal priors on the latent factors recover counterfactuals better and quantify uncertainty? Applied question: did the US reformulated gasoline program reduce childhood and young adult leukemia and lymphoma incidence?

## Setup and estimand
County-by-year panel; treated counties at post-treatment times have their untreated potential outcome Y_it(0) set to missing and imputed from a low-rank factor model. Estimand is the average treatment effect on the treated (ATT), averaged over treated counties and times, by state, and by time point, computed from posterior draws as treated observed minus imputed counterfactual. Rates are read as cases per 100,000.

## Data
SEER cancer registry county-level incidence of childhood leukemia (ages 0-9) and lymphoma (ages 0-29), plus California Cancer Registry data for leukemia; annual, study period 1988 to 2003; percent Hispanic from the US Census Bureau as a time-varying covariate. After restricting to counties with more than 1 pre-treatment case: 131 counties (leukemia) and 184 counties (lymphoma). Access: restricted by data use agreements, obtainable by request from SEER and the California Cancer Registry. Simulations use population counts for New Mexico counties (public census data) and the real New Mexico adjacency matrix.

## Methods
Six Bayesian matrix completion models with negative binomial likelihood, log link, population offset, county and year effects and a latent factor term U_i'V_t. Priors: 1 independent normal; 2 spatial ICAR on loadings; 3 ICAR on loadings and temporal ICAR on factors; 4 ICAR plus AR(1); 5 Laplace (fused lasso type); 6 ICAR plus AR(1) with a multiplicative gamma shrinkage prior so the number of factors K is chosen adaptively. Fitted with Hamiltonian Monte Carlo in rstan. Optional pre-processing step replaces each county series with a Poisson natural-spline (5 df) smooth. Compared with Athey et al. matrix completion (gsynth), generalized synthetic control, augmented synthetic control, ALS, soft impute, nuclear norm and SVT.

## Assumptions (as stated or clearly required)
- SUTVA (no interference, single version of treatment), causal consistency
- Latent ignorability and conditional exchangeability
- Unobserved time-varying confounders captured by a small number of latent factors
- Confounder trends do not change differentially between treated and control units after treatment
- No anticipation (relaxed in a sensitivity analysis treating 1990 as treatment start)
- Latent factors have spatial and temporal smoothness structure
- California treated as a whole from 1995 to avoid spillover and anticipation concerns

## Evaluation design
Simulation: N = 29 counties, T = 15 years, 6 treated units starting at t = 9, K = 3 true factors with Leroux-type CAR structure (rho = .99), Poisson outcomes with alpha = -5 (non-rare) and alpha = -7 (rare), 100 datasets per setting, tau^2 = 0.1 (main) and 0.08 (supplement). Fitted K under-specified (1), correct (3), over-specified (7). Metric: average absolute percent bias of estimated counterfactuals. Real-data application with 2,000 HMC iterations and 1,000 burn-in; K = 2 chosen from a principal components look; sensitivity to treatment year 1990, to K = 3 or 4, and to smoothing the treated outcomes.

## Key results (with numbers)
Simulation (Table 2): bias is about 2-3 times larger for rare than non-rare outcomes. Non-rare, unsmoothed: Space K=3 10.69, Space-Time AR K=3 10.32, Athey MC K=3 14.14. Rare, unsmoothed: Space K=3 29.38, Space-Time AR K=3 28.94, Space-Time Shrinkage 29.94, Athey MC K=3 32.22. Lasso with K = 7 reaches 57.03 and ALS K = 7 reaches 52.46 in the rare unsmoothed setting. Soft Impute MC gives 99.33 non-rare. Temporal pre-smoothing does not generally help; K matters little for most models. Application (Table 3): Space-Time AR overall lymphoma ATT -1.00 (-1.40, -0.57); Connecticut -1.13 (-1.73, -0.55); California -0.80 (-1.29, -0.27). All overall lymphoma intervals exclude zero (Athey MC -1.16 (-2.22, -0.10), Vanilla -1.46 (-2.42, -0.70)). Leukemia overall: Space-Time AR 0.05 (-0.61, 0.64), Vanilla 0.58 (-0.71, 1.54), Space-Time Shrinkage 0.38 (-0.78, 1.57); inconclusive. Pre-treatment lymphoma ATT shows a possible decline starting around 1993; using 1990 as treatment year gives the same conclusions.

## Stated limitations
- No cross-county migration information, so exposure misclassification is possible (diagnosis county may differ from exposure county)
- SUTVA may fail: treatment intensity differs between urban and rural areas, and commuting can cause interference
- County-specific effects are too unstable to report
- None of the fitted models is the true data generating model
- Existing methods may be adequate when the spatio-temporal component contributes little variance

## Stated future work
- Extend spatio-temporal matrix completion to network effects (interference)
- Apply to other local environmental regulations as quasi-experiments

## Claims and support
Existing matrix completion and synthetic control methods have 2-3 times larger bias with rare outcomes | simulation | Table 2
Bayesian spatio-temporal MC models give lower bias than existing methods in rare settings | simulation | Table 2
Space and Space-Time AR models are the most consistent performers | simulation | Table 2, text Section 3.2
Shrinkage prior removes the need to specify K with comparable performance | simulation | Table 2, Model 6
Temporal pre-smoothing does not improve performance | simulation | Table 2
Reformulated gasoline reduced childhood and young adult lymphoma incidence | application | Table 3
No effect on childhood leukemia | application | Table 3 (inconclusive intervals, so absence of effect is not shown)
Bayesian inference gives straightforward valid uncertainty | argument | Introduction, Discussion; coverage not simulated
U and V non-identifiability does not affect prediction identifiability | citation | refs 26, 27

## Reader notes
[reader note] The simulation reports only average absolute percent bias; no variance, RMSE, or credible interval coverage is reported, although uncertainty quantification is a headline advantage. Coverage of the 95% credible intervals in rare-count settings is untested.
[reader note] Only 100 replications and 6 treated units; Monte Carlo error on the bias averages is not given, and differences such as 28.94 vs 29.38 are likely within noise. The ranking claims rest on 'five bold numbers', which cannot be checked in the extracted text.
[reader note] Competing methods are fitted to rates rather than counts (no offset), while Bayesian models use counts and the offset and the data are generated from a Poisson with that offset. The comparison confounds likelihood choice with the prior structure. The data generating model also uses the same CAR factor form as the proposed priors, favouring them.
[reader note] Average absolute percent bias is a bias-in-level measure of the counterfactual, not of the ATT; with rare outcomes near zero, percent errors are dominated by low-rate counties.
[reader note] Inconsistency: the text lists the lymphoma treated counties as 5 California plus 8 Connecticut and 155 controls, which does not sum to the 184 counties stated afterwards. The control states named (Idaho, Minnesota) are not among the SEER registries listed earlier (Iowa, Michigan are listed instead).
[reader note] Table S9 is cited both for the temporal smoothing results and for the increased K sensitivity results, so one reference is wrong. Table 3 has leukemia estimates positive and lymphoma negative; the text says leukemia has 'no effect', but wide intervals only fail to reject.
[reader note] The decline in lymphoma pre-treatment ATT around 1993 means the baseline fit is imperfect; explaining it by anticipation is plausible but post hoc. K = 2 is chosen from a principal components look at the outcome matrix including post-treatment treated cells, a mild form of data snooping.
[reader note] The interpretation 'decreased by an average of 1 case per 100,000' relies on the ATT being on the rate scale after averaging negative binomial draws; with 9 registries and treated counties in only two states, the effective number of independent treated clusters is tiny, so state-level shocks cannot be separated from treatment. Known results on DiD inference with few treated clusters (Conley and Taber 2011) suggest model-based posterior intervals may be too narrow.
[reader note] Parallel to Xu (2017) generalized synthetic control inference: the Bayesian approach needs correct model specification for validity, contrary to the claim that inference needs no strict assumptions. No multiplicity control across six models, two diseases and several state splits.
