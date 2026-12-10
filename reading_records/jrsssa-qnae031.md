---
paper_id: jrsssa-qnae031
doi: 10.1093/jrsssa/qnae031
title: Estimating excess mortality in high-income countries during the COVID-19 pandemic
authors: ["Giacomo De Nicola", "Goran Kauermann"]
journal: JRSS A
date: 2025-01
source_url: https://arxiv.org/pdf/2305.19139
source_version: arXiv preprint v2 (submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1 to 5 (only captions and axis text available)", "supplementary material (Sections S.2, S.3, S.5, country sources, COVID-19 death tolls)", "Figure 5 comparison values only shown graphically"]
read_date: 2026-12-10
record_version: 1
---

## Research question
How many all-cause deaths in 2020 and 2021 exceeded what would have been expected without the pandemic in high-income countries, once the changing age structure of the population is properly taken into account, and how do other well-known estimates compare?

## Setup and estimand
Estimand: yearly excess mortality, observed deaths minus counterfactual expected deaths, and its percentage relative to expected deaths. Expected deaths for a year are the sum over single years of age of an adjusted death probability times the population at that age at the start of the year. No probability model is used.

## Data
- Human Mortality Database life tables 2015-2019 (5-year and single-year), 30 countries, public
- Population by single year of age from the HMD for 2020 and 2021 (public); Italy and Austria taken from national statistical offices
- Annual all-cause deaths 2020 and 2021 from Eurostat for EU countries, mainland France from the French statistical office, other sources for non-EU countries (public)
- Replication data and code on GitHub, all public

## Methods
- Adjusted death probability for age x is the average of the life-table probabilities at x and x+1, to match deaths in a year to population at the start of the year (eq. 1)
- Expected deaths E_t = sum over ages 1 to 110 of adjusted probability times population (eq. 2); excess = observed minus expected
- Plausible range: repeat the computation with each single-year life table of the reference period and take the minimum and maximum of expected deaths (eqs. 3 and 4); explicitly not a probabilistic interval
- Reference period of five years chosen as a bias-variance compromise; a three-year alternative given in the supplement
- Comparison against WHO (Msemburi et al.), World Mortality Dataset (Karlinsky and Kobak), IHME (Wang et al.), Economist and Levitt et al. estimates, all expressed relative to the authors' expected deaths

## Assumptions (as stated or clearly required)
- Age-specific death hazards in 2020-2021 would equal the 2015-2019 average, so no trend in life expectancy
- HMD life tables and population counts are accurate and the HMD stationarity-based computation is adequate after correction (1)
- Death counts from official sources are complete and comparable with HMD coverage (for example mainland France)
- The range of single-year reference tables spans plausible baseline variability

## Evaluation design
Application to 30 countries with public data, plots of expected versus observed by calendar year for eight countries, and a graphical comparison with five published methods in 25 countries. No simulation and no validation against known counterfactuals.

## Key results (with numbers)
- Pooled 2020-2021 percentage excess ranges from 22.8% in Bulgaria to a deficit of 9.1% in South Korea (Table 1)
- 17 countries had positive excess and 13 had a deficit
- 10 countries had a plausible range entirely above zero (USA, Italy, UK, Bulgaria, Czechia, Hungary, the Netherlands, Portugal, Croatia, Lithuania); 8 had a range entirely below zero; 12 were inconclusive
- USA: expected 5,921,695, observed 6,842,426, excess 920,731, +15.6% with range (+14.1%, +17.4%); by year +14.5% and 16.6%
- Italy: excess 96,891, +7.2% (+2.0%, +10.8%); Germany: excess 4,098, +0.2% (-3.2%, +3.5%); Japan: -119,266, -4.1% (-6.4%, -1.9%)
- Methods without age adjustment (IHME, Economist) give the highest estimates, WHO and WMD are lower, Levitt et al. and the proposed method are lowest and closest; differences between those two are in some cases in the order of 5%
- The discussion states a South Korea deficit of 9.2% for the proposed method, whereas Table 1 gives -9.1%

## Stated limitations
- Ranges are not confidence intervals and carry no probability statement
- No trend in life expectancy is modeled, so longer horizons would need projection
- Retrospective only; complete data arrive with delay, so not usable for real-time monitoring
- Sample of countries is not representative of the world; method needs good data and does not suit low-income settings
- Official death registrations may be unreliable and health systems were overwhelmed in places

## Stated future work
- Nowcasting of all-cause deaths for real-time monitoring
- Extension with projected changes in life expectancy for longer periods

## Claims and support
- Ignoring age biases excess mortality upward in ageing countries | application | Figure 5, Section 5
- Age adjustment with five broad strata still leaves bias compared with single-year ages | argument | Section 5, no quantification
- 10 countries had substantial excess and 8 a substantial deficit in 2020-2021 | application | Table 1
- The range is more robust than model-based intervals | argument | Sections 2 and 6
- Reference period choice changes levels but not country rankings | citation | Section 2, supplement S.3 and Levitt et al. 2023
- Spline and linear trend methods overestimate excess because 2019 was a low-mortality year | argument | Section 5

## Reader notes
- [reader note] The plausible range is the min and max of K=5 baseline scenarios. If reference years are exchangeable, a future year falls outside by chance with probability 2/(K+1), so the 'range excludes zero' rule is a rank test with a fixed, large size, and ignores Poisson noise in observed counts and any trend in rates. This is derived by me, not in the paper.
- [reader note] Constant age-specific hazards from a period of improving mortality overstate expected deaths slightly if improvement continues, giving downward bias in excess; the authors' criticism of trends is about variance but the bias-variance tradeoff is not quantified.
- [reader note] Sums run from age 1, so deaths at age 0 appear omitted from expected deaths while observed deaths probably include them; text does not clarify. Check against supplement.
- [reader note] Table 1 gives South Korea -9.1% but the Discussion says 9.2%; reporting inconsistency.
- [reader note] Level comparisons in Figure 5 use the authors' expected deaths as the denominator for all methods, so differences are in numerators only; this is sensible but untested for sensitivity.
- [reader note] Claims of bias for other methods are asserted relative to the authors' own estimate, which is itself unvalidated; no pseudo-pandemic backtest (placebo years 2015-2019 against earlier tables) is given.
- [reader note] Pooling the two pandemic years and using life-table mortality (which smooths ages 80+ with a logistic function) interacts with HMD methodology; excess by single year in supplement.
