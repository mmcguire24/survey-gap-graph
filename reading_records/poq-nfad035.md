---
paper_id: poq-nfad035
doi: 10.1093/poq/nfad035
title: Othering in Everyday Life: Anti-Chinese Bias in the COVID-19 Pandemic
authors: ["Eunji Kim", "Cindy D. Kam"]
journal: POQ
date: 2023-Fall
source_url: https://osf.io/jy82h/download
source_version: OSF preprint, submitted version (forthcoming at POQ), CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figure 1 and Figure 2 are images (only captions and notes seen)", "Appendices A-E (scraping, news coverage, front-facing rating simulation, robustness Tables D1-D5, Table E1) are not in the text file; results cited only as the main text reports them"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Did anti-Chinese bias emerge in ordinary consumer behavior after the start of the COVID-19 pandemic, as visible in Yelp star ratings of Chinese restaurants relative to American restaurants, and is it specific to Chinese cuisine rather than all Asian cuisines?

## Setup and estimand
Unit is one posted Yelp rating (1 to 5 stars). Treatment contrast is Chinese vs American restaurant; time contrast is before vs after 13 March 2020 (national emergency declaration). The estimand is the interaction coefficient, the differential post-lockdown change in ratings of Chinese relative to American restaurants, interpreted causally as anti-Chinese bias.

## Data
Yelp reviews scraped via the Yelp Fusion API (yelpapi) for eight metropolitan areas (Boston, New York City, Philadelphia, Chicago, Houston, Phoenix, San Francisco, Los Angeles); 593,817 reviews across 44,862 restaurants; main window January to September 2020; restaurants classified by Yelp category keyword ('Chinese', 'American'; Latin American excluded). Public platform data (scraped; API terms apply). Also 2019 ratings for a placebo and for the front-facing-rating simulation. Regression samples are the Table 1 Ns.

## Methods
Two-way difference-in-differences by OLS on the star rating with Chinese, Post Lockdown and their interaction, city fixed effects and a control for elite user status; standard errors clustered by restaurant. Six nested windows from 1.5 to 6.5 months after the cutpoint. Robustness: alternative cutoff, broader Chinese keyword list, restaurants present both before and after, placebo cutpoint of 13 March 2019, Chinese-only 2019 vs 2020 difference-in-differences. Separate DiD for Japanese, Korean, Vietnamese, Thai and Indian restaurants against American. A simulation maps average rating shifts to half-star front-facing ratings.

## Assumptions (as stated or clearly required)
- Absent the pandemic, Chinese and American restaurant ratings would have moved in parallel
- No other shock differentially affected Chinese restaurants after 13 March 2020 (takeout capability is argued to favor Chinese restaurants)
- Composition of reviewers and reviewed restaurants does not change differentially across periods (checked partly by restricting to restaurants reviewed in both periods)
- Keyword classification of cuisine is correct
- Star ratings can be averaged as interval-scale numbers
- Errors are correlated only within restaurant

## Evaluation design
Observational quasi-experiment. Visual check of a 7-day moving average (Figure 1); six regressions over expanding windows; placebo date in 2019; within-Chinese 2019 vs 2020 DiD; cuisine falsification with other Asian cuisines (Figure 2).

## Key results (with numbers)
- 593,817 reviews across 44,862 restaurants.
- Column (1), Jan-Apr 2020, N 60,292: Chinese -0.014 (p=0.683); Post Lockdown 0.087 (p=0.001); Chinese x Post Lockdown -0.131 (p=0.016).
- Net change for Chinese restaurants approximately -0.044 units vs +0.087 for American restaurants in the six weeks after lockdown.
- Interaction across columns (2) to (6): -0.119 (p=0.010), -0.104 (p=0.014), -0.083 (p=0.036), -0.065 (p=0.084), -0.049 (p=0.173); Ns 67,167, 75,786, 86,788, 100,344, 114,454.
- 2019 front-facing 5-star share: 9.5% of Chinese restaurants (N=298) and 6.0% of American restaurants (N=370); the simulation gives 9.2% and 7.4% after the estimated shifts.
- Weekly review count vs weekly mean rating: r=0.23, p=0.10.
- Other Asian cuisines (Japanese, Korean, Vietnamese, Thai, Indian): no interaction downgrade reported (coefficients in Figure 2 and Appendix Table E1, not seen).

## Stated limitations
- Estimates do not account for changes in which restaurants are reviewed, e.g. differential closure of weaker Chinese restaurants (addressed by a restricted sample)
- Lack the universe of reviews for each restaurant
- Approach unsuited to places with few Chinese restaurants or thin Yelp reviewer pools
- Reviewers are more educated than US adults, which may mask bias
- Text of reviews not systematically analyzed

## Stated future work
- Systematic text analysis of open-ended reviews
- Other measurement strategies for detecting intergroup bias in apolitical settings

## Claims and support
Chinese restaurants received lower ratings than American restaurants after the lockdown | application | Table 1, Figure 1
The effect is caused by anti-Chinese bias | argument | Introduction, Results, Conclusions
Effect fades by September 2020 | application | Table 1 columns (5) and (6)
Results not driven by restaurant attrition | application | Appendix D Table D2 (not seen)
Results not driven by Lunar New Year seasonality | application | placebo Appendix D Table D3 and Table D4 (not seen)
Bias is specific to Chinese, not all Asian, restaurants | application | Figure 2, Appendix Table E1
Small rating changes matter via half-star rounding | simulation | Appendix C (not seen)
Anti-Chinese bias in apolitical settings does not need high Chinese-American concentration | argument | Conclusions

## Reader notes
[reader note] No pre-trend or event-study test is shown beyond a visual moving average (Figure 1); parallel trends is the identifying assumption, and an equivalence test or honest-DiD sensitivity analysis (Rambachan and Roth 2023) is the natural check.
[reader note] The six windows are nested and share observations, so the six interaction p-values are highly dependent; no multiplicity control is reported, and the loss of significance as the window grows is as consistent with noise or a compositional change as with a fading of bias.
[reader note] Figure 2 runs five separate DiDs, and 'no evidence' is read as no spillover. Absence of significance is not equivalence; power or minimum detectable effects for each cuisine are not given (equivalence testing, TOST).
[reader note] Mixed signals: the front-facing simulation yields 9.2% of Chinese restaurants at 5 stars vs 9.5% before, so the 'harm' to Chinese restaurants is tiny, and the contrast comes mostly from the American rise (6.0% to 7.4%). The text's stress on Chinese 'penalty' conflates a relative gap with an absolute decline.
[reader note] The American-restaurant 'bump' of 0.087 is attributed to solidarity, which makes the control group itself treated by the pandemic; the DiD then measures relative, not absolute, bias, and composition of reviewers (who still reviews during lockdown, takeout vs dine-in) may differ by cuisine.
[reader note] The rating is ordinal 1 to 5 and analyzed by OLS; the effect on the star scale depends on the scaling (cardinal assumption). Also, the reported p=0.10 for the weekly-count correlation is used to dismiss dependence on review volume, which is weak reassurance.
[reader note] Clustering by restaurant ignores dependence within reviewers and across time and city; the footnote argument for not clustering by user is plausible, but few clusters per city or cuisine-specific shocks (neighborhood-level Chinatown foot traffic) are not addressed.
[reader note] The causal claim of 'anti-Chinese bias' is argued, not identified: consumers may avoid Chinese takeout because of rumors (behavior) rather than bias in the rating, and real service changes (staffing, supply) differentially hit Chinese restaurants.
