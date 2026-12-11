---
paper_id: rest-rest-a-1878
doi: 10.1162/rest.a.1878
title: Structuring Cash Transfers: Cash Flow Preferences, Seasonality, and Financial Decisions in Rural Kenya
authors: ["Carolina Kansikas", "Anandi Mani", "Paul Niehaus"]
journal: Review of Economics and Statistics
date: 2026-10-16 (online)
source_url: https://ora.ox.ac.uk/objects/uuid:61ff7c49-c159-4e06-b85f-5051fffffeda/files/sqj72p9947
source_version: author accepted manuscript (Oxford ORA, acceptedVersion, CC BY-NC-SA); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (plots read only through captions and notes)", "appendix tables A.6 to A.30 read only selectively (main text, Table A.1, A.3, A.4, Appendix B and D read; the rest skimmed by heading)", "Appendix C survey wording not read", "pre-analysis plan report not in text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
What structure of an unconditional cash transfer (number of tranches and start date) do low-income rural Kenyan households prefer, how does structure causally affect later income, and are stated timing preferences themselves sensitive to small differences in cash on hand when they are elicited?

## Setup and estimand
- Preferences study: GiveDirectly gave 513 households a transfer of USD 1,000 by M-Pesa after a small token transfer; recipients stated preferred tranche count (one, two, four, twelve) and start month. 10% received their stated preference on each dimension, 90% a uniform random draw, so the 90% give causal effects of timing and tranching.
- Timing effect on endline income is estimated with a quadratic in the share-weighted month of receipt (Equation 2), IV on assigned timing; the same quadratic is fitted to public data of Egger et al. (EHMNW) with village-level timing randomization (Equation 3).
- Token transfer timing (about four weeks or four days before elicitation) was randomized, giving the effect of recent cash on stated deferral.
- Derived quantities: the income-maximizing month, the mean effect if everyone got their preferred timing, and a product-of-effects estimate of the income gain from perturbing the token timing (Appendix D).

## Data
- Preferences study: 513 households in Siaya County, Kenya; baseline (533 surveyed, 20 removed), preferences survey January 2015, endline July-August 2016; income and expenditure in USD (KES 87 per USD 1); about 90% randomly assigned timing/tranching (N about 420 for income); access: not stated in the text (pre-analysis plan registered, entry 0000541).
- Egger et al. (EHMNW) data: 8,156 households in the income regressions, village-level randomization of transfer timing with pure control group, endline May 2016 to June 2017; public.
- Separate GiveDirectly stated-preference surveys in Kenya, Liberia, Malawi (past and future recipients, free-form structure); access: aggregate figures only in the paper.

## Methods
Linear regression with group-specific effects re-aggregated with preference shares (Equation 1); IV quadratic dose-response in timing with heteroskedasticity-robust SEs, also SEs clustered by timing preference (14 clusters); Lind-Mehlum U-shape test; seasonal-indicator regressions; Generalized Random Forest to predict preferences from covariates; Fisher exact tests; coding of open-ended reasons by humans and three LLMs; delta-style product calculation of the feedback effect (Appendix D).

## Assumptions (as stated or clearly required)
- Timing assigned at random conditional on preference; small noncompliance handled by IV
- Quadratic form of the timing response (pre-specified, with a fully non-parametric seasonal check)
- Same timing-income relationship for recipients and for token-induced compliers (Appendix D) and stable across token timing
- EHMNW and preferences-study timing curves are comparable despite household versus village randomization and different endline timing
- Stated preferences at elicitation are meaningful given the 55% chance of implementation
- Attrition at endline (7%) is unrelated to assigned structure

## Evaluation design
Two randomized field designs analysed separately and compared; balance and attrition checks in Appendix B; predictive models of preferences with leave-one-out GRF; sensitivity of measurement-date effects through a duration-interaction specification (Table A.9); the paper pre-registered outcomes.

