---
paper_id: poq-nfag037
doi: 10.1093/poq/nfag037
title: Disentangling the Three Facets of Mass Ideological Polarization: A Network Approach Across 78 Societies
authors: ["Yufan Guo", "Yilang Peng", "Tian Yang"]
journal: POQ
date: 2026
source_url: https://europepmc.org/article/PMC/13553011
source_version: publisher version (Public Opinion Quarterly), open access copy via PMC
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 (images, only captions in text)", "Supplementary Material sections A-I (item list, validation, robustness, weighted results, simulation details)", "Equation for item-level disagreement is partly garbled in extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do three manifestations of mass ideological polarization (disagreement, symbolic-operational alignment, within-operational alignment) move together across societies, and how does modernization predict each?

## Setup and estimand
For each society a belief network is estimated from survey items. Society-level scores: disagreement (average ordinal dispersion over items), within-operational alignment (sum of edge weights of the item network), symbolic-operational alignment (in-degree centrality of a left-right self-placement node added to the network). Estimands are the cross-society rank correlations among the three scores and OLS coefficients of each score on the Human Development Index (HDI), its square and controls.

## Data
Joint EVS/WVS 2017-2022 (v5-0-0): 156,658 individuals in 92 societies; fieldwork dates stated in the appendix as January 18, 2017 to July 2, 2023. After listwise deletion of missing values, 74,886 individuals in 78 societies, 34 ideology items plus one left-right self-placement item (10-point). Society-level covariates from UNDP (HDI), World Bank Worldwide Governance Indicators and Reporters Without Borders press freedom, matched by survey year and averaged. Public secondary data; replication data on Harvard Dataverse. Main results unweighted; weighted results only in supplement.

## Methods
- Item disagreement by the Tastle-Wierman ordinal dispersion formula, averaged over 34 items
- Network per society via bootnet with the mgm estimator (mixed graphical model, LASSO penalty), partial-correlation edges
- Within-operational alignment = sum of edge weights; robustness with network density
- Symbolic-operational alignment = in-degree centrality of the IDEOLOGY node (Opsahl et al. 2010)
- Spearman correlations between the three scores across societies
- OLS of each score on HDI, HDI-squared, political stability, political parallelism, press freedom, population, ethnic fractionalization; standardized coefficients
- Simulation (1,000 individuals, eight items) contrasting correlation and partial-correlation networks

## Assumptions (as stated or clearly required)
- Items measure the same constructs with comparable meaning across societies and languages (not tested in the main text)
- Complete cases are representative of each society's population (listwise deletion)
- Left-right self-placement is a valid symbolic ideology indicator in every society
- Network estimates are comparable across societies with different sample sizes and penalty choices
- The 78 (or 67) societies are exchangeable units for OLS inference

## Evaluation design
Descriptive cross-national ranking (Table 1, maps), pairwise Spearman tests, OLS regressions with linear and quadratic HDI, and OLS of disagreement on each alignment score controlling for HDI (Table 2). Validation and robustness (alternative measures, GDP, density, weights, society-year units, social and economic items only) are in the supplement.

## Key results (with numbers)
- Top disagreement: Ethiopia (0.59), Nicaragua (0.56), Colombia (0.56)
- Top symbolic-operational alignment: Switzerland (1.33), Iceland (1.15), Canada (1.14)
- Top within-operational alignment: Canada (14.97), Great Britain (13.24), Morocco (13.02)
- Spearman: disagreement vs symbolic-operational alignment rho = -0.387 (p < 0.001); disagreement vs within-operational rho = -0.335 (p = 0.003); the two alignments rho = 0.571 (p < 0.001)
- HDI predicts disagreement beta = -0.662 (p < 0.001), HDI-squared beta = -0.164 (p = 0.022)
- HDI predicts symbolic-operational alignment beta = 0.803 (p < 0.001), squared term 0.272 (p = 0.003)
- HDI predicts within-operational alignment beta = 0.604 (p = 0.031); quadratic term not significant
- Table 2 (N = 67): alignment coefficient on disagreement -0.511 (0.107) without HDI and -0.070 (0.101) with HDI; within-operational -0.319 (0.118) and -0.017 (0.085); adjusted R2 0.250, 0.610, 0.088, 0.608

