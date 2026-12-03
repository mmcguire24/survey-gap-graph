---
paper_id: jrsssa-qnaf146
doi: 10.1093/jrsssa/qnaf146
title: Understanding how network geometry influences diffusion processes in complex networks: a focus on cryptocurrency blockchains and critical infrastructure networks
authors: ["S M Mustaquim", "Asim K. Dey", "Abhijit Mandal"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2509.23450
source_version: arXiv preprint (v2, submitted version); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-7 (only captions)", "Online supplementary material (Figures S1-S8)", "R code (available upon request only)", "Text file contains NUL bytes; equations partly garbled"]
read_date: 2026-12-03
record_version: 1
---

## Research question
How do network topology, higher-order motif structure and node centrality shape the speed and extent of failure diffusion, in random graph models, an Ethereum transaction network and three European power grids, and can bootstrap and Bayesian tools quantify the uncertainty?

## Setup and estimand
Undirected (weighted or unweighted) graph. Diffusion is simulated with the Kertesz threshold (KT) model, and the SI network epidemic model is fitted by Bayesian MCMC. Quantities: fraction of infected nodes eta(t), average speed of diffusion nu = (eta(s) - eta(0)) / t_s, 4-node motif concentration C_i = N_i / sum N_i, and SI parameters (susceptibility, transmissibility on degree, betweenness and clustering, distance kernel, transaction-value effect, sparks rate).

## Data
Simulated ER, geometric random graph, Delaunay and stochastic block model networks (public, generated). Ethereum mainnet transactions from blocks 10,000,000 to 10,001,000, window 2020-05-04 14:48:40 to 14:58:40 UTC, giant component with 627 nodes and 666 edges, edge weight is transaction volume (public via Infura and Ethereum ETL). European power grids of Italy, France and Germany from the transmission operators' coordination union (nodes 273, 677, 445; public). Code available only on request.

## Methods
KT model (threshold, spontaneous adopter rate, blocked nodes) with seeds chosen randomly or as the top 1% by degree or betweenness. Percentile intervals from 1,000 simulation runs (called bootstrap confidence intervals). Edge-disjoint 4-node motif counting by Weisfeiler-Lehman hashing; correlation of motif concentration with speed across SBM runs. k-sample Anderson-Darling test for differences of infection curves. SI model with susceptibility, transmissibility and kernel functions, continuous-time likelihood, Metropolis-Hastings in Pathogen.jl with weakly informative priors.

## Assumptions (as stated or clearly required)
- Static undirected network (directionality ignored, acknowledged)
- Constant susceptibility psi_S = 1.0 for all nodes
- Poisson / exponential inter-event structure of SI model
- KT parameters set experimentally, not estimated
- Network sampled in a short window is representative of Ethereum
- Priors chosen to give an informative diffusion process
- Correlation of motif concentration with speed is read causally

## Evaluation design
Simulation: 1,000 instances each of ER (300 nodes, p 0.02), GRG (300 nodes, radius 0.08) and DT (300 points) with about 900 edges, KT with eta 0.01, k 500, delta 0.001, beta 0.05, tau 0.30 and 0.40. SBM with n 600, k 3, p_w 0.030, off-diagonal p_b varied over 10 values from 0.001 to 0.01, 1,000 runs per configuration. Case studies: Ethereum KT with three seeding strategies and SI fit with 200,000 MCMC iterations, burn-in 20,000; power grids KT with k 200, tau 0.30 and SI fit with the same chain length.

## Key results (with numbers)
- DT networks infect fastest, GRG slowest at equal mean degree (about 6) and about 900 edges.
- Motif correlations with speed (mean, sd over 1,000 simulations): M1 0.9447 (0.0385), M2 0.8345 (0.0860), M3 0.4776 (0.2554).
- Ethereum: random seeding gives much lower infected fraction than degree or betweenness seeding; k-sample Anderson-Darling p-value<0.001.
- Ethereum SI posterior means: zeta 0.0001 (3.804x10^-5, 0.0002), alpha 0.0616 (0.0107, 0.1872), gamma 1.5190 (1.0148, 1.9668), theta 30041.2 (9391.13, 63724.2), phi1 1.9022 (0.6492, 4.4153), phi2 1.0475 (0.1119, 3.0667), phi3 4.5457 (0.0034, 9.7166).
- Power grids (Table 3): Germany 445 nodes, 567 edges, average path length 11.7510, diameter 30; Italy 273, 375, 9.7420, 28; France 677, 913, 9.5920, 26. By timestep 25, 60% of nodes infected in Italian and German grids. Anderson-Darling across grids p-value<0.001.
- Table 4 phi3 posterior means: Italy 0.1214, Germany 3.1224, France 0.0556.
- Computation about 48 hours per MCMC fit.

## Stated limitations
- Networks treated as undirected, ignoring transaction and power flow direction
- No comparison against randomized null models of the observed networks yet

## Stated future work
- Adaptive strategies against targeted attacks
- Optimising structure for controlled diffusion
- Cross-network motifs in interdependent networks
- Predictive models using big data and AI
- Directed diffusion dynamics and null-model comparisons

## Claims and support
Network type changes diffusion speed (DT fastest, GRG slowest) | simulation | Section 3.1, Figure 2
Star (M1) and line (M2) motif concentrations strongly raise diffusion speed | simulation | Section 3.2, Table 1
Hub-dominated Ethereum network resilient to random failure but vulnerable to targeted attack | application | Section 4.1, Figures 4 and 5; argument for heavy tail
Degree, betweenness and clustering significantly drive transmissibility in SI fits | application | Tables 2 and 4
Clustering coefficient has substantially greater impact than degree and betweenness | application | Table 2 point estimates only
The three power grids differ significantly in diffusion rate | application | k-sample Anderson-Darling, p-value<0.001
Intervals over simulation runs quantify diffusion uncertainty | simulation | Appendix B

## Reader notes
[reader note] Algorithm 1 line 9 adds a node if the neighbor fraction is at least tau OR r_v >= delta. With delta 0.001 and r uniform on (0,1), the second condition holds almost surely, so nearly every non-blocked node is infected at step 1 irrespective of topology. The text describes delta as a small spontaneous rate (r < delta). Either the pseudocode is a typo or results are driven by a bug; this must be resolved before any KT result is trusted.
[reader note] The 'bootstrap confidence intervals' are empirical 2.5th and 97.5th percentiles over independent simulation replicates (Appendix B). These describe Monte Carlo spread of the process, not sampling uncertainty of a parameter, and no resampling is involved. For the single real networks (Ethereum, grids) there is no replication of the graph, so no uncertainty about the network itself is captured.
[reader note] The Anderson-Darling k-sample test is applied to infection-fraction series over time, which are strongly autocorrelated and monotone, and are not iid samples; p-values below 0.001 are uninformative. With simulations one can always drive p to zero by adding runs; effect sizes are needed.
[reader note] Table 1 correlations: it is unclear what is correlated (across runs within a configuration, or across configurations). Varying p_b changes edge density, component structure and total motif counts together, so motif concentration is confounded with density and with the inter-block bridge edges; the causal reading that motifs accelerate diffusion is untested (a degree-preserving rewiring or configuration-model control would test it). Concentrations are compositional (sum to 1 over motifs), so M1, M2, M3 correlations are mechanically linked.
[reader note] Inconsistency: Section 3.2 says star (M1) and line (M2) motifs facilitate diffusion with very high correlations 0.9447 and 0.8345, while the Discussion says star and square-type motifs enhance diffusion and long line-type motifs have minimal impact. M3 is not identified as the square in the text.
[reader note] Prior-support inconsistency: Section 4.2 gives alpha prior U(1,2) but the reported posterior mean 0.0616 with interval (0.0107, 0.1872) lies entirely outside it, which is impossible for a Metropolis-Hastings posterior under that prior. Likewise phi priors U(0,10) or U(0,5) bound the parameters at zero, so the rule 'significant if the 95% credible interval excludes zero' is automatically satisfied and is not a test. Posterior intervals such as phi3 (0.0034, 9.7166) in Table 2 nearly span the prior, so 'substantially greater impact of clustering' is prior-driven, not supported by data.
[reader note] Statements that degree, betweenness and clustering are 'key determinants' in all three grids conflict with Table 4, where Italy phi1 mean is 0.0153 and phi3 for Italy and France are small (0.1214 and 0.0556) with intervals reaching about zero. The text also says 'influence of clustering is stronger in Germany than in Italy and France', which matches the table, but not 'in both blockchain and power grid networks'.
[reader note] Identifiability: X1, X2, X3 (normalized degree, betweenness, clustering) are strongly collinear in sparse graphs (627 nodes, 666 edges is nearly a tree), and the kernel parameters alpha, gamma and theta are weakly separated. Posteriors are likely correlated; marginal intervals alone are misleading. Convergence evidence is only trace plots; no R-hat or effective sample size is reported. The Ethereum SI event times are not described (which node was initially infected, what event is observed), so the SI likelihood's data are unclear.
[reader note] The Ethereum network comes from a 10 minute window; with 627 nodes in the giant component, the hub-dominated claim rests on a fitted exponential curve to the degree distribution (Figure 3), which is evidence for a light tail, not a power law (Broido and Clauset 2019 caution against casual scale-free claims). The claim of vulnerability to targeted attacks is a standard Albert et al. 2000 result rather than a new finding, and no random-graph or null-model baseline of equal size is given. The conclusion that high-centrality seeds spread faster is nearly built in.
[reader note] Generated data comparisons: ER, GRG, DT are matched on edge count but the DT is planar with bounded degree and no hubs, while GRG has strong clustering; the GRG radius 0.08 in a unit square with 300 nodes can leave isolated nodes and fragments, which may explain slowest diffusion via reachability rather than geometry. Reported mean degree 'approximately 6' versus the formula pi r^2 n (n-1)/2 ignores boundary effects. Seeds: top 1% of 300 nodes is three nodes.
[reader note] Societal-implication paragraphs (financial equity, digital inequality) are not supported by any analysis in the paper.
