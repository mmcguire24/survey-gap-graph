---
paper_id: jrsssa-qnae155
doi: 10.1093/jrsssa/qnae155
title: Mid-quantile mixed graphical models with an application to mass public shootings in the U.S.
authors: ["Luca Merlo", "Marco Geraci", "Lea Petrella"]
journal: JRSS A
date: 2026-01
source_url: https://arxiv.org/pdf/2309.05084
source_version: arXiv preprint (v2, submitted version, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Tables 1-4 (variable list, descriptive statistics, AUC and timing, selection-criterion performance) are referenced but absent from the text", "Figures 1-6 (true graph, ROC curves, time series, estimated graphs, centralities) not available", "Results of the quantile-level sensitivity analysis are stated as not shown", "Some equations in the simulation design are garbled by extraction"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can conditional dependence among a mix of continuous, ordinal, count and binary variables be recovered as a sparse graph without parametric distributional assumptions, using conditional mid-quantiles, and what does this show for mass public shootings in the US?

## Setup and estimand
Undirected graph over p variables. Edge (j,k) exists if variable j is conditionally dependent on k given all others. Each node's conditional mid-quantile (Parzen) at level tau is modelled as a linear function (after a monotone link) of the other variables. The estimand is the edge set E, defined as the pairs with a nonzero coefficient at any quantile level on a grid.

## Data
Violence Project mass shooter database (public, free, funded by the US National Institute of Justice; built from public records and open-source material). 188 mass shootings from 1966 to 2022 with male perpetrators only; one shooting removed for incomplete records. 14 variables: killed, injured, number of firearms, median victim age, offender age, immigrant status, relationship status, six domain scores (social contagion, crime and violence, trauma, crisis, mental health, grievance, each an average of dichotomised items) and prior relationship with the site. Missing values (0.65% of the data) imputed by k-nearest-neighbour medians with k = 13. Simulation data are synthetic (p = 10 nodes, n of 500 and 1000, R = 100 replications). Access: public.

## Methods
Mid-CDF G = F - 0.5 m. Step 1 estimates the conditional CDF by separate logistic regressions at each distinct observed value, then monotonises by rearrangement. Step 2 interpolates the mid-CDF and solves an implicit equation for the coefficients with a weighted LASSO penalty (eq. 4). Neighbourhood selection runs this node by node over a grid of quantile levels; the edge set is the union of nonzero coefficients across levels and across the two directions (j,k) and (k,j). The penalty lambda is chosen by a BIC-type criterion (eq. 7) with constant C_n. Proposition 3.1 states that Y_j is conditionally independent of Y_k given the rest if and only if the coefficient is zero at all tau.

## Assumptions (as stated or clearly required)
- The conditional mid-quantile of each node is linear in the other variables after a known monotone link (eq. 2)
- Nominal-scale variables are excluded
- Conditional logistic models for the CDF at each support point are adequate
- Observations are independent and identically distributed
- Missing values are adequately handled by nearest-neighbour imputation
- Sparsity of the true graph, with the BIC constant C_n diverging

## Evaluation design
Simulation with a 10-node mixed graph (5 continuous, 5 discrete, 12 true edges), n in {500, 1000}, R = 100. Compared QMGM with 1, 3, 7 and 17 quantile levels against the mean-based LASSO-GLM MGM by ROC curves and AUC; compared five selection criteria (BIC with several C_n, and AIC) by precision, TPR, FPR, F1, MCC and accuracy. A second simulation replaced two discrete nodes by binary ones. Application to the shootings data compared QMGM (octile, 7 levels) with MGM by edge counts, normalised Hamming distance and centrality measures. No variance or uncertainty quantification for edges.

## Key results (with numbers)
- Simulation: AUCs of QMGM are always greater than that of the mean-based MGM; QMGM7 and QMGM17 perform essentially the same.
- With binary nodes the single-quantile QMGM1 is not consistently better than MGM; the authors recommend several quantile levels.
- AIC overfits; BICp worked well in detecting true edges while resisting overfitting.
- Application: 60 edges for QMGM against 41 for MGM; normalised Hamming distance between the two graphs 0.363.
- Sensitivity to quantile levels (not shown): 54 edges for L = 1 and 62 for L = 17; Hamming distance between L = 7 and L = 17 about 0.02.
- Variables age, injured, mental and social have the highest degree; injured and social are the most central by betweenness and closeness.
- Perpetrators were aged 33 years on average and 14% had immigrant status.

## Stated limitations
- A single penalty parameter is used for all edge types
- The temporal dimension is ignored although the data show a steep rise over time
- Location-level demographic, social and economic indicators are not included
- Nominal variables are excluded
- Mid-quantile estimation for binary nodes has higher variability than a GLM estimator, so single-quantile QMGM can lose to MGM

## Stated future work
- Separate penalties for different edge types
- Dynamic version of QMGM over time
- Adding area-level covariates for the shooting location
- Better reporting systems to improve the quality of mass shooting data

## Claims and support
Mid-quantile coefficients are all zero iff conditional independence (Proposition 3.1) | proof | Section 3
QMGM recovers edges better than mean-based MGM in AUC | simulation | Section 5, Figure 2
QMGM7 and QMGM17 are essentially equivalent, so more levels are not justified | simulation | Section 5
BIC-type criterion with chosen C_n selects the true structure well | simulation | Section 5, Table 4
QMGM reveals more complex dependence among shooting variables than MGM | application | Section 6, Figure 5
Results are robust to the number of quantile levels | application | Section 6, results not shown
Findings are consistent with prior literature on mental health and mass shooters | citation | Section 6

## Reader notes
[reader note] Proposition 3.1 is stated under the linear mid-quantile model (2). A zero coefficient at all tau only gives conditional independence if the linear form is correct; a dependence that is symmetric or nonlinear in Y_k (for example Y_j depends on Y_k squared) can give zero linear coefficients at every tau. The proof is short and does not treat the interpolation step for discrete variables or misspecification.
[reader note] The edge set takes the union over quantile levels and both directions (OR rule), which inflates false positives with L levels and p nodes; no multiplicity control or edge-level uncertainty (bootstrap, stability selection of Meinshausen and Buhlmann 2010) is given.
[reader note] The BIC constant is inconsistent across the paper: in simulation BICp (C_n = log(p-1)) is said to resist overfit and work well, but in the application the same penalties are said to give excessive overfit and plain BIC (C_n = 1) is used. With n = 188 and p = 14 the simulation (n of 500 and 1000, p = 10) does not cover the application regime. Also, 60 edges out of the 91 possible pairs is a dense graph for a method meant to give sparse networks.
[reader note] The 12-edge claim cannot be checked as the true graph is only in a figure; the Bernoulli specification for Y10 in the binary scenario appears garbled or mis-specified (the logistic probability expression lacks a 1 plus before the exponential), so reproducibility is doubtful. Tables 1 and 2 are both cited for the variable list.
[reader note] The data are a census-like compilation of events with no sampling design; edge inference here is descriptive. Restriction to male offenders and exclusion of one shooting for incomplete records, plus kNN imputation of 0.65% of values, treated as known data. Domain scores are averages of dichotomised items, so they are bounded discrete variables treated via log or identity links; the choice of link for the bounded scores is not discussed.
[reader note] Policy language in the conclusions (gun control, mental health campaigns) goes beyond an undirected conditional-dependence graph with no causal interpretation. Observed dependence among variables coded from post-event records may reflect how the database was coded (retrospective evidence of symptoms).
[reader note] The Hamming distance 0.363 between QMGM and MGM is read as 'markedly different', but no reference distribution (e.g., the distance between two bootstrap graphs of the same method) is given.
