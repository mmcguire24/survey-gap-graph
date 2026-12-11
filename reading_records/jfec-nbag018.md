---
paper_id: jfec-nbag018
doi: 10.1093/jjfinec/nbag018
title: Interpretable Bayesian Machine Learning for Assessing the Effects of Climate News Shocks on Firm-Level Returns
authors: ["Luca Barbaglia", "Lorenzo Frattarolo", "Niko Hauzenberger", "Dominik Hirschbuehl", "Florian Huber", "Luca Onorante", "Michael Pfarrhofer", "Luca Tiozzo Pezzoli"]
journal: Journal of Financial Econometrics
date: 2026-09-17
source_url: https://strathprints.strath.ac.uk/97442/1/Barbaglia-etal-JFE-2026-Interpretable-Bayesian-machine-learning-for-assessing-the-effects-of-climate-news-shocks.pdf
source_version: submitted version in institutional repository (CC BY); the text carries the publisher's header, but this copy is the repository version, so the published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-8 (only captions seen)", "supplementary appendix (data, sentiment method, keywords) not in the text file", "some equations garbled by extraction (the sampler moments for the exposures use garbled notation)", "results said to be available on request (variance shares) are not shown"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do firms' exposures to climate-related news shocks depend nonlinearly on firm characteristics (sector, carbon intensity), and can a Bayesian sum-of-trees prior on the exposure function reveal threshold and asymmetric effects that linear asset pricing models miss?

## Setup and estimand
Monthly excess returns of M firms follow a static factor model: returns load on a scalar climate news shock x_t (exposure phi_i), on observed factors (Fama-French five plus momentum) and on latent factors, with Gaussian diagonal pricing errors. Each exposure phi_i is drawn around a mean mu(z_i), where z_i holds time-invariant effect modifiers (sector, log carbon intensity), and mu is a sum of regression trees (BART) used as a hierarchical prior. Targets: firm-level exposures phi_i, sector-average exposures, the function mu (counterfactual curves over carbon intensity by sector), and the covariance implied by the model for minimum-variance portfolios.

## Data
Six US newspapers (New York Times, Wall Street Journal, Washington Post, Chicago Sun-Times, San Francisco Chronicle, Dallas Morning News), December 2015 to December 2022, about 7 million articles after excluding sports, from Dow Jones Factiva (proprietary). Aspect-based sentiment for climate change and natural disasters, aggregated to monthly, then AR(1) residuals (natural-disaster series also gets a May 2020 to end-2020 dummy). Returns: M=433 large US non-financial stocks with complete data, LSEG Datastream (proprietary), winsorized at the 1% and 99% levels and demeaned. Factors: Fama-French five plus momentum (public). Characteristics: NAICS sector grouped into ten sectors, Scope 1 CO2 emissions over net sales (log scale; grid 1.96 to 15.50). Replication package without proprietary data on GitHub.

## Methods
Static factor model with observed and latent factors. Exposure phi_i ~ N(mu(z_i), theta_i^2); mu approximated by S=250 BART trees with the Chipman-George-McCulloch priors (default settings). Horseshoe priors on factor loadings and on the exposure variances theta_i^2; inverse gamma priors (0.01, 0.01) on pricing-error variances. Gibbs sampler with Metropolis-Hastings tree updates; 40,000 iterations with the first 20,000 discarded. Variable importance by posterior count of splitting-variable use; partial-dependence style counterfactual curves of E(phi_i) over a 250-point carbon grid by sector; minimum-variance portfolio from the implied covariance, compared with OLS factor model and equal weights.

## Assumptions (as stated or clearly required)
- Returns follow the linear static factor structure with Gaussian errors and diagonal error covariance
- Latent factors q_t are standard normal and independent of the climate shock x_t (implicit)
- The AR(1) residual of the sentiment series is a valid exogenous news shock
- Exposure is time invariant and depends only on sector and carbon intensity
- Scope 1 emissions intensity is an adequate carbon measure
- Firms with complete data (433 stocks) represent the large-cap US universe
- Tree prior hyperparameters are default and not tuned

## Evaluation design
No simulation study. Application to 433 stocks: firm-level exposure plots with 68% posterior credible intervals, sector-average exposure table, tree-count variable importance, counterfactual exposure curves by sector, and a minimum-variance portfolio comparison (mean, standard deviation, Sharpe, Sortino, sector weights) against OLS and equal weights, for the natural disaster indicator only. Robustness with volume and interaction indexes and the ABBI index is described in a footnote without numbers on exposures.

