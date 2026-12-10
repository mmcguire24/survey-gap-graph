---
paper_id: jrsssa-qnae068
doi: 10.1093/jrsssa/qnae068
title: Relational hyperevent models for the coevolution of coauthoring and citation networks
authors: ["J\u00fcrgen Lerner", "Marian-Gabriel H\u00e2ncean", "Alessandro Lomi"]
journal: JRSS A
date: 2025-04
source_url: https://arxiv.org/pdf/2308.01722
source_version: arXiv preprint (submitted version, v3); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (1 to 3) not visible, only captions", "appendices (coauthoring and citation submodel details, covariate illustrations in Appendix B) not in the text file", "Table 1 column layout garbled: rows with two values do not state which of the three columns (coauthors, citations, joint) each value belongs to; assignment inferred from the text"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can relational hyperevent models (RHEM) be extended to jointly model the coevolution of coauthor teams and reference lists in publication events, and which authorship, citation and mixed mechanisms are strongest in a large bibliographic network?

## Setup and estimand
Each publication event is a hyperedge (time, paper, set of authors I, set of cited papers J). The intensity of a pair (I,J) is a baseline depending on |I| and |J| times exp(beta' x_t(I,J)), with covariates built from the history of earlier events with exponential decay (half-life 3 years). The estimands are the log hazard-ratio coefficients beta of 21 history-dependent covariates (subset repetition, triadic closure, popularity, self-citation, citing a paper together with its references), plus each covariate's contribution to the log-likelihood.

## Data
Aminer Citation Network Dataset (DBLP-Citation-network V14), restricted to journal articles and references within that set; 1,416,353 papers, 1,286,941 unique authors; 1 to 134 authors per paper (mean 2.8), 1 to 2,268 references (mean 8.6); publication years 1939 to 2023. Public. No exogenous covariates used.

## Methods
Stratified Cox proportional-hazards model (strata = number of authors by number of references) fitted by maximizing a sampled partial likelihood with nested case-control sampling (q = 5 controls per event), via coxph in R with robust (sandwich) standard errors, strata also by year, Efron tie handling, square-root transformation of covariates; covariates computed by the eventnet software. Three models: coauthoring, citation, joint. Bootstrap (100 samples) to check sign stability; comparison with a no-decay model.

## Assumptions (as stated or clearly required)
- Events are conditionally independent given the past, and the covariates capture all dependence on the past
- Simultaneous events (same year) are conditionally independent given earlier events
- Risk sets contain all authors and papers that have appeared up to time t (no exit of authors)
- Perry and Wolfe consistency and asymptotic normality of the partial-likelihood estimator carries over to multi-author events
- Nested case-control sampling with q = 5 gives a consistent estimator
- Half-life of 3 years and square-root transformation are adequate

## Evaluation design
Application to one dataset; coefficient table for the three models; log-likelihood contribution of each covariate, alone versus null and as drop-one from the full model; bootstrap over sampled controls to check coefficient signs; informal comparison with no-decay specification. No simulation, no goodness-of-fit test, no out-of-sample prediction.

## Key results (with numbers)
- Joint model: 21 covariates, 1,416,353 events, AIC 18927741.318
- Largest joint-model coefficients: cite paper and its refs 7.360 (0.024), self citation 1.799 (0.025), author citation repetition 0.643 (0.017)
- Log-likelihood of the null model is -11,063,051; the full model improves it by 1,599,202
- Contribution over null: cite paper and its refs 1,150,680; paper citation popularity 629,911; author citation repetition 614,921; self citation 537,228
- Contribution in full model: cite paper and its refs 237,136; paper citation popularity 115,535; prior joint papers 21,586; paper outdegree popularity 12,428
- In the joint model 20 effects are significant and one (citing common author, 0.001 (0.002)) is not; in the bootstrap all 100 estimates have the same sign for each of the 20 significant effects
- Without decay, prior papers becomes significantly negative

## Stated limitations
- No goodness-of-fit assessment at this scale
- Conditional independence of events given the past is untested; robust standard errors used as mitigation
- Sparsity of some covariates in the sampled risk set can cause convergence problems
- Optimal q, half-life, transformation and normalization not explored
- Cannot distinguish copying of references from topical relatedness as explanations for the strongest effect
- Unobserved heterogeneity not modeled

## Stated future work
- Goodness-of-fit methods for very large RHEM
- Optimal half-life and scaling of covariates
- MCMC exploration of the control space
- Multilevel or latent-space extensions for unobserved heterogeneity
- Re-examination of the citation disruption index and atypicality findings with these models
- Exogenous covariates (gender, seniority, affiliation, topic)

## Claims and support
RHEM extended to mixed two-mode author-paper networks is estimable on over a million papers | application | Section 4
Sampled partial likelihood is consistent | citation | Perry and Wolfe 2013; Borgan et al. 1995
Strongest effect is citing a paper together with part of its references | application | Tables 1 and 2
References come in packages that are repeatedly co-cited, so impact is partly endogenous | argument | Conclusion; triple co-citation coefficient is negative (-0.170 (0.021)) while pair co-citation is 0.032 (0.012)
Estimates are reliable at q = 5 | simulation | bootstrap sign check, Section 4.2
Mixed effects are as strong as one-mode citation effects | application | Table 2
Models ignoring authors or polyadic structure miss important dependencies | argument | Conclusion; no model comparison reported

## Reader notes
[reader note] The headline claim that citations come in packages rests on the cite-paper-and-its-refs covariate and author citation repetition. Content similarity (topic) is an omitted common cause of both; with no exogenous covariates the coefficient mixes copying and relatedness, as the authors concede.
[reader note] Packages would suggest positive higher-order co-citation, yet the triple co-citation coefficient is negative and pair co-citation is small, so the package interpretation is not directly supported by the subset-repetition effects.
[reader note] Table 1 lists only two values on most rows for three headed columns, so column attribution cannot be verified; text says citing common paper is insignificant in the coauthor model and citing common author insignificant in the joint model, consistent with the inference.
[reader note] Standard errors of the order of 0.001 with millions of sampled observations: significance is uninformative; effect sizes and fit contributions matter. 21 effects tested at conventional levels with no multiplicity control.
[reader note] Inference after nested case-control sampling: robust SEs from coxph do not account for the extra Monte Carlo variance of random controls; the bootstrap checks signs only, not SEs. Known result (Borgan et al. 1995): sampled-risk-set estimators lose efficiency relative to the full partial likelihood by a factor that depends on q.
[reader note] Risk sets never remove authors and papers, so the size of the risk set grows; the covariate decay is the only device for inactivity. Entry and exit of units are not modeled, and authors names disambiguation errors in DBLP could bias repeat-coauthor and self-citation effects.
[reader note] Strata combine year, number of authors and number of references: within-year events are treated as simultaneous although citation among same-year papers is excluded by construction, a source of misspecification for fast-citing fields.
[reader note] Contributions in Table 2 depend on the order and set of covariates; the paper notes rank changes between the null and full models. No likelihood-ratio tests or information criteria for nested comparisons are reported apart from AIC across the three models, which are fitted to different sampled non-events and so are not comparable.
