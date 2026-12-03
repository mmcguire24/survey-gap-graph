---
paper_id: jrsssa-qnaf026
doi: 10.1093/jrsssa/qnaf026
title: A Bayesian model of later life mortality trends and implications for longevity
authors: ["Julian Ashwin", "Andrew Scott"]
journal: JRSS A
date: 2026-04
source_url: https://lbsresearch.london.edu/id/eprint/4067/1/qnaf026.pdf
source_version: submitted version (author manuscript in institutional repository, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["online supplementary material Appendices A.1 to A.9 (forecast comparisons, priors detail, definitions of lifespan equality) not in text", "all figures (1 to 10) seen only as captions; plotted values not available", "Table A.2 in the supplement not seen", "Siler equation (1) text extraction slightly garbled"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How are mortality trends at older ages evolving across high-income and large emerging countries, what do they imply for future life expectancy, lifespan equality and the upper bound of age at death, and will cross-country convergence continue?

## Setup and estimand
Age-specific female mortality rates are modelled with a time-varying Siler function with parameters b, B, c, C, d (infant, later-life and age-independent components) plus an error scale sigma. Each parameter's log follows a random walk whose drift is itself a random walk. Targets are life expectancy at birth, its decomposition by parameter, modal age of death C, lifespan equality h(0) (negative log of normalized entropy of survival), and an upper bound of age at death (age at which 0.1% survive), plus out-of-sample predictive distributions of these.

## Data
Human Mortality Database and UN World Population Prospects age-specific mortality, female, 34 countries (18 high income with 100 years or more of data, 16 large population emerging markets from 1950), from 1900 onwards where available, 5-year averages. Public. Code and data on GitHub.

## Methods
Bayesian state space model: log-normal observation error on mortality rates (eq 2), log-parameter local-linear-trend dynamics (eqs 3 and 4), log-normal priors on initial values, normal prior on initial drifts, inverse-gamma IG(2, 0.1) priors on diagonal shock variances, NUTS sampling in Turing.jl. Predictive distribution by simulating shocks forward from each posterior draw. Historical decomposition of life expectancy changes using a linear approximation based on the Siler function. Convergence assessed by Pearson correlation of initial level with subsequent change.

## Assumptions (as stated or clearly required)
- Siler functional form describes mortality at all ages, countries and periods
- Log mortality rates are normally distributed around the Siler curve with variance sigma_t
- Log parameters follow random walk with random walk drift; shock covariances diagonal and shocks independent
- Linear approximation of life expectancy is adequate for decomposition
- Data quality in HMD and UN WPP adequate, including earlier periods
- Projections are purely statistical with no biological limit

## Evaluation design
Illustration on best practice life expectancy 1900 to 2019, then 34-country historical decomposition, convergence correlations and projections to 2048 or 2050. Out-of-sample forecasting comparison against Lee-Carter variants and other parameterizations from 1965 onwards is reported only in the supplement; robustness to annual data and to 1%, 5%, 10% survival thresholds also supplementary.

## Key results (with numbers)
- Since 1960, 86% of the increase in best practice life expectancy is explained by increases in the modal age C
- Drift in C settled at 0.01, a 1% rise every 5 years; drift in c near zero
- Life expectancy 1950: lowest Nigeria (40.2 years), highest New Zealand (72.6); 2023: Nigeria (55.7), Japan (86.9)
- Correlation of 1950 life expectancy with later gains is −0.85 (−0.97 high income, −0.40 large population countries)
- Correlation for lifespan equality of −0.84
- Since 1968 later-life mortality accounts for over 80% of life expectancy change in high-income countries
- Years of life expectancy from C: high income 2.78 (1968 to 1993) and 2.77 (1993 to 2018); emerging 2.49 and 3.07
- Modal age of death: Japan 92 years; above 85 in all but Russia among high income countries
- Japan UBAD 110.8; alternative thresholds 99.86 (10%), 102.36 (5%), 104.44 (1%)
- Best practice forecast: 1.94 years per decade to 2050
- Average country gain slows from around 2 years a decade (1988 to 2018) to a projected 1.3 years (2018 to 2048); high income from 1.3 to nearly 1.1; emerging from just under 3 to just over 1.5
- Only four of 34 countries see a projected increase in the rate (Netherlands, Norway, Russia, Congo)
- Canada, Mexico and the U.S. projected to see declines in lifespan equality
- Projected divergence replaces convergence

## Stated limitations
- Results depend on the Siler form and the assumed parameter dynamics
- Projections are statistical and ignore biological limits
- Data quality varies across countries and time; HMD interpolates a logistic model above age 90 for some countries
- Covid-19 is outside the sample and cannot be analysed with 5-year intervals
- Predictive intervals are large and widening because of random walk level and drift

## Stated future work
- Not stated explicitly; the conclusion points to identifying causes of divergence (especially the U.S.) and to healthy longevity research

## Claims and support
Later-life mortality, mainly modal age C, now drives life expectancy gains | application | Sections 3 and 4.1, Figures 4 and 6
No sign of an approaching limit to average life expectancy or upper bound of age at death | argument | Section 5, purely statistical extrapolation
Country-level life expectancy gains slow though later-life improvement continues | application | Section 5.2, supplement Table A.2
Convergence in longevity indicators turns to divergence | application | Section 5.2, Figure 5 correlations and projections, no test reported
U.S. is an outlier with rising modal age but falling c and widening lifespan inequality | application | Section 5.2 and 5.3
The model forecasts out of sample well, often beating Lee-Carter variants | simulation | supplementary Appendix A.1 only, not seen
Siler form is parsimonious and stable relative to richer forms | citation | Appendices A.1 and A.3 not seen

## Reader notes
[reader note] Level and drift both random walks give predictive variance growing roughly with the cube of horizon (local linear trend, Harvey 1989); the paper itself says the intervals are large, so the central linear 1.94 years per decade is mainly the posterior mean drift of C, and statements such as no limit to lifespan are not testable against this predictive spread.
[reader note] The text says the 1% increase in C every 5 years is roughly 2 years every decade. With C around 80 to 90 (prior centre 80, modal ages above 85) that is about 0.8 to 0.9 years per 5 years, so about 1.6 to 1.8 per decade (derived by reader, not paper); the paper's figure is slightly generous.
[reader note] Inconsistency: Section 5.1 refers to linearity in Figure 8 but the best practice forecast is Figure 9; Section 4.1 prints 2993 for 1993; Section 4.2 says all countries show a further increase in lifespan equality while Section 5.3 projects declines for three countries (different periods, but not flagged).
[reader note] The Pearson correlation of initial level with subsequent change is subject to regression to the mean when initial levels carry error (Galton fallacy, Friedman 1992 critique of beta-convergence); the significance stars are across 34 non-independent countries and the shift to divergence is shown without any test or uncertainty band.
[reader note] Log-normal error on rates is poor at oldest ages where deaths are few and rates are noisy or zero, and HMD smoothing above 90 makes errors correlated across ages; the shock covariances are assumed diagonal and independent across parameters, yet the paper then discusses posterior covariance between c and C. Independence across countries is also assumed implicitly by fitting country by country.
[reader note] Siler parameters b, B and c, C may be only weakly identified from 5-year averages; the paper reports no convergence diagnostics (R-hat, effective sample size) or prior sensitivity in the main text. Priors such as N(ln(80), 2) leave unclear whether 2 is variance or standard deviation.
[reader note] The decomposition uses a linear approximation of life expectancy and posterior medians of each parameter, not posterior draws, so shares like 86% carry no uncertainty and depend on path or order of the decomposition (cf. Das Gupta, Kitagawa).
[reader note] Out-of-sample performance, the main justification for projections, is entirely in the supplement; forecast intervals' calibration (coverage) is not reported in the text.
