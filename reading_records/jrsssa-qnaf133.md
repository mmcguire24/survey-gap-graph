---
paper_id: jrsssa-qnaf133
doi: 10.1093/jrsssa/qnaf133
title: Statistical modelling of networked evolutionary public goods games
authors: ["Hiroyasu Ando", "Akihiro Nishi", "Mark S. Handcock"]
journal: JRSS A
date: 2026-07
source_url: https://arxiv.org/pdf/2501.07007
source_version: arXiv preprint v1 (submitted version, 13 Jan 2025); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 (only axis labels extracted)", "supplementary material (the text file appends a supplement on ERGM/TERGM/STERGM definitions, read)", "GitHub code and data not inspected"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can separable temporal ERGMs (STERGMs) be extended to many independent small dynamic networks, with exact likelihood inference instead of MCMC, and what do they reveal about tie formation and persistence in a networked public goods game?

## Setup and estimand
G independent games, each with a small undirected network over n actors observed at T time points. Transition probabilities from t-1 to t are split into a formation model and a persistence model, each an exponential family in network statistics. Parameters are assumed equal across games and time. Targets are the formation and persistence coefficients (edge, triangle, cooperation homophily, defection homophily, absolute wealth difference), read as conditional log-odds.

## Data
Own online experiment on Prolific with the Breadboard platform, November 2024: 20 games, 120 participants, 6 players per game, 7 rounds, initial wealth of 500 units, cooperation costs 50 units per neighbor and gives 100 units to each neighbor. Ties start as an Erdos-Renyi graph with five ties. Opt-in online participants. Code and available data stated to be on GitHub (partial public access).

## Methods
Exact likelihood by enumerating all networks on n nodes for the normalising constants, maximised with BFGS; standard errors from the numerically returned Hessian; deviance (likelihood ratio) tests for nested models; same statistics in formation and persistence models; period-by-period refits as a homogeneity check. Validity is argued from small-network ERGM MLE studies and from asymptotics in G.

## Assumptions (as stated or clearly required)
- Games are independent and nodes are distinct across games
- Formation and persistence are conditionally independent given the previous network (separability)
- Parameters are homogeneous over time and games
- Asymptotic normality of the MLE is relevant when G is about the size of n
- Statistics are correctly specified, with cooperation status and wealth treated as given covariates

## Evaluation design
Single empirical application: Wald-type significance of coefficients, deviance comparison of null, covariate-only and full models, and per-time-point refits (figures) to check homogeneity. No simulation study.

## Key results (with numbers)
Formation: Edge -1.358 (0.195)***, Triangle -0.260 (0.096)**, Homophily (cooperation) 1.069 (0.183)***, Homophily (defection) 0.438 (0.255), Absolute wealth difference -1.084 (0.542)*. Persistence: Edge 1.682 (0.210)***, Triangle -0.023 (0.133), Homophily (cooperation) 1.677 (0.276)***, Homophily (defection) 0.106 (0.225), Absolute wealth difference -1.099 (0.469)*. Deviances: Null 2911.22; Only-Covariates 1742.47 (change 1168.74 on 8 d.f., p 0.000); Full 1734.79 (change 7.68 on 2 d.f., p 0.021). At time 6 there are no defections, so the defection-homophily MLE is negative infinity in the formation fit.

## Stated limitations
- Exact enumeration works only for small networks, fewer than ten nodes
- Parameters cannot be compared across networks of different size
- Homogeneity over time and games is assumed

## Stated future work
- Treatment conditions as covariates
- Varying network sizes via size and composition adjustment
- Other small-group settings such as families, workplaces, schools, hospitals

## Claims and support
Exact-likelihood STERGM gives more reliable estimates, standard errors and likelihood ratios than MCMC | argument | Section 3
MLE is valid with G=20 and n=7 | citation | Vega Yon et al. 2021, Bogdan et al. 2022 and asymptotic argument
Cooperators preferentially form and keep ties with cooperators | application | Table 1
Ties completing triangles are less likely to form | application | Table 1 formation triangle
The triangle term matters for dynamics | application | Table 2 deviance test
Parameters are stable across time | application | Figures 5 and 6 (not seen)
STERGM is a subclass of TERGM | proof | supplement, equation 20

## Reader notes
[reader note] The text says n=7 and a bound n<=7, but each game has 6 participants, so the network has 15 dyads; the n=7 figure is not reconciled with the design.
[reader note] The deviance test in Table 2 concerns two triangle parameters jointly, yet the persistence triangle estimate is small relative to its standard error; the p value of 0.021 is therefore driven by formation and the text's conclusion about the triangle term is only about formation.
[reader note] The deviance of 1168.74 is stated while the printed deviances differ by 1168.75 (2911.22 minus 1742.47); this looks like rounding of unprinted decimals, a minor reporting point.
[reader note] Conditional dyadic independence (supplement equations 6, 22, 23) holds only for dyad-independent statistics; with a triangle term it fails and the normalising constant needs enumeration over all graphs, which the paper does, but the interpretation as plain conditional odds then needs the change-statistic form.
[reader note] Homophily is defined on previous-round choices and wealth is a time-varying outcome of earlier decisions; cooperation status is endogenous to network ties, so coefficients are associations, not causal effects, and the likelihood treats these covariates as fixed.
[reader note] Each participant sits in many dyads and plays 7 rounds, so tie observations are dependent through persons; the model assumes only game-level independence and uses parameters shared across all, so person-level heterogeneity (random effects) is not modelled; the Hessian-based standard errors may be anti-conservative.
[reader note] With G=20, finite-sample properties of Wald tests and the deviance test are asserted by citation only; a parametric bootstrap or simulation under the fitted model would test the chi-square reference, and there is separation (infinite MLE) in a time slice, which signals sparse data.
[reader note] Ten coefficients and 14 period-specific fits are examined with no multiplicity control; several effects (wealth difference, p about 0.05) are marginal.
[reader note] Prolific participants are an opt-in sample and the setting is a lab-style game, so generalisation to other populations is untested.
[reader note] The Section 5 reference in the Introduction does not match the paper's numbering (application is in Section 3.1), a presentation inconsistency.
