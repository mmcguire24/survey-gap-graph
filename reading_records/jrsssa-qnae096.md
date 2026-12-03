---
paper_id: jrsssa-qnae096
doi: 10.1093/jrsssa/qnae096
title: Frequentist prediction sets for species abundance using indirect information
authors: ["Elizabeth Bersson", "Peter D. Hoff"]
journal: JRSS A
date: 2025-07
source_url: https://arxiv.org/pdf/2311.15860
source_version: arXiv preprint v1 (submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 to 4 are only partly legible as extracted text (axis ticks and county labels garbled); values read from the prose only", "Appendix A (Newton-Raphson derivation) and proofs of Theorems 1 and 2 are not in the text file", "Some displayed equations are garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can a county-level set of bird species be built so that a newly observed bird falls in the set with guaranteed frequentist probability at least 1 minus alpha, while borrowing strength from neighbouring counties to make the set smaller when a county has little data?

## Setup and estimand
County j has species counts X_j modelled as multinomial with K categories, N_j trials and proportion vector theta_j. The target is a prediction set A for one new bird Y_j from the same multinomial, valid if P(Y_j in A) is at least 1-alpha for all theta. Set size is measured by expected cardinality (number of species included). Valid sets are built by admitting species in some order until the cumulative (empirical plus predictand) mass passes a threshold; the order is the only tuning choice.

## Data
eBird citizen-science checklists for North Carolina, first week of May 2023, 99 counties, 393 unique species; county sample sizes (birds counted) range from 8 in Pasquotank to approximately 50, 000 in Wake. Public data (eBird), code on GitHub. Simulation: synthetic multinomial data.

## Methods
Conformal-style order-based prediction: Theorem 1 says that with known theta the smallest valid set uses the oracle ordering by decreasing theta; Theorem 2 says every conformal valid set given x has the cumulative-sum form of Equation 4 for some ordering vector o. Direct set orders species by empirical counts (equivalent to a conditional pivotal, multivariate hypergeometric, set). Indirect set orders by posterior counts x + gamma from a Dirichlet prior; gamma for county j is the marginal-likelihood maximiser (empirical Bayes, Newton-Raphson) using only neighbouring counties, so the ordering is independent of county j data and validity is kept whatever gamma is. A uniform prior reproduces the direct set.

## Assumptions (as stated or clearly required)
- Counts within a county are multinomial draws, so the new bird is exchangeable with the observed birds
- Samples in different counties are independent (stated for eBird), needed so gamma is independent of the county being predicted
- Neighbour set L_j excludes county j
- For precision gains (not validity), gamma must induce an ordering close to the oracle ordering

## Evaluation design
Monte Carlo simulation for one area with N = 10, 100, 1000 and K up to 150, low-entropy truth (ceil(K/4) categories carry nearly all mass), 25, 000 replications, prior gamma equal to 10 times theta (true theta used), comparing expected cardinality of indirect, direct and oracle-order sets. Application: 99 NC counties with gamma estimated from five nearest neighbours, alpha giving at least 95% coverage, cardinality ratio indirect to direct, plus case studies of Robeson and Haywood counties.

## Key results (with numbers)
- Simulation: at its best the indirect set is about 80% smaller than the direct set (N = 10); for N = 100 and K = 150 it is about 15% smaller; for N = 1000 and K <= 150 all methods perform similarly.
- eBird: of 99 counties, indirect sets are smaller in 65 and equal in 20.
- Ten counties have trivial direct sets with all K species, only two counties (sample sizes 8 and 14) have trivial indirect sets; for the county with sample size 24 the indirect set has 80 species versus the trivial direct set.
- Indirect and direct sets are equivalent in only six counties where they are not both trivial.
- Robeson (247 birds): indirect 33 species, direct 32, overlap 27.
- Haywood (roughly 4000 birds): indirect 70 species, direct 74, driven by tied counts of 9 for Bobolink, Red-shouldered Hawk and Eastern Kingbird.
- Table 1 estimated gamma for Robeson: 0.00, 1.33, 3.42, 4.69 for Double-crested Cormorant, Eastern Kingbird, Pine Warbler, Chipping Sparrow.

## Stated limitations
- Only a simple Dirichlet prior with neighbour pooling is used; a richer prior (for example learned intrinsic distance between counties) might do better
- Gains require accurate indirect information
- Other applications (time frames, no spatial distance) need different sharing priors
- Spatial Bayesian hierarchical models may give smaller sets but lose nominal coverage

## Stated future work
- More structured priors weighting counties differently
- Information sharing across time frames for a county

## Claims and support
Indirect set is alpha-valid for any estimated gamma computed from independent counties | proof | Theorem 2 and Section 2.4
Oracle ordering gives the smallest valid set | proof | Theorem 1
All conformal valid sets have the form of Equation 4 | proof | Theorem 2
Indirect sets are smaller than direct sets when prior is accurate | simulation | Section 3, Figure 1
Indirect sets are smaller in most NC counties, especially small ones | application | Section 4, Figure 3
Indirect sets handle ties among species more sensibly | application | Section 4.2, Haywood County
Computation does not depend on sample size | argument | abstract and Section 2

## Reader notes
[reader note] Validity rests on the multinomial model: eBird checklists are clustered by observer, site and flock, so birds are not exchangeable draws and nominal coverage for a new bird is untested; no coverage simulation or empirical check is reported, only cardinality.
[reader note] The simulation uses the true theta (times 10) as the prior, so it shows the best case; the estimated-gamma procedure of Section 2.4 is not simulated, so how often it loses to the direct set under misspecified neighbours is not shown.
[reader note] In the application, indirect sets are smaller in 65 and equal in 20 of 99 counties, which implies larger in the remaining counties; the text does not report how many or how much larger.
[reader note] Claim that neighbour independence guarantees validity ignores observers who contribute in several adjacent counties, which would make gamma depend on county j data.
[reader note] Ties and discreteness make the direct set conservative; the paper notes the direct set has higher coverage when tied species are all admitted. Randomised tie-breaking (as in classical conformal and exact binomial prediction) would give exact 1-alpha and a fairer cardinality comparison.
[reader note] Coverage is marginal over X and Y, not conditional on x, and is per county; no simultaneous statement over 99 counties and no multiplicity control. Compare Vovk et al. (2005) on marginal versus conditional validity.
[reader note] Prediction is of the species of a new bird, not of species presence or richness; with 393 species many rare ones carry negligible mass, so sets are a summary of abundance rank, not a survey of presence. Inclusion by effort (opt-in sampling) selection is not addressed: the target is the observed-bird distribution, not the true population abundance.
[reader note] The Section 4 statement that two counties have trivial indirect sets with sizes 8 and 14 is consistent with the text, but Figure 3 labels are garbled and were not checked.
