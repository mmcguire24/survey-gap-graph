---
paper_id: jrsssa-qnae087
doi: 10.1093/jrsssa/qnae087
title: Impacts of innovation school system in Korea: a latent space item response model with Neyman-Scott point process
authors: ["Seorim Yi", "Minkyu Kim", "Jaewoo Park", "Minjeong Jeon", "Ick Hoon Jin"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2306.02106
source_version: arXiv preprint (v2, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 (interaction maps, cluster-number distributions, contour plots) not in text", "Supplementary Material (item wording, SES items, trace plots, R-hat, posterior predictive checks, MCMC details, sensitivity figures, MIRT loadings)", "Table 2 is garbled by extraction (row/column layout and bold marking lost)"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Do students from Korean innovation schools and regular schools differ in item-level non-cognitive outcomes (citizenship, well-being, self-esteem, test stress), and can item clusters in a latent space be found automatically with a measure of clustering uncertainty?

## Setup and estimand
Binary item responses are modeled as a bipartite person-item network in a two-dimensional latent space (LSIRM). Item positions are then treated as a point pattern and clustered with a Neyman-Scott point process. The implicit target is the difference in item-cluster geometry and student-to-cluster proximity between the two school systems. No formal estimand or test of a difference between maps is defined.

## Data
- 2009 Gyeonggi Education Panel Study (GEPS), sixth-grade elementary students, Gyeonggi province, Korea
- 2,960 students in total: 645 from 17 innovation schools and 2,315 from 54 regular schools
- 62 five-point Likert items in eight categories, dichotomized (4 and 5 positive; 1 to 3 negative)
- Matched sample after optimal propensity score matching on 15 school-survey and 21 parent-survey SES items: 17 regular schools with 698 students vs 17 innovation schools with 645 students
- Access level: GEPS documentation is public, but the microdata access route is not stated; treat as restricted or unverified

## Methods
- Optimal propensity score matching (optmatch) on SES indicators
- LSIRM: logit P(X_ki = 1) = theta_k + beta_i - gamma d(z_k, w_i), Bayesian MCMC, gamma fixed at 1, two-step Procrustes alignment within and across systems
- Neyman-Scott point process fitted to posterior-mean item positions, birth-death MCMC for centers, uniform priors on alpha and omega, 1,000 independent runs; mode of the number of clusters, BIC to choose centers, contour-plot pruning of centers
- Students assigned to the nearest item cluster center or to a midpoint M
- Comparison with a four-factor oblique multidimensional IRT model (mirt) chosen by BIC

## Assumptions (as stated or clearly required)
- SES matching removes confounding between school system and responses (ignorability given matched SES)
- Latent space is Euclidean in two dimensions and Procrustes alignment makes maps comparable across systems
- Fixing gamma = 1 puts both maps on a common scale
- Students' responses are independent given latent positions (no school-level clustering is modeled)
- Dichotomization at the cut between 3 and 4 is neutral across groups
- Posterior-mean item positions can be treated as the observed point pattern for the NS step
- Prior range on alpha reflects the survey design

## Evaluation design
Single real-data application with no simulation study. Fit checks are reported only in the Supplementary Material (trace plots, R-hat, posterior predictive check of positive-response proportions). Prior sensitivity to the alpha range is shown for the number of clusters. Comparison with MIRT is qualitative.

## Key results (with numbers)
- Mean difference in positive-response proportion between the two systems is 0.0184; largest item differences are for items 39 and 37 (0.0957 and 0.0787), both Test Stress
- Posterior estimates of gamma were around 1.5 in both systems with 95% credible intervals (1.45, 1.60) and inclusion probabilities larger than 0.99 (spike-and-slab check)
- MCMC: 60,000 iterations, 10,000 burn-in, 5,000 thinned samples; NS fitting repeated 1,000 times; whole procedure took approximately 2.5 hours
- Posterior mode of the number of item clusters is 8 (innovation) and 7 (regular); cluster H in innovation is dropped after contour inspection, leaving 7
- Smaller alpha range gives 9 and 12 clusters (innovation, regular); larger range gives 7 and 5
- Item 7 yes-responders who also answered item 13 positively: 91.60% (innovation) vs 84.72% (regular); item 23 subgroup: 4.40% vs 1.74%
- Among item 29 yes-responders, item 43 positive: 86.24% (regular) vs 81.15% (innovation); item 36: 82.11% vs 79.58%
- Student cluster B counts: 66 (innovation) vs 13 (regular); cluster E: 3 vs 31; cluster F: 20 vs 77
- Students in cluster B responded positively to cluster A items at 68.79% (innovation) and 20.98% (regular), and to cluster D items at 51.72% and 32.17%
- Cluster E students positive on cluster D items: 28.88% (innovation) vs 86.80% (regular)
- MIRT with four factors chosen by BIC gives broadly similar factor content in both systems, with fewer and coarser groups than the 7 NS clusters

## Stated limitations
- LSIRM parameter dimension grows with N and P, so thinning is needed for memory
- NS fitting needs parallel computation
- NS priors must be set carefully to avoid alpha-omega identifiability problems
- Two-stage approach rather than a single joint model, chosen to limit uncertainty and cost
- No formal statistical test comparing interaction maps

## Stated future work
- Construct a formal test to compare interaction maps
- LSIRM variants analyzing the full data and subsets at once
- Study individual non-cognitive behaviors or student subgroups

## Claims and support
- Innovation-school students show a stronger sense of citizenship, even when unobserved | application | Sections 3.1.3 and 3.2.2
- Regular-school students associate appearance confidence with social ability, innovation students do not | application | Table 2, Section 3.1.3, cluster E in Section 3.2.2
- LSIRM-NS quantifies clustering uncertainty, unlike MIRT | argument | Sections 2.4 and 3.3
- LSIRM-NS gives more detailed clusters than MIRT | application | Section 3.3, Tables 1 and 4
- Fixing gamma = 1 is justified | simulation | spike-and-slab fit, gamma around 1.5
- PSM removes confounding so differences are attributable to the school system | citation | Section 2.2
- Model fits the data well | application | posterior predictive check in Supplementary Material (not seen)

## Reader notes
- [reader note] The causal wording (impacts, how the school system forms attitudes) rests only on matching on SES. Schools, not students, are the unit of the policy; 17 vs 17 schools gives very little information on school-level variation. Matching also ignores unmeasured selection of families and schools into innovation schools. A Rosenbaum-type sensitivity analysis is absent.
- [reader note] Item responses of students in the same school are not independent. LSIRM treats students as independent, so any difference in student-cluster shares (Table 3) has no clustering-adjusted standard error. No test or interval is given for any between-system difference.
- [reader note] The uncertainty claim is weaker than stated. The 1,000 NS runs are repeated on the same posterior-mean item positions, so the spread in the number of clusters is MCMC variability given a plug-in point pattern, not propagation of posterior uncertainty in w_i or sampling uncertainty over students. A point pattern of 62 items is also small and edge effects are not discussed.
- [reader note] The number of clusters is largely set by the alpha prior range (chosen to give about 2 to 10 clusters). The reported sensitivity (9 and 12 vs 7 and 5 clusters) shows the mode moves a lot, so 'automatic' clustering is conditional on a tuned prior. Contour-based removal of cluster H is a manual step without a rule.
- [reader note] Gamma is fixed at 1 although the spike-and-slab fit gives about 1.5 with interval (1.45, 1.60) in both systems; the fixed value lies outside the interval. The statement that fixing standardizes the map to [0,1] is not justified by the text. Cross-system map comparison after Procrustes alignment is only meaningful if the identifying constraint is innocuous (A.identifying_constraint).
- [reader note] Reporting inconsistencies: the text describes items 8 and 23 as having the largest differences in favour of regular schools, yet item 23 is then used as a cluster D item with positive proportions of 4.40% vs 1.74%, which look implausibly small for a positive-response rate and are probably a different quantity. Item 23 is listed under Self-Efficacy in Section 2.1 but called cluster D (sociability) later. The mean difference of 0.0184 is stated without sign or test. Table 2 distance differences above 0.3 are called significant without any test.
- [reader note] Student cluster E in innovation has only 3 students, yet conclusions about appearance and sociability lean on it (28.88% vs 86.80%). Percentages from 3 students carry no inferential weight. Cluster membership by nearest center plus a midpoint M is a hard rule with no uncertainty.
- [reader note] Dichotomizing a five-point scale at the 3/4 boundary discards information and assumes the same cut is equivalent across groups (cardinal scale, invariance). Response-style differences between school types would show up as map differences.
- [reader note] The MIRT comparison is a straw man: item clustering in factor models has known bootstrap and Bayesian uncertainty tools, and four factors by BIC vs seven clusters by prior-tuned NS are not on a common footing. No simulation with a known cluster structure checks recovery.
- [reader note] The sampling design of GEPS (school-level selection, weights) is not mentioned; the application treats the matched sample as the population of interest without weights.
