---
paper_id: jrsssa-qnag129
doi: 10.1093/jrsssa/qnag129
title: Priors from envisioned posterior judgments: a novel elicitation approach with application to Bayesian clinical trials
authors: ["Yongdong Ouyang", "Janice J Eng", "Denghuang Zhan", "Hubert Wong", "The WnW Research Team"]
journal: JRSS A
date: 2026-12
source_url: https://arxiv.org/pdf/2409.05271
source_version: arXiv preprint v3 (submitted version, CC BY-NC-ND), published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Materials S1 (questionnaire) and S2 (example feedback) not in text", "Figures 1 and 2 are not visible (only captions and the feedback text of Figure 1)", "reference list removed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can an expert's prior for a trial parameter be inferred from point-estimate judgments of the posterior mean under hypothetical datasets, so that prior-posterior coherence is built in and measurable, without asking the expert for any probabilistic statement?

## Setup and estimand
Parameter theta (here a one-year time trend in 6-minute walk distance, in metres, in the usual-care arm of a stepped-wedge trial). Data model Y|theta ~ N(theta,1/tau); conjugate normal prior N(mu0,1/tau0). For each of K hypothetical outcomes (n_k, ybar_k) the expert gives a point estimate of the posterior mean. The inferred prior is the (mu0,tau0) minimising root mean square discrepancy (RMSD) between elicited and model posterior means; RMSD and per-scenario discrepancies are fed back as a coherence measure.

## Data
Elicited responses from 10 experts (2 physicians, 8 physical therapists) on 16 hypothetical scenarios (Table 1: no data; n of 10, 30 or 100 with mean change 0, +10, +30, -10 or -30 metres). Initial round plus a revised round (7 experts resubmitted). Units are metres. Aggregate tables only in the paper; individual responses not printed. Authors state no new data were generated.

## Methods
Posterior mean mu_k(a) = (tau0*mu0 + n_k*ybar/s2)/(tau0 + n_k/s2) with s2 the sample variance; squared-difference discrepancy; two-parameter least-squares fit. Process: introductory document, Q&A session, first responses, written general and individual feedback (table, plot, narrative), revised responses with all scenarios shown in one table.

## Assumptions (as stated or clearly required)
- Conjugate normal prior and normal data model
- Expert's responses are noisy reports of a single coherent posterior-mean function
- Expert's prior is unchanged between initial and revised round (no real belief change)
- Data variance s2 is treated as a known constant in the posterior mean
- RMSD is an adequate coherence measure (flagged by authors as unsettled)

## Evaluation design
Single-site feasibility pilot with the trial team as experts; no comparison with other elicitation methods, no replication, no simulation.

## Key results (with numbers)
Initial inferred prior means ranged from -30.8m to 3.8m and SDs from 0.2m to 118.6m. Three experts (1, 2, 3) had RMSD below 3m (1.2, 1.3, 1.7). Expert 10 had RMSD 21.7 and appeared to misunderstand the task. Seven experts revised; of five with initial RMSD above 6m, four reached revised RMSD below 4m. Revised RMSDs: expert 6 3.9, expert 7 1.6, expert 9 2.8, expert 10 3.7, expert 8 6.3. Except expert 10, revised priors differed only modestly from initial ones. Expert 1 revised to mean 0.0, SD 0.0, RMSD 0.0.

## Stated limitations
- Only a univariate normal mean with conjugate prior studied
- RMSD may not be the right coherence metric, and adequate coherence is undefined
- Results depend on process details (presentation of scenarios, amount of guidance)
- Anchoring and pressure to revise
- No comparison with other elicitation approaches; no standard criterion exists
- Lack of practical software

## Stated future work
- Non-conjugate and multi-parameter problems with MCMC
- Better coherence metric
- Guidance and feedback design
- Extension to early-phase trials and health economics

## Claims and support
Method yields prior-posterior coherence assessment | argument | Section 2
Method reduces cognitive burden (point estimates only) | argument | Sections 1 and 4, no measurement
Feedback and revision markedly improve coherency | application | Table 3
Method is feasible in practice | application | WnW case study with 10 experts
Method applies to other trial designs and non-trial settings | argument | Discussion

## Reader notes
[reader note] Identification: the model depends on tau0 and s2 only through the product tau0*s2 (weight w = n/(n+tau0*s2)). The paper does not say what s2 is in each hypothetical scenario (the scenarios give only n and ybar), so the reported prior SD in metres is not identified without an assumed s2 and cannot be interpreted as a belief about uncertainty.
[reader note] The elicited responses carry only the shrinkage weight at three sample sizes, so the prior variance is estimated from a few distinct n values; expert 10 SD 118.6 and expert 1 SD 0.2 suggest the fit is poorly conditioned. No standard errors or profile of the RMSD surface are given.
[reader note] Low RMSD measures internal monotone shrinkage consistency, not the correctness of the prior; a degenerate prior (SD 0.0, RMSD 0.0 for expert 1 after revision) is perfectly coherent, since an expert who ignores data always responds with the prior mean. Coherence is thus achievable by ignoring the data, and the metric should be paired with a dogmatism check.
[reader note] Text and tables disagree in places: Table 2 reports expert 5 RMSD 5.6 but Table 3 reports 5.5; expert 8 RMSD is 6.6 in Table 2 and 6.7 in Table 3; expert 5 mean 3.8 and text states same; expert 3 initial SD 4.3. The text refers to Figure 1 for observed versus fitted responses, but the figure is Figure 2. Table 2 header uses the label 6WMT/6MWT inconsistently.
[reader note] The claim of 'five of seven experts with RMSD larger than 6m' counts expert 6 whose initial RMSD is printed as 6.0, so 'larger than' is borderline.
[reader note] Revision improvement is partly mechanical: after the feedback told experts how to be consistent and a comparison table was added, responses were moved toward the fitted curve. Without a control arm (revision without feedback) improvement cannot be attributed to the method; also the claim of reduced cognitive burden was not measured. The final comparison paragraph is circular: the fit minimises RMSD by construction.
[reader note] Related known work: indirect elicitation via predictive or posterior judgments (Kadane and colleagues' predictive elicitation; Winkler 1967), and Ohagan et al. 2006 on elicitation; the method is nonlinear least squares, so standard asymptotics and the delta method apply for a given number of scenarios if noise is modeled.
