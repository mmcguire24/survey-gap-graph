---
paper_id: jssam-smae042
doi: 10.1093/jssam/smae042
title: "Does Varying the Order of Sexual Orientation Response Categories Change Population Estimates? Findings from a Nationally Representative Study of U.S. Adults"
authors: [Christopher Hansen, Leah M. Christian, Erin Fordyce, Bryn David]
journal: JSSAM
date: 2025 (vol 13, issue 1, pp. 3-17; Research Note); advance access 2024-11-21
source_url: https://norc.org/content/dam/norc-org/pdf2025/varying-order-sogi-categories-hansen%20et%20al.pdf
source_version: appears to be the published version (journal pagination); not confirmed
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-11-30
record_version: 1
gaps_in_reading: [Figure 1, Appendices A and B (strata/PSU details) not in the text]
---

## Research question
1. Does the order of sexual orientation response categories change population estimates? 2. Does it change item nonresponse (skips, refusals, don't know)? 3. Are order differences related to demographics or mode? Current best practice lists "lesbian or gay" first, against the general convention of ordering nominal categories by prevalence.

## Setup and estimand
- Weighted category proportions by arm and their differences; overall association between arm and response distribution; odds of each non-straight category vs straight by demographics and arm (estimands inferred, not labelled by the authors).

## Data
- AmeriSpeak Panel Omnibus (NORC), probability-based U.S. household panel (area-probability and address-based recruitment; about 97% household coverage cited). U.S. adults 18+.
- Field period 2022-10-20 to 2022-11-21; English only; 91.5% web, 8.6% phone (weighted).
- Completion rate 17.9%; AAPOR RR3 2.9% (including recruitment and retention).
- n = 2,099 (control 1,031; treatment 1,068); regression sample 2,088.
- Weights calibrated to 2022 CPS benchmarks (sex, age, education, race/ethnicity, region).
- Access: restricted (panel data, not public).

## Methods
- Split-ballot experiment with random assignment (procedure not detailed). Item: "Which of the following best represents how you think of yourself?" Skippable, no open text.
- Control order: lesbian or gay; straight, that is, not lesbian or gay; bisexual; something else; I don't know the answer. Treatment: straight first, then lesbian or gay; the rest unchanged. Not a full prevalence ordering (bisexual would be second); prevalence rationale from NSFG 2011-2013, ages 18-44.
- Chi-square test of independence; per-category tests of proportions (test type unnamed, no multiplicity adjustment).
- Multinomial logistic regression, straight as reference; covariates age (18-34, 35-54, 55+), race/ethnicity, sex, education, mode, arm; skips/refusals excluded (small cells). Nagelkerke R2 = 0.168.
- SPSS 29 Complex Samples; weighted percentages, unweighted counts; alpha .05.

## Assumptions (as stated or clearly required)
- Randomization balanced the arms (asserted, no tests shown).
- Sex used as proxy for gender (small gender-minority cells).
- Order effects follow primacy/recency with satisficing as the mechanism.
- "Don't know" may mean different things for majority and minority respondents.
- Weights make estimates representative of U.S. adults despite a 2.9% response rate.

## Evaluation design
One randomized two-arm experiment in one omnibus wave.

## Key results (with numbers)
Weighted % (unweighted n), control vs treatment, p:
- Lesbian or gay 4.0 (41) vs 3.0 (35), .213
- Straight 86.8 (905) vs 88.2 (948), .274
- Bisexual 4.8 (46) vs 6.3 (61), .110
- Something else 1.4 (14) vs 1.4 (12), .657
- Don't know 2.5 (18) vs 0.9 (8), .005
- Skips/refusals 0.6 (7) vs 0.2 (4), .156
- Pooled: LG 3.5, straight 87.2, bisexual 5.6, something else 1.4, don't know 1.7, skips 0.4.
- Omnibus chi-square(4, n = 2,099) = 13.700, p = .018.
- Regression ORs (95% CI): age 18-34: LG 2.4 (1.2-4.6), bisexual 19.9 (8.9-44.2), something else 9.4 (2.5-35.7), don't know 8.8 (3.3-23.8); age 35-54: bisexual 5.6 (2.2-14.5); male vs female: bisexual 0.5 (0.3-1.0); high school or less vs postgraduate: bisexual 2.8 (1.2-6.5); phone vs web: don't know 3.8 (1.0-15.2); arm (LG first vs straight first): don't know 2.6 (0.9-7.6), p = .067. Race not predictive; arm x demographic interactions not significant (not shown).

## Stated limitations
Modest sample and 2.9% response rate; English only, one omnibus; other dimensions of sexuality not examined; item placement not varied; predates the 2023 OMB recommendation of a free-text option.

## Stated future work
Larger samples, higher response rates, other modes and languages; test bisexual second (full prevalence order); test "straight" with and without "that is, not lesbian or gay"; richer multinomial models; test an open-text category.

## Claims and support
- Current order rests on early-2000s cognitive testing | citation | background
- Reordering may improve data quality by reducing nonresponse | bivariate don't-know difference (p = .005; 18 vs 8 cases); not significant when adjusted (p = .067) | results
- Don't-know responses may reflect fluidity or change | argument from the age association and prior work | discussion
- With LG first, majority respondents may answer don't know because they think the item doesn't apply | argument from qualitative work | discussion
- Treatment-arm nonresponse (1.1%) is below national surveys (2.7-3.4%) | descriptive cross-study comparison | discussion
- Young adults are more likely to choose don't know and minority categories | regression ORs | results
- Order may matter more for younger people | argument; no significant interaction | discussion

## Reader notes
- [reader note] The abstract says no significant relationship between order and response, but the omnibus test is significant (p = .018).
- [reader note] The don't-know decrease is described as significant in the abstract but is not significant after adjustment.
- [reader note] Section 5 describes a lower don't-know share in the LG-first arm; Table 2 shows the opposite (2.5% vs 0.9%).
- [reader note] Chi-square df = 4 implies five categories, but six are tabulated; whether the test is weighted is not stated.
- [reader note] Some reported differences do not match rounded percentages; the 1.1% nonresponse figure is the treatment arm only (control 3.1%).
- [reader note] Balance claimed without tests; mode-specific order effects predicted but no arm x mode test reported.
