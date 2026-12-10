---
paper_id: jrsssa-qnae060
doi: 10.1093/jrsssa/qnae060
title: Assessments and developments in constructing a National Health Index for policy-making, in the UK
authors: ["Anna Freni Sterrantino", "Thomas P. Prescott", "Greg Ceely", "Myer Glickman", "Chris C. Holmes"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2210.05154
source_version: arXiv preprint (submitted version, v1, October 2022, CC BY-NC-SA); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary material (imputation details, Tables 1-7, Figures 2-7 in SM) not in the text file", "figures 6, 8, 9, 10, 11 (bar and rank plots) not readable as text; only captions and prose seen", "correlation heatmaps (Figures 3, 4) are garbled number dumps; only the prose summary was usable", "Table 7 in SM with the sensitivity indices not seen, so no numeric sensitivity indices are available"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Is the construction of the ONS England Health Index (a composite of 58 indicators in 17 subdomains and 3 domains for 149 local authorities) statistically coherent, and how sensitive are the resulting area rankings to weighting, normalization and outlier treatment choices?

## Setup and estimand
- Tensor of raw data x_cit for 149 upper tier local authorities (UTLA), 58 indicators, years 2015-2018; nine regions and a national level are population-weighted aggregates.
- Pipeline: imputation of missing indicator-years, skewness/kurtosis-driven transformation, population-weighted z-score at baseline 2015 rescaled as 100 plus 10 times z, indicator weights from one-factor maximum likelihood factor loadings per subdomain, equal weights for subdomains and domains, arithmetic aggregation.
- The target is a descriptive composite score and the UTLA ranking, not a population parameter with a sampling model.

## Data
ONS Health Index beta data, 58 indicators x 149 UTLAs x 4 years (2015-2018), routinely collected administrative and survey-derived area-level indicators; the paper does not state the individual sources or the access level in the text (aggregate area-level data; access level not stated, treat as aggregate only).

## Methods
- Modified index: winsorization first, then transformation only if needed (5-7 variables per year log-transformed), z-score, equal-weight arithmetic mean.
- Pearson correlation analysis at indicator, subdomain and domain level with threshold rules (high 0.9 or more, negative -0.4 or less).
- Weights compared: time-series factor analysis (ONS), PCA loadings per subdomain per year (kept if first component explains at least 70 percent, a JRC recommendation), and optimized weights following Becker et al. that split the first-order correlation ratio into correlated and uncorrelated parts and minimise squared distance to target importance.
- Variance-based (Sobol type) Monte Carlo sensitivity and uncertainty analysis over winsorization level, normalization, indicator weights and domain weights, outputs are UTLA rankings; first-order and total-order indices; 10,000 iterations.
- Leave-one-indicator-out and leave-one-subdomain-out mean absolute rank shifts.

## Assumptions (as stated or clearly required)
- One latent variable underlies the indicators of each subdomain (factor analysis rationale)
- Indicators are approximately normal after transformation (skewness and kurtosis targets)
- Imputation by carry-forward, carry-back or averaging adjacent years is adequate
- Domain-level correlation ratios can be read as importance of a domain
- The chosen alternatives in Table 2 span the plausible space of methodological choices and are equally likely

## Evaluation design
Reanalysis of the beta index on 2015-2018 data with alternative construction choices; correlation heatmaps, scatter plots by domain, Monte Carlo variance decomposition for 2015 rankings, leave-one-out rank shifts. No simulation with known truth.

## Key results (with numbers)
- ONS index used 40 indicators transformed, of which 18 log-transformed; the modified version needed only 5-7 log-transformed variables per year.
- Modified index changed rankings in the middle: Barking and Dagenham moved up 49 positions; Westminster, Herefordshire and Shropshire moved down 50, 48 and 51; 52% of UTLAs shifted within 10 positions, 38% between 20-30 positions, 9% more than 31 positions.
- Domain correlations 2015: Lives-People 0.65, Lives-Places -0.12, People-Places -0.39; without London: 0.72, -0.06, -0.25.
- Correlated parts of the correlation ratio: Lives mostly correlated, People both parts equal and positive, Places negative correlated part.
- Optimized domain weights: 0.45 People, 0.16 Lives, 0.73 Places (target 0.33 each).
- PCA first component explained 51% to 94% of variability in most subdomains; FA gave higher weights than PCA to low pay (12%), self-harm (10%), drug misuse (6.6%), difficulty completing ADLs (5.4%); PCA higher for job-related training (7.6%), physical activity (7%), suicides (5.9%), workplace safety (4.4%).
- Sensitivity analysis: tail ranks stable, middle UTLAs vary most; for the overall index weights dominate variance, for domains normalization dominates; winsorization matters for Places; weights matter for People.
- Leave-one-out: largest rank shifts from unemployment, public and private green space and personal crime; at subdomain level Access to services and Children and young people's education.

## Stated limitations
- Spatial and temporal correlation not explored in construction steps such as imputation
- Sensitivity analysis restricted to methods compatible with final linear aggregation
- Analysis covers the 2015-18 beta index only; later versions (LTLA level) changed correlations

## Stated future work
- Spatial composite index
- Imputation using longer time series
- Non-compensatory weights from expert opinion
- Geometric mean aggregation evaluated by ONS
- Optimized weights at subdomain level

## Claims and support
- Negative correlation of Healthy Places with the other domains indicates a trade-off and arithmetic aggregation should be discouraged | argument | Section 3.1, 4.5
- Winsorization preserves interpretation better than heavy transformation | argument | Section 2.6-2.7
- PCA and FA weights are very similar over time | application | Section 4.4
- Optimized weights reflect importance rather than trade-off | argument | Section 4.3 (method cited from Becker et al.)
- Weights and normalization drive ranking variability, middle UTLAs most uncertain | simulation | Section 5.1
- Public green space indicator should be removed because of negative correlation | argument | Section 3.2
- Geometric mean with optimized weights recommended | argument | Section 4.5

## Reader notes
- [reader note] The optimized weights 0.45, 0.16 and 0.73 are said to be weights close to equal importance, but as printed they do not sum to one (sum 1.34, my arithmetic) and 0.73 for the domain with a negative correlated part is hard to read as 'close to 0.33'. Either they are unnormalised or there is a reporting error; the paper does not say.
- [reader note] Labels are inconsistent between text and Table 1: Mental health is Pe.5 in Table 1 but Pe.4 in Section 4.4; Behavioural risk factors is Li.2 in Table 1 but Li.1 in Section 4.4; 'Healthy Lives' and 'Healthy People' are named in an order that differs from the Introduction. The correlation bands overlap (weak 0.3<rho<=0.4 and moderate 0.3<=rho<0.9). The rank-shift percentages 52, 38 and 9 leave a gap between 10 and 20 positions and sum to 99.
- [reader note] Correlation across 149 UTLAs of rates with strong urban-rural and London structure is not independent; Pearson correlations carry no standard errors, and the 0.3/0.9/-0.4 thresholds are rules of thumb without a decision-error analysis. The London effect shows that the negative correlations come from a few influential units.
- [reader note] The Sobol-style analysis treats the discrete choices (winsorization level, normalization, weights) as uniformly random inputs, so the indices depend on which alternatives the authors listed. Rank outputs are not additive and sampling noise in the 10,000 Monte Carlo runs is not reported. Only 2015 is analysed, so the time dimension of the index is ignored.
- [reader note] Factor loadings and optimized weights are estimated from 149 units with 2-7 indicators per subdomain; no sampling uncertainty or bootstrap is reported for the weights, and the indicators themselves are survey estimates with sampling variance that is never propagated to the index or its rankings (see Goldstein and Spiegelhalter 1996 on league tables; ranking intervals via simulation would be the standard remedy).
- [reader note] Using a correlation ratio (first-order index) of each domain with the composite as an importance measure is circular because the composite is built from the domains; with a linear aggregate and equal weights, the first-order effect is mainly the domain variance and covariance with the others, so the optimizer largely reallocates weight to offset covariance. A known result is that for a linear aggregate the contribution of a component to variance is w_d times its covariance with the composite (Becker et al. 2017 build on this).
- [reader note] Imputation by constant or neighbouring-year carry-over shrinks variance and induces serial correlation, which feeds directly into the factor analysis and the time-series weights; no sensitivity of rankings to imputation is performed even though SM Table 2 lists indicators missing entirely for some years.