## Key results (with numbers)
- Tranching: 62.6% preferred two tranches, 35.6% one, 1.4% four, 0.4% twelve; 86.4% ranked twelve monthly payments last.
- Timing: 27% preferred some deferral; 83% of those wanted two months or less.
- Tranche count effects on income are not significant (Table 1: 58.3, SE 137.80).
- Timing on income, preferences study (Table 2, col. 1): linear 110.25 (65.53), squared -10.39 (5.72); with baseline income 121.5 (63.47) and -11.94 (5.36). EHMNW: 57.19 (15.45) and -3.75 (1.12).
- Income-maximizing start is 5.3 months with an estimated effect of $1,368, versus $1,173 for preferred timing; equality rejected at p < 0.001.
- Non-parametric seasonal test: p = 0.057 (preferences study) and p = 0.001 (EHMNW); Lind-Mehlum p = 0.047.
- Recent token recipients were 13.6 percentage points (35%) more likely to want some deferral (30% versus 17%, p = 0.009), average 0.37 months more deferral; cash on hand about $6 higher.
- Appendix D: perturbing the USD 35 token timing raises annual income by USD 41, or 5% of the transfer.
- Of recipients, 77% said they would not have wanted a different timing than assigned.
- GRF error rates equal the modal-preference benchmark (0.36 and 0.24).

## Stated limitations
- Tranche-count comparison is uninformative because everyone got one or two lumpy tranches
- Mechanism evidence (planning versus seasonality) is suggestive; effects on deliberation and goal progress not significant
- Single year of timing variation in the preferences study; generalization over time untested
- Preferred-versus-random comparison imprecise
- Pre-analysis plan deviations (second regressor definition, baseline income control, robust rather than clustered SEs)

## Stated future work
- Richer menus of designs, contingent transfers, longer payment streams
- Urban settings with less seasonality
- Transfers timed with critical life decisions
- Preference response to planning aids
- Intra-household differences in preferences

## Claims and support
- Most recipients prefer lumpy transfers | application | Section 3.1, Figure A.3
- About a quarter prefer some deferral | application | Section 3.2
- Preferences are not predictable from covariates | application | Table A.4
- Later (mid-year) receipt raises income 1.5 years later | application (two experiments, quadratic) | Table 2, Figure 2
- Seasonality, not only planning, drives the timing effect | argument | Section 4.3 (EHMNW has no planning variation)
- Giving recipients their preferred timing does not maximize income | application | Section 5, p < 0.001
- A small change in cash on hand shifts willingness to defer | application | Figure 3, Tables A.19, A.20
- The token shift raised annual income by USD 41 | argument (product of two estimates) | Appendix D

## Reader notes
[reader note] The peak (5.3 months) and the test of p < 0.001 against preferred timing rest on the ratio of the two quadratic coefficients; in column 1 the squared term has SE 5.72 on an estimate of -10.39, so a delta-method interval for the peak is poorly justified and a Fieller-type set could be wide or unbounded.
[reader note] The text says the maximizing timing uses Table 2, but 5.3 months matches column 1 coefficients while Appendix D uses column 2 (121.5 and 11.9); the sample differs, and the paper does not state which column gives $1,368 and $1,173.
[reader note] Text reports 13.6 percentage points while the text also gives 30% versus 17%; Figure 3 prints 0.15 beside Prefer any delay. The figures differ in the specification (regression versus raw gap); not reconciled in the text. Table 2 header cites Egger et al. (2021) while the text cites 2022.
[reader note] Only the 90% assigned at random can enter the dose-response, yet Appendix D applies that curve to preferred onset dates; footnote 13 admits that getting the preferred structure may act differently. Product of a mean first stage and mean slope is not the mean of products if deferral response and income slope covary (heterogeneity). The USD 41 has no stated standard error.
[reader note] Preferences study timing is confounded with time between notice and receipt (planning) and with time since receipt at the fixed endline; EHMNW separates these but has village-level randomization and general-equilibrium effects, so cross-study agreement is weak identification evidence. Equality of curves is not rejected (p = 0.33, p = 0.16) but with low power; seasonal indicators are rejected as equal (p < 0.001).
[reader note] Many outcomes (six pre-specified) and several specifications; income significance is borderline (p = 0.09, p = 0.06) and relies on the non-linear form; linear form is insignificant. Clustered SEs with 14 clusters, 2 holding about 80% of data, are rightly avoided; Abadie et al. 2023 supports not clustering.
[reader note] Transfer to survey work: the method is a randomized-timing dose-response with quadratic fit; the survey-relevant lesson is that interview date and exposure duration are confounded in one-wave panels (endline date coefficient 22.74 per month in EHMNW), which matters for seasonal outcomes such as income in household surveys.
