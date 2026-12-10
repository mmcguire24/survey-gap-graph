---
paper_id: jrsssa-qnae046
doi: 10.1093/jrsssa/qnae046
title: Probabilistic scenario-based assessment of national food security risks with application to Egypt and Ethiopia
authors: ["Phoebe Koundouri", "Georgios I. Papayiannis", "Achilleas Vassilopoulos", "Athanasios N. Yannacopoulos"]
journal: JRSS A
date: 2025-04
source_url: https://mpra.ub.uni-muenchen.de/122007/1/MPRA_paper_122007.pdf
source_version: author accepted manuscript (MPRA paper 122007; text also carries arXiv 2312.04428v2 stamp); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["all figures (Figures 1-13) not visible; only captions and the authors' verbal description of them were read", "Figure 9 and Figures 11-12 numerical values not available", "no supplementary material or code; fitted-model diagnostics beyond Tables 9-10 not given", "some equations (CES production function, equation 2) are garbled in extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can national food security risk be projected to 2050 as a probabilistic, scenario-based index that combines Bayesian probabilistic population projections, a macroeconomic model, climate pathways and a robust aggregation across scenarios, and what does it say for Egypt and Ethiopia?

## Setup and estimand
Each SSP-RCP scenario is treated as a probability model Q for risk factors Z (population by age and sex, temperature, precipitation). The target is a Food Security Risk Index I = [1/(1+gamma) * (CR/QFSC) + gamma/(1+gamma) * W] * 100%, where CR is minimum daily caloric requirement from population pyramids, QFSC is food system capacity (FAO total food supply) and W is water stress (SDG 6.4.2). Within-scenario risk is E_Q[Phi(Z)]. Across-scenario risk is a convex (variational) risk measure with a Wasserstein-distance penalty, approximated by the expectation under the Wasserstein barycenter of the six scenario distributions with credibility weights.

## Data
FAO (FAOSTAT) food supply, production, imports, exports, agricultural land; World Bank GDP per capita (constant 2015 USD), total labour, agricultural labour share (ILO estimates), population; Climate Knowledge Portal annual temperature and precipitation; water stress (SDG 6.4.2, FAO/AQUASTAT via World Bank). Calibration period 1990-2018, annual, two countries (Egypt, Ethiopia), about 29 annual observations per series. Projection period 2019-2050. Population projections from the bayesPop R package (Raftery et al. model), 100,000 trajectories suggested; MaGE (CEPII) for GDP and labour; Wittgenstein Centre migration. Access: all public. Comparison series: PoU (SDG 2.1.1) for 2001-2018.

## Methods
(1) Bayesian hierarchical probabilistic population model (TFR and life expectancy double-logistic models with country parameters drawn from a world distribution; net migration deterministic). (2) SSP sub-scenarios Low/Medium/High defined by the 33% and 66% quantiles of simulated 2050 TFR and e0 trajectories per country, mapped to SSP via Table 1. (3) MaGE fed with conditional mean population per SSP to give GDP and labour (point projections, not trajectory-wise). (4) Caloric requirement CR = sum over age and sex of per-capita requirement times population, using HHS/USDA tables (lower or upper bound by activity level). (5) Two-layer Cobb-Douglas log-linear regressions per country, ridge-penalised OLS, for food system capacity, domestic production, water stress, cropland, exports, imports, agricultural labour. (6) FSRI with gamma set by threshold rules VC, LC, NC from lagged water stress. (7) Across-scenario risk via variational representation, quadratic Wasserstein penalty, barycentre, Monte Carlo (Algorithm 3.1), with three toy weight vectors (ignorance, optimistic, pessimistic).

## Assumptions (as stated or clearly required)
- Food system adapts gradually, no structural breaks in demand, technology, crop use or trade
- Unmodelled drivers follow a time trend captured by t
- Only population is treated probabilistically; GDP, labour, climate, land use, water stress drivers enter as point (conditional mean or scenario median) paths
- Net migration deterministic per SSP
- CR from US dietary tables is a reasonable proxy for subsistence need in Egypt and Ethiopia
- FAO total food supply is the capacity of the food system
- Country-by-country OLS with ridge penalty is adequate despite short trending series
- Barycentric scenario with subjective credibility weights represents the limit of deep uncertainty
- Maximum agricultural land bound set by the authors

## Evaluation design
Application to two countries, no out-of-sample or backtest validation of projections. Index validity assessed by visually comparing FSRI under different gamma rules against the PoU indicator for 2001-2018 (Figure 6). Robustness of across-scenario estimates assessed by three hypothetical weight vectors and visual comparison (Figure 9). Fit of regressions reported as explained deviance (R2) in Tables 9-10.

## Key results (with numbers)
- Egypt water stress fluctuates around 120-125% over the last two decades (extremely high, above 80%); Ethiopia rose from low-medium in the early 2000s to approximately 35% in 2018.
- In the fitted capacity models R2 is 99.53% (Egypt) and 99.78% (Ethiopia) for food system capacity; water stress R2 is 44.56% (Egypt) and 95.74% (Ethiopia); exports 92.70% and 73.62%; imports 89.48% and 64.14% (Egypt and Ethiopia respectively).
- Egypt: FSRI projected to rise, faster at first and slower after 2040 in most scenarios, slight decrease after 2040 under SSP5-8.5; omitting water stress (gamma = 0) gives an unrealistic picture according to the authors.
- Ethiopia: with gamma = 0 risk falls almost exponentially; the water stress model projects median water stress of 300% to 500% by 2050 in all scenarios, i.e. 3-5 times the current water resources, so risk rises substantially under VC, LC and NC.
- Across scenarios, estimates for both countries are said to be consistent across the three expert weight vectors; Egypt shows concave rise to 2040 then slight decline, Ethiopia an almost exponential rise.
- Conclusion states Egypt is not expected to face significant food security risk over the next 30 years under any SSP-RCP trajectory, whereas Ethiopia faces a sharp rise.

## Stated limitations
- Only population is probabilistic; other drivers are not
- MaGE run on conditional-mean population, not trajectory-wise
- No explicit global market interdependencies; regional scale only
- Calibration data end in 2018, excluding pandemic and political shocks
- Population model and MaGE do not model population policy or climate feedback explicitly
- Migration not modelled probabilistically (data insufficiency)
- Dietary patterns, affordability and household-level access are excluded
- Aggregate effects may not persist in disaggregated models

## Stated future work
- Extreme value techniques for shocks
- Probabilistic treatment of other drivers
- Probabilistic migration
- Disaggregated food models, dietary patterns and affordability
- Explicit integration of climate and policy effects in population model

## Claims and support
SSP sub-scenarios can be defined endogenously from quantiles of simulated trajectories | argument | Section 2.2, Table 2
Probabilistic scenarios turn qualitative SSP narratives into quantitative tools | argument | Section 2.2
FSRI approximates PoU trend using much less data | application | Figure 6, visual only
Including water stress improves the FSRI match to PoU for Egypt | application | Figure 6, visual only
Barycentre expectation gives robust across-scenario risk under deep uncertainty | argument | Section 3.3, cites Papayiannis and Yannacopoulos (2018), Petracou et al. (2022)
Across-scenario estimates are robust to expert weights | application | Figure 9, Table 6, three weight vectors only
Ethiopia median water stress reaches 300% to 500% by 2050 | application | Figure 13, extrapolation of fitted log-linear model
Egypt not at significant food security risk to 2050 under any scenario | none | Conclusions; contradicts Section 4.2 description of rising FSRI

## Reader notes
[reader note] Internal inconsistency: Section 4.2 and Figure 9 text describe Egyptian FSRI as increasing to 2040 and driven by extreme water stress, but the Conclusions say Egypt will not face significant food security risk; the index has no stated threshold that defines 'significant', so neither statement is testable as written.
[reader note] The index adds a dimensionless ratio CR/QFSC to water stress W, which in Egypt is above 100% (120-125%). With gamma large, FSRI is dominated by W and the 'food' component vanishes; the index is not bounded in [0,100%] as the percent sign suggests. The scale of the two terms and the gamma rules (7) are ad hoc and the rules mix fractions and percents without comment.
[reader note] Units: QFSC is described as FAO food supply in kcal per capita per day (Table 8), while CR is a national total of daily calories. The ratio CR/QFSC needs the per-capita series multiplied by population (or CR divided by population); the text does not say which, and the dependence of both on P and the same uncertainty source induces correlation that is not discussed.
[reader note] Time-series regression: log-linear Cobb-Douglas models with a trend, fitted separately per country to about 29 annual points with up to eight regressors and ridge penalty of unreported strength. High R2 (99.53%, 99.78%) is expected for trending levels and says nothing about forecast skill; spurious regression and cointegration (Granger and Newbold 1974; Engle and Granger 1987) are not examined, no residual diagnostics, no hold-out validation, and parameter uncertainty is ignored in the projections. Coefficient signs such as negative export and GDP effects are interpreted causally in the text.
[reader note] The Ethiopian water stress projection of 300% to 500% by 2050 comes from extrapolating a log-linear model fitted to a series that rose to about 35% in 2018; a ratio of withdrawal to internal resources cannot be sustained at those values physically, and the model has no saturation. The headline policy message ('3-5 times the water') is an artefact of extrapolation with an R2 of 95.74% from a short, strongly trending series.
[reader note] Uncertainty is mostly population only. The prediction intervals in Figures 11-12 therefore understate total uncertainty (no parameter, GDP, climate or land-use uncertainty); GDP comes from MaGE evaluated at conditional mean population, which for a nonlinear model is not the conditional mean of GDP (Jensen gap). Using expectation of Phi(Z) under Q* also mixes distributions at fixed t only, so the barycentre ignores the time dependence along trajectories that the 'transition between scenarios' motivation requires.
[reader note] Scenario definition: terciles of 2050 TFR and e0 cut one joint trajectory set into Low/Medium/High marginally, but combining independent tercile classes of TFR and e0 (and fixed migration) into an SSP implies assuming the joint distribution is such that terciles for TFR and e0 co-occur as in Table 1; correlation between TFR and e0 paths and the resulting conditional sample size per cell are not reported. Also the terciles are scenario-free by construction, so every SSP has equal prior mass, which is not the intent of the SSP narratives (Lutz et al. 2018, which fix deterministic assumptions).
[reader note] Wasserstein barycentre: the claim that the limit theta to infinity gives the barycentre expectation is cited rather than proved here, and for a one-dimensional output I the barycentre mean equals the weighted mean of scenario means (quantile averaging preserves the mean), so across-scenario expected risk is just a linear mixture; robustness to weights is then mechanical rather than a finding, and the 'uncertainty aversion' (worst-case) aspect of the variational form is lost. This also holds for multivariate Z only if Phi is linear.
[reader note] Validation against PoU is visual, for 2001-2018 only, with gamma tuned after seeing the comparison; no correlation, error measure or out-of-sample check is given. PoU itself is a survey-and-balance-sheet estimate with its own error; agreement of trend says little about level or ranking. No comparison with FIES or GFSI series is shown.
[reader note] Only two countries and six scenarios; three toy weight vectors cannot support the statement that results are robust 'relatively unaffected by variations in weights'. Exact bounds on the effect of weights on the mixture mean could be derived instead.
