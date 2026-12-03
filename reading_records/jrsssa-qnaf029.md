---
paper_id: jrsssa-qnaf029
doi: 10.1093/jrsssa/qnaf029
title: Zero-inflated stochastic block modelling of efficiency-security trade-offs in weighted criminal networks
authors: ["Chaoyi Lu", "Daniele Durante", "Nial Friel"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2410.23838
source_version: arXiv preprint (submitted version, v1, 31 Oct 2024); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-8 (network plots, adjacency heatmaps, traceplot) are not in the text; only captions were read", "Matrices and some formulas in Sections 2-3 are partly garbled by extraction", "No supplementary material or code seen"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can a Bayesian stochastic block model for weighted (count) criminal networks separate redundancy groups, the strength of interaction (efficiency) and the excess of zero ties that may hide interactions (security), so that observed zeros can be ranked by how likely they conceal real ties?

## Setup and estimand
- Symmetric V x V matrix Y of counts (co-attended summits) between criminals; zeros may be true absence or deliberate or accidental non-observation.
- Each block (pair of groups h,k) has a zero-inflated Poisson law with zero-inflation probability pi_hk (security) and Poisson rate lambda_hk (efficiency); allocation z of nodes to groups has a supervised Gnedin process prior that uses exogenous locale-role labels c.
- Estimands: the partition z (point estimate by minimum posterior expected variation of information, credible ball), block parameters given the estimated partition, the probability that an observed zero hides a latent interaction (eq. 6 and 7) and the probability of a non-zero latent tie (eq. 8).

## Data
- Simulated networks: scenario 1 and 2 with V = 80 nodes and 5 groups, scenario 3 with V = 120 nodes and 10 groups; 100 replicates per scenario for the ZIP-SBM only.
- Infinito network: 84 criminals of the 'Ndrangheta in the Milan area, tie = number of co-attended monitored summits (one-mode projection of two-mode criminal by summit data), extracted from a pre-trial detention order covering a six-year operation; public (UCINET covert-network repository), pre-processed as in Legramanti et al. (2022).

## Methods
- ZIP-SBM: y_vu ~ ZIP(pi, lambda) per block, Beta(a,b) prior on pi, Gamma(a1,a2) prior on lambda, supervised Gnedin process prior on z (urn scheme eq. 11).
- Latent representation y = w(1-x) with w Poisson and x Bernoulli gives conjugacy and a closed-form marginal for X and W (eq. 9).
- Data-augmentation collapsed Gibbs sampler (Algorithm 1); partition summarised with the variation of information framework of Wade and Ghahramani; block parameters then re-sampled with the partition fixed at its point estimate.
- Competitors: supervised ESBM (Bernoulli, dichotomized ties) and a Poisson SBM, both with the same supervised Gnedin prior.

## Assumptions (as stated or clearly required)
- Conditional on groups, ties in a block are independent ZIP draws with common parameters (stochastic equivalence)
- Zeros arise from a mixture of a Poisson zero and an independent block-level concealment event (identifiable per Li (2012))
- Exogenous locale-role labels are informative but may be error-prone (prior reinforcement only)
- The number of groups is finite and random
- Observed summit co-attendances are a comprehensive record, so structured zeros are not just lack of monitoring

## Evaluation design
- Three simulated scenarios compared with ESBM and P-SBM on partition recovery (number of clusters, VI distance, NMI, expected VI, distance to credible bound).
- 100 replications per scenario for ZIP-SBM.
- Hyperparameters gamma = 0.3, alpha_c = 1, (a=1, b=9), (a1=1, a2=1); 10,000 draws after 10,000 burn-in; supervision labels contaminated by changing the allocation of 20 random nodes.
- Application to Infinito with the same defaults; qualitative reading against judicial documents.

## Key results (with numbers)
- Table 1, ZIP-SBM: estimated number of groups 5, 5, 10 and VI to the truth 0.00 in all three scenarios, NMI 1.00.
- Table 1, ESBM: groups 5, 4, 8; VI 0.00, 0.20, 0.40; NMI 1.00, 0.91, 0.87.
- Table 1, P-SBM: groups 5, 8, 13; VI 0.00, 0.45, 0.23; NMI 1.00, 0.84, 0.93.
- Table 2 (100 replicates, median): NMI 1.00, 1.00, 0.99; VI to truth 0.00, 0.00, 0.07; the 90% minus 10% quantile spread for VI is 0.00, 0.00, 0.24 in scenarios 1, 2, 3.
- Scenario 1 parameter recovery: mean absolute error for Pi is 0.03 for ZIP-SBM versus 0.52 for ESBM; for Lambda 0.03 versus 0.05 for P-SBM.
- Scenario 2 zero-inflation-free blocks (true pi = 0): estimates 0.007, 0.006, 0.012; true lambda = 4: estimates 3.9, 3.9, 4.4.
- Mean absolute error of the probability that a zero hides a positive interaction (eq. 7): 0.02, 0.15 and 0.10 in scenarios 1, 2, 3.
- Posterior standard deviation quartiles in scenario 1: [0.088, 0.102, 0.108] for Pi and [0.024, 0.030, 0.041] for Lambda.
- Runtime for 20,000 draws: 2.5 minutes for V = 80 and 5.5 minutes for V = 120 (plain R, laptop).
- Infinito: 14 occupied groups in the estimated partition; VI distance from the estimate to the 95% credible bound 0.301 against a maximum of 6.392 (log2 of 84); posterior standard deviation quartiles for the security and efficiency matrices [0.099, 0.102, 0.107] and [0.018, 0.031, 0.057].

## Stated limitations
- Estimation accuracy deteriorates in sparse blocks where there are few non-zero ties to inform the rate
- Block parameters are inferred conditional on the point-estimated partition, so uncertainty in z is not propagated
- Single network view: no multiplex or dynamic structure

## Stated future work
- Apply to other covert networks (UCINET repository), including terrorist networks
- Multiplex and dynamic extensions with parameters or partitions varying across views
- Other zero-inflated power series models

## Claims and support
ZIP-SBM recovers the true partition better than ESBM and P-SBM when sparsity or weights matter | simulation | Section 4, Table 1 (one network per scenario) and Table 2 (ZIP-SBM only)
Block parameters (Pi, Lambda) are accurately estimated | simulation | Section 4, scenario 1 errors and scenario 2 examples
Both pi and lambda are identifiable in a ZIP block | citation | Li (2012)
Results are robust to gamma, (a,b), (a1,a2) and initialization | simulation | Section 4 text, no table shown
The Infinito network displays hierarchical efficiency with increasing concealment among bosses | application | Section 5, Figures 6-8
Observed structured zeros are unlikely to be caused only by limited investigation | argument | Remark 2 and Section 5
Ignoring uncertainty in z has negligible effect on block-parameter intervals | argument | Section 3, no quantification

## Reader notes
[reader note] Identifiability of (pi, lambda) holds in the ZIP likelihood for a block with enough non-zero ties, but it is weak: as lambda goes to 0 a zero from the Poisson part and a concealed zero are indistinguishable, so pi is then driven by the Beta(1,9) prior. The reported posterior standard deviation quartiles of 0.088 to 0.108 for Pi in scenario 1 are close to the prior spread, which suggests prior dominance rather than 'accurate' learning.
[reader note] The 'security' probability in eq. 6 and 7 is a pure model-based quantity. Any departure from Poisson (overdispersion, transitivity from projecting a two-mode network onto criminals, clustering by summit) would put extra zeros in the excess-zero component and be read as concealment. No posterior predictive check or misspecified-model simulation is reported.
[reader note] The one-mode projection makes ties within a summit mutually dependent (cliques), violating the conditional independence of ties given z. The Poisson counts of co-attendance are therefore not independent draws; posterior sds are likely too small.
[reader note] Comparison on Pi uses the ESBM zero-tie probability as a proxy; this is not an estimator of the same quantity, so the 0.03 versus 0.52 contrast shows that the competitor is not designed for this target, not that it is worse. 'Orders of magnitude' overstates the ratio of those two errors.
[reader note] Table 1 is based on a single simulated network per scenario and the competitors are not replicated in Table 2, so the superiority claim has no variance estimate. Only ZIP-SBM is replicated, and the data are generated from the ZIP-SBM itself, which favors it; no simulation under a different truth is given.
[reader note] Sensitivity is reported in words only. For scenario 3 the setting (a1=2.5, a2=1) merged three groups, so the claim of robustness to hyperparameters is not uniform. Since the informative Beta(1,9) was chosen on simulated data with true pi up to 0.6, it is tuned to the setting.
[reader note] Fixing z at its VI point estimate and re-running for (Pi, Lambda) understates uncertainty (plug-in, as the authors admit); coverage is untested. Also, with the supervised prior, contaminated labels were only tested at 20 changed nodes.
[reader note] The substantive reading of the Infinito results (e.g. bosses hiding ties, a criminal recruiting outside his locale) is checked only against judicial narratives, with no held-out validation; hidden summits could equally reflect investigation coverage, which Remark 2 argues against but cannot test.
[reader note] Related known result: zero-inflated Poisson mixtures have flat likelihood regions when lambda is small (Lambert 1992), and nonidentifiability of structural versus sampling zeros without covariates is a standard point in the zero-inflated count literature.
