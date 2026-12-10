---
paper_id: poq-nfad062
doi: 10.1093/poq/nfad062
title: Trump Support Explains COVID-19 Health Behaviors in the United States
authors: ["Shana Kushner Gadarian", "Sara Wallace Goodman", "Thomas B. Pepinsky"]
journal: POQ
date: 2024-Spring
source_url: https://escholarship.org/content/qt3g57b1tj/qt3g57b1tj.pdf?t=sgrnvc
source_version: submitted/accepted version from institutional repository (eScholarship); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (sections A-H, tables S1-S8, figures S1-S17) not in the text file: sampling details, response rates, attrition checks, robustness analyses, full control coefficients", "Figures 1 and 2 are only axis labels in the extracted text", "Table 1 is flattened text; the mask column has no Wave 2 entries, so alignment of columns was inferred"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Are partisan gaps in COVID-19 health behaviors in the US really about support for or opposition to President Trump, rather than party identification or ideology, and how did those gaps evolve over the first pandemic year?

## Setup and estimand
Association (explicitly not causal) between Wave 1 party ID, ideology and intended 2020 vote (Trump, Democratic candidate, other/abstain) and nine self-reported binary health behaviors across six waves, with wave-specific coefficients.

## Data
Original six-wave YouGov panel, about n = 3,000 respondents, March 2020 to March 2021, described as a representative sample; nine binary behavior indicators per wave (hand washing to mask wearing); county COVID case and death growth added as covariates. Stacked person-wave N per outcome from 9,653 to 12,897. Field dates, response rates and sampling details are in the supplement. Replication data on Harvard Dataverse (public).

## Methods
Mixed-effects logistic regression per outcome with Wave 1 party ID, ideology and Trump-support indicators each interacted with wave dummies; Wave 1 demographics, state and urbanicity each interacted with wave; time-varying county COVID growth interacted with wave; individual random intercept, normal. Average adjusted predicted probabilities. Supplementary: time-varying predictors, alternative measures (including approval), attrition checks, dynamic panel with individual fixed effects, non-nested model selection, double-selection lasso.

## Assumptions (as stated or clearly required)
- Wave 1 measures of party, ideology and Trump support are fixed predictors; no causal ordering among them is claimed
- Random individual intercept is normal and independent of covariates
- Self-reported behaviors are accurate
- Logit mean function with wave-specific coefficients is adequate
- Attrition and panel selection do not drive results (checked in supplement)
- Others/Abstain category (third party, nonpartisans, nonrespondents) is a meaningful comparison group

## Evaluation design
Descriptive plots of unadjusted proportions by Trump/Biden/Other (figure 1), regression table (table 1), adjusted predicted probabilities (figure 2); robustness checks reported only in supplementary material.

## Key results (with numbers)
- Table 1 reports logistic coefficients (SE) with p-values; for wearing a mask the Wave 1 Biden coefficient is 3.76 (0.59), p 0.00, and the Trump coefficient is 1.32 (0.56), p 0.02
- Wash hands Wave 1: Biden 1.57 (0.37), Trump 0.31 (0.38), p 0.41
- Changed travel plans Wave 1 Trump coefficient is -0.72 (0.34), p 0.03
- Avoided gatherings: Trump x Wave 4 is 1.93 (0.43) and Biden x Wave 4 is 1.89 (0.43)
- Self-quarantine: Trump x Wave 6 is 1.64 (0.41), p 0.00
- Stacked N ranges from 9,653 (wear mask) to 12,897 (sought info)
- Authors state that once Trump support and ideology are controlled, Democrats and nonpartisans are no more likely than Republicans to report any behavior (supplement table S5, figure S2); numbers not in main text
- Ideology: liberals more likely than conservatives to report washing hands, avoiding gatherings, seeking information and self-quarantining (supplement)

## Stated limitations
- No causal interpretation possible; causal ordering among partisanship, ideology and Trump support is unknown, and controlling for any of them risks posttreatment bias
- Trump support is equivalent to Biden opposition; the data cannot rule out that Biden supporters drive the gap

## Stated future work
- Experimental tests of whether endorsements by Trump beat partisan endorsements
- Other domains (election trust, childhood vaccination) and comparative cases (Brazil, Philippines, Taiwan, South Korea)

## Claims and support
- Partisan gaps in health behavior grew rapidly early in the pandemic | application | figure 1, table 1
- Partisan differences are explained almost entirely by Trump support, not ideology or party identity | application | table 1, supplement table S5 and figure S2
- Ideology explains some additional variation but much less than Trump support | application | supplement table S5, figure S4
- Results are robust to alternative measures, attrition, individual fixed effects, model selection, double-selection | citation | supplement sections D-H
- Trump support is distinct from partisanship | application | joint distribution in supplement table S3
- Future health crises would not necessarily feature the same partisan pattern | argument | discussion

## Reader notes
- [reader note] The title and abstract say Trump support 'explains' behavior, yet the paper disclaims causal interpretation; 'explains' is a statement about conditional association and fit, and the headline claim that partisan differences 'disappear' rests on non-rejection in supplementary tests, which is absence of evidence, not equivalence. An equivalence test (TOST) with stated margins would be needed.
- [reader note] Intended vote and party ID are highly collinear (supplement table S3 reportedly shows strong overlap). Conditional on Trump support, the party coefficients are identified from the minority of Trump-voting Democrats and the like; the loss of significance may reflect reduced precision as much as absence of effect. Reporting variance inflation or joint Wald tests with confidence intervals for the party contrasts is needed.
- [reader note] Table 1 shows many wave-by-group coefficients (nine outcomes, about 10 interaction terms each per group) with no multiplicity control; several p-values near 0.03 to 0.05 (e.g. 0.03, 0.04) would not survive Holm or Benjamini-Hochberg across the family.
- [reader note] Presenting predictors only at Wave 1 and outcomes at later waves does not remove reverse causation or common causes such as prior health risk perception, local information environment and media consumption; Wave 1 was fielded before the 2020 primary concluded, so 'Biden' in Wave 1 means 'the Democratic candidate', which changes meaning over waves.
- [reader note] The Others/Abstain reference category lumps third-party, nonpartisans and nonrespondents; item nonresponse on the predictor is treated as a substantive category (compare prefer-not-to-respond handling). The Trump coefficient for mask wearing in Wave 1 is positive and significant (1.32), which differs from the narrative and is not discussed; the mask outcome has no Wave 2 and a smaller N, and its Biden x Wave 3 coefficient is -2.00, suggesting ceiling effects and wave-specific question changes.
- [reader note] The text says Democrats are no more likely than Republicans in any behavior, but the abstract-level phrase 'explained almost entirely' is not accompanied by a quantitative measure such as a share of the gap explained (for example Oaxaca-style or mediation-type decomposition or change in the party coefficient with confidence interval).
- [reader note] Standard errors: the random intercept handles within-person dependence, but the many-parameter logit with state-by-wave fixed effects and about 3,000 respondents risks incidental-parameter bias and quasi-separation for rare cells; no weights or design adjustments for YouGov's opt-in matched panel are described in the main text, so representativeness is asserted rather than shown. Attrition and weighting are only in the supplement.
- [reader note] Self-reported behaviors are subject to social desirability that plausibly differs by party (mask-wearing overreporting), so measurement error may be differential by the key predictor.