## Key results (with numbers)
- Shocks to the two news indicators produce significantly negative exposures for roughly 40 firms (10%) for climate change and roughly 60 firms (15%) for natural disasters, about 100 cases in total; around 20 firms per index show positive exposures
- Table 1 sector medians (68% CI): Information climate change -0.2173 (-0.3249, -0.1124); Mining and Oil climate change -0.1989 (-0.3917, -0.0278); Others -0.1523 (-0.2537, -0.0618); Manufacturing 3 climate change 0.1327 (0.0273, 0.2155)
- Natural disaster: Transportation -0.2023 (-0.3301, -0.0635); Insurance -0.1513 (-0.2458, -0.0638); Manufacturing 1 -0.1192 (-0.2162, -0.0412); Retail -0.1296 (-0.2224, -0.0298); Mining and Oil -0.1485 (-0.2906, 0.0247)
- Carbon intensity is used as a splitting variable roughly 1.5-2 times more often than sector for the climate indicator
- In manufacturing, natural-disaster exposure is flat until a carbon intensity score of around 10, roughly 22,000 tons of CO2 per million dollars, then strongly negative
- Correlation of the authors' interaction index with ABBI is 0.59 and with their pure sentiment measure approximately 0.04
- Table 2 (BART, OLS, EW): mean 0.009, 0.012, 0.013; S.D. 0.031, 0.042, 0.054; Sharpe 0.299, 0.296, 0.236; Sortino 0.536, 0.492, 0.358
- Table 3: Utilities weight 0.24 under BART against 0.10 (OLS) and 0.07 (EW); Mining and oil -0.01 and Transportation -0.01 under BART

## Stated limitations
- Time-varying exposures and cross-sector spillovers are left out because of the short sample
- Scope 1 emissions may misrepresent the Information sector (Scope 3 more relevant)
- Sector Others is too heterogeneous to conclude
- Textual indicator may not capture heterogeneity across green firms, so evidence for the ESG preference shift is weak
- Portfolio implications left for later work

## Stated future work
- Time-varying factor loadings and exposures
- Production-network spillovers of climate risk
- Other systematic factors (macro surprises, COVID-19 lockdowns)
- Fuller portfolio management analysis

## Claims and support
Climate risks have nonlinear and asymmetric effects on returns | application | Sections 3.1 to 3.3, Figures 3-7
High-polluting sectors, especially via natural disaster news, are hit hardest; highest polluters most | application | Figures 5 and 7, Table 1
Effects are economically and statistically significant | application | 68% credible intervals in Figures 3-5, Table 1
Results support the investor overreaction hypothesis more than ESG preference shift | argument | Conclusions
BART exposure model gives a better minimum-variance portfolio than OLS and equal weights | application | Table 2, Figure 8
BART captures nonlinearities that linear frameworks hide | argument | Sections 1 and 3.3 (no linear comparison of exposure function shown)
Sampler gives valid posterior draws | citation | Section 1.4, refers to Chipman et al. and Makalic-Schmidt

## Reader notes
[reader note] The text says natural-disaster aggregate effects are homogeneously and significantly negative for most business segments with the sole exception of Manufacturing 2, but Table 1 shows 68% intervals covering zero also for Information, Mining and Oil, Others and Utilities (e.g. Mining and Oil -0.1485 with interval upper end 0.0247). The text also calls Mining and Oil climate effects 'homogeneously significant', yet the table wording cannot support homogeneity, only a significant sector mean.
[reader note] 'Statistically significant' means a 68% posterior credible interval excluding zero, about one standard deviation. With 433 firms and two indicators and no multiplicity control, many exclusions are expected by chance alone; and the exposure shrinkage (horseshoe toward mu(z)) makes the nominal frequentist meaning of the interval unclear. Compare Benjamini-Hochberg or posterior-error-probability thresholds.
[reader note] Identification of phi relies on x_t being orthogonal to the latent factors q_t. If the news shock is correlated with common return movements (e.g. the COVID-19 period, with a dummy only for the disaster series), phi_i is confounded; the latent factor with unit variance can absorb or mimic x_t. No sensitivity analysis is shown.
[reader note] x_t is an estimated AR(1) residual (generated regressor, Pagan 1984) and the news sentiment is itself a noisy measure; uncertainty from both steps is ignored, so intervals are too narrow. Measurement error also attenuates exposures.
[reader note] Sample length is 85 months with 433 assets, so the covariance is low rank by construction; the minimum-variance portfolio in Table 2 is not clearly out-of-sample (no estimation window or rebalancing rule stated), and no standard errors are given for Sharpe or Sortino differences. With T near 85, the standard error of a monthly Sharpe ratio is large (Jobson-Korkie, Lo 2002), so 0.299 versus 0.296 cannot be distinguished. [derived] Table 2 mean over S.D. gives about 0.29 for BART and about 0.24 for EW, consistent with the printed ratios; OLS gives about 0.29, close to the printed 0.296.
[reader note] The nonlinear threshold around a score of 10 is read from partial-dependence style curves; trees give step functions, and posterior bands outside the observed range of each sector are extrapolation by the tree prior (the paper flags this). Sample sizes by sector are not reported, so thresholds may rest on a few firms. Variable-importance counts by splitting frequency are known to be biased toward continuous variables with many cut points relative to a categorical sector variable, so the 1.5-2 times claim is weak evidence of relative importance.
[reader note] Survivorship: only firms with complete data over 2015 to 2022 and available Scope 1 data are kept; emissions reporting is correlated with firm size and disclosure quality, so selection into the sample may drive the carbon effect. Emission intensity is averaged over time but treated as time-invariant while news shocks vary.
[reader note] No comparison with a linear-interaction exposure model (Kelly, Pruitt, Su 2019 style) on predictive or likelihood grounds is reported, so the claim that nonlinearity matters rests only on the portfolio exercise. Priors (S=250, f=2) are defaults with no sensitivity check.
[reader note] Extracted text of the sampler step for phi uses Z'Z with sigma_x^2 where one would expect x'x scaling (likely notation inherited from a regression form); I could not verify this against the published equation.