## Stated limitations
- No temporal or within-society group heterogeneity analysis
- Symbolic ideology is left-right self-placement, not party identification, so the measure is not classic partisan sorting
- Comparability adjustments for cross-national survey data have not been extended to network models
- Other between-society factors (e.g. social identity sorting) not examined

## Stated future work
- Longitudinal tests of modernization effects
- Compare ideological alignment with partisan identities
- Develop comparability methods for network models
- Study reciprocal dynamics between ideological identity and belief coherence

## Claims and support
- Disagreement, symbolic and within-operational alignment are distinct and vary across 78 societies | application | Table 1, Figure 4
- Disagreement is negatively correlated with both alignments, and the alignments are positively correlated | application | Figure 5, Spearman tests
- Modernization predicts lower disagreement and higher alignment | application | Figure 6, Figure 7, OLS
- The negative disagreement-alignment correlation is explained by their opposite relations to modernization | application | Table 2
- Partial-correlation networks avoid inflated connection strength relative to simple correlations | simulation | Figure 2, supplement H
- The network measures are valid and cross-contextually comparable | none | validation only in supplement E; no invariance test in main text

## Reader notes
- [reader note] Sample counts shift without explanation in the main text: 92 societies and 156,658 respondents, then 78 societies and 74,886 respondents after listwise deletion on 35 items, then N = 67 in Table 2. The abstract says 2017-2023 while the data section says 2017-2022. Item counts are 34 and 35 depending on the network. This is a reporting problem, and the 67 versus 78 gap is not accounted for.
- [reader note] Listwise deletion removes about half the respondents; if missingness (including don't know answers on political items) is related to political sophistication, society scores are biased, and differentially by society. No weighting or imputation in the main results.
- [reader note] LASSO-regularised mgm edge-weight sums and centralities depend on n and the tuning rule (EBIC or CV). Society sample sizes differ (1,000 to 1,500 and more), so sum of weights is mechanically related to n and to response-scale types. No bootstrap intervals or accuracy checks (Epskamp et al. 2018) are reported for society scores, and the second-stage regressions treat scores as error free.
- [reader note] In an undirected network in-degree centrality equals strength, so the IDEOLOGY measure is a sum of absolute partial correlations of one item; it is a single-item measure whose reliability depends on left-right interpretability, which varies across societies (invariance, A.invariance).
- [reader note] Cross-national measurement invariance of 34 attitude items is assumed. Scores of disagreement on Likert items are sensitive to response style and scale-use differences, which also correlate with development (acquiescence, extreme response).
- [reader note] Three Spearman tests and many regression coefficients are reported without multiplicity control; with n = 78 rho = -0.335 gives modest evidence. Spearman p-values on 78 societies ignore that societies cluster by region.
- [reader note] The mediation claim from Table 2 rests on coefficients becoming insignificant after adding HDI. With N = 67, HDI and alignment are highly collinear (HDI linked to alignment with beta 0.803), so the standard errors are inflated and absence of significance is not evidence of no effect; an equivalence test or a joint F test would be more informative. Adding HDI-squared with n = 67 and six controls risks overfitting; the curvature claims (HDI above 0.90) rest on few high-HDI societies.
- [reader note] Network density is a known function of sample size under thresholded estimation (Epskamp, Borsboom, Fried 2018 on regularisation and sampling variability); a simulation varying n at fixed true structure would show how much cross-society variation is artefact.
- [reader note] Figure 2 simulation uses chain structure with 0.3 direct edges; it demonstrates the known difference between marginal and conditional dependence but does not test whether the partial-correlation approach better tracks latent ideological constraint in survey data.
