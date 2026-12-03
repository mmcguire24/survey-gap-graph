---
paper_id: jrsssa-qnaf180
doi: 10.1093/jrsssa/qnaf180
title: Tensor time series change-point detection in cryptocurrency network data
authors: ["Andreas Anastasiou", "Ivor Cribben"]
journal: JRSS A
date: 2026-04
source_url: https://arxiv.org/pdf/2510.06211
source_version: arXiv preprint v1 (submitted version, 7 Oct 2025); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 and 2 not visible", "Supplementary Materials (Enron results, CP1 and CP0 simulations, Tables 5 and 6 on autocorrelation and HOSVD) not in text file", "Simulation tables are garbled by extraction: some cells merged (for example the TenSeg rows), so only a few cell values could be read reliably", "Method details on the information criterion are only referenced to Anastasiou et al. 2022"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Can changes in the network (cross-covariance) structure of a tensor of several linked trading networks be detected jointly, so that manipulation spanning several cryptocurrency tokens is visible, and does the proposed method beat adapted competitors?

## Setup and estimand
Data form a K-way tensor (tokens x investors x investors x time). Null: the network structure Theta_t is constant over time. Alternative: there are N unknown change-points where Theta changes. The targets are the number and locations of change-points in the second-order structure.

## Data
Ethereum blockchain token networks, public. Six tokens (bat, golem, mcap, statusnetwork, storj, tenxpay) with market value above $100M, 100 investors, 300 days from July 11, 2017 to May 7, 2018, tensor of dimension 6x100x100x300. Edge weight is the normalised number of transactions. Second dataset: CALO Enron email (public), 184 addresses, 189 weeks, 33 topics (results only in supplement). Simulated tensors with 20x20x20xT, T of 200, 300 or 660.

## Methods
TenSeg: (1) CP decomposition by alternating least squares (rTensor), rank chosen by NORMO (redundancy threshold default 0.7); (2) wavelet periodograms of the decomposed series, scaled CUSUM, Isolate-Detect expanding intervals, aggregation by l2 or l-infinity mean-dominant norm, threshold of the form C sqrt(log(T d^(1/4))) or an information criterion over a solution path (CCID of Anastasiou et al. 2022). Competitors, applied after the same CP step: SBS, Barnett-Onnela, Ratio, Wang-Yu-Rinaldo, Galeano-Pena.

## Assumptions (as stated or clearly required)
- Network changes correspond to changes in mean of piecewise-constant periodogram sigma, with standard normal possibly autocorrelated noise
- Minimum spacing between change-points exceeds the interval increment lambda_T
- CP rank is fixed in advance; ALS converges to a useful local solution
- Simulations use i.i.d. data across time in the main tables
- Tensor data follow a Sylvester tensor equation with sparse precision matrices (AR, star-block, Erdos-Renyi)

## Evaluation design
500 replications per scenario. Settings CP0, CP1, CP4 (change-points at t=100,150,200,250) and CP10 (T=660, every 60 steps). Three precision structures, CP components 20, 10, 5. Metrics: frequency distribution of estimated minus true number of change-points, scaled Hausdorff distance, run time. Extensions: AR(1) noise with coefficient 0.7, HOSVD instead of CP, small change magnitude (rho from 0.4 to 0.6). Real data: compare detected points with a Wikipedia Ethereum timeline.

## Key results (with numbers)
- Across the 18 multiple-change-point combinations TenSeg performs best in 16 and has the smallest Hausdorff distance in 16.
- In the two combinations where GP wins, TenSeg has d_H of 0.006 against 0.001 for GP, and is within at most 17 of 500 iterations in exact count.
- AR, CP10 with 5 components: TenSeg gets the exact number in 466/500 iterations, the next competitor in 57.
- Small-change setting (change magnitude 0.2 instead of 0.6): TenSeg best in all combinations, correct number in at least 75% of cases for large enough rank, degrading when rank is 5, especially CP10.
- Ethereum: NORMO selected 4 components; 7 change-points detected at t = 31, 66, 98, 115, 160, 209, 258; thresholding rule gives t = 33, 51, 98, 115, 160, 209, 258.
- Run times are of order seconds.

## Stated limitations
- Performance degrades for small change magnitudes when the number of CP components is small
- Performance deteriorates for Erdos-Renyi graphs with autocorrelation and multiple change-points
- Slight underestimation under HOSVD for ER with 5 components
- Computational cost may be challenging in higher dimensions
- True change-points of the Ethereum data are unknown

## Stated future work
- Online version of the detection
- Subsampling or pre-averaging to handle strong serial correlation

## Claims and support
TenSeg beats adapted competitors in accuracy of number and location of change-points | simulation | Section 4.3, Tables 2-4
TenSeg robust to number of CP components | simulation | Section 4.3, Section 6.3 (qualified)
TenSeg robust to autocorrelation and to the decomposition method | simulation | Section 6.1, 6.2 (supplement tables)
Detected Ethereum change-points coincide with macro events and reveal possible manipulation | application | Section 5.1
Method generalises to other tensor networks | application | Section 5.2, supplement
TenSeg is easily adaptable to online detection | argument | Section 3.4, Introduction
High power in challenging scenarios | simulation | Section 4.3, 6.3

## Reader notes
[reader note] No theory is given for the combined decomposition plus CCID pipeline. The CP factors are estimated on the full series, including the change-points, by non-convex ALS, so the claim that a covariance change in the tensor becomes a detectable mean change in the periodogram of the decomposed series is not proved, and the cited consistency results for CCID do not cover the estimated-factor step.
[reader note] The reported evidence is only simulation, with the simulation tensors drawn from the Sylvester equation using identical sparse precision matrices in every mode, a very favourable low-rank structure. The no-change scenario CP0 is described but its results are in the supplement, so the main text gives no false-positive rate.
[reader note] Competitors are not designed for the CP-decomposed series and were run with code provided privately or adapted; some (WYR, Ratio) produce very large overestimates, which may reflect default tuning rather than inherent weakness. TenSeg's threshold constant C and penalty are not shown to be tuned independently of the simulation designs.
[reader note] The Ethereum validation matches 7 detections to a long public event timeline using windows of up to several days and sometimes events after the detected date (for example the January 4, 2018 event for a change-point on December 18, 2017). With a dense calendar of events and no test against random dates, this is confirmation by post hoc matching, with no multiplicity or placebo control.
[reader note] The text says the Hausdorff distance has the unit of the largest segment length, and bold marks methods within 10% of the best count; text claims of 'at least one order of magnitude' for d_H should be checked against the tables, which are garbled in the extract. The abstract language about fraud and manipulation detection is not backed by any labelled manipulation case.
[reader note] The result that exact detection with only 5 components in CP10 is 466/500 while the rank is lower than the true structure suggests the decomposed time series retain change signal even under rank misspecification, which fits known results that low-rank CP factors still carry second-order information, but a Hausdorff or localisation rate is not given. The edge weights (normalised transaction counts) are count data, not Gaussian, so the multiplicative Gaussian periodogram model is untested on the real data.
