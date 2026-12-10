---
paper_id: poq-nfae025
doi: 10.1093/poq/nfae025
title: Distrusting the Process: Electoral Trust, Operational Ideology, and Nonvoting Political Participation in the 2020 American Electorate
authors: ["Erin B. Fitz", "Kyle L. Saunders"]
journal: POQ
date: 2024
source_url: https://www.psyarxiv.org/files/osf/74p82_v1/4/Distrusting%20the%20Process%20V3.pdf
source_version: author submitted manuscript (PsyArXiv preprint, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-3 (tweet, predicted-effect plots) not in text", "Supplementary Material SM1-SM6 (robustness checks, wording, binned-Issues models) not available", "Table 1 columns are flattened by extraction; item-to-column assignment of loadings inferred from layout"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Is pre-election trust in elections associated with non-voting political participation (NVP) in 2020, is more liberal issue ideology associated with more NVP, and does ideology moderate the trust-NVP link?

## Setup and estimand
Outcome: additive count of 12 binary self-reported participation activities (post-election wave). Predictors: Electoral Trust (mean of two pre-election items), Issues (mean of seven issue self-placements, recoded so low = liberal), and their interaction. Estimand: Poisson regression association (coefficients and predicted counts), not a causal effect. Three hypotheses: H1 liberal issues, more NVP; H2 less trust, more NVP; H3 the negative trust-NVP slope is steepest among conservatives.

## Data
2020 ANES Time Series Study, pre-election N = 8,280 (August 18 to November 3, 2020) and post-election re-interviews N = 7,449 (November 8, 2020 to January 4, 2021); mixed mode (online, video, phone); re-interviews of 2016 respondents plus a fresh cross-sectional sample. Public use. Regression N = 6794 after listwise deletion.

## Methods
Poisson regression of the NVP count with survey weights for the full sample, controls (recruited, finances, party ID strength, ideological strength, efficacy, interest, anger, sex, education, religiosity, race, ethnicity, income, age, trust in government, trust in people). All variables rescaled to 0-1. Scale checks by Cronbach's alpha and factor analysis. Interaction interpreted via predicted marginal counts, with Issues binned into thirds for Figure 3. Robustness checks reported only in the supplement.

## Assumptions (as stated or clearly required)
- Conditional mean of NVP is log-linear in the covariates, including a single linear interaction term
- The 12 activities form a unidimensional scale and the two trust items one construct
- Self-reports of participation and attitudes are accurate
- Unit and item nonresponse are handled by the supplied weights and listwise deletion
- Pre-election trust is treated as preceding the participation it is said to affect
- Ordinal 5- and 7-point items treated as interval scales

## Evaluation design
Single cross-section regression on one election cycle; hypotheses tested by coefficient signs and p-values and by predicted counts across tertiles. No simulation, no multiplicity adjustment, no out-of-sample check.

## Key results (with numbers)
- NVP mean M = 2.14, SD = 2.31; roughly 70% report at least one activity
- Alpha 0.77 (NVP), 0.74 (Electoral Trust), 0.89 (Issues); alpha 0.60 when all trust measures are combined
- Model 1: Issues -0.36 (SE 0.07), Electoral Trust -0.21 (SE 0.08, p = 0.013), Trust in People 0.29 (0.07), Interest 0.92 (0.05), Recruited 0.62 (0.04)
- Model 2: Electoral Trust x Issues -0.80 (SE 0.24, p = 0.002); main effects Issues 0.03 (0.15) and Electoral Trust 0.12 (0.11)
- Predicted NVP count by trust: 2.21 (low), 1.98 (moderate), 1.78 (high); by Issues: 2.29 (liberal), 1.91 (moderate), 1.59 (conservative)
- Predicted count over observed trust: 2.21 to 2.19 for liberals, 2.20 to 1.71 for moderates, 2.18 to 1.34 for conservatives
- Response rates: pre-election 77.9% for 2016 re-interviews and 40.9% for the cross-sectional sample; post-election 90%

## Stated limitations
- Causality cannot be assessed with these data
- Measurement error cannot be ruled out
- Generalizability to other election cycles cannot be assessed

## Stated future work
- Test robustness over time and election cycles
- Study a feedback loop between NVP and electoral trust
- Check whether electoral trust proxies for trust in party or party leaders
- Examine whether some people use NVP to mobilize outside institutions they distrust

## Claims and support
More liberal issues associated with more NVP (H1) | application | Table 2 Model 1
Less electoral trust associated with more NVP (H2) | application | Table 2 Model 1
Negative trust-NVP relation strongest among conservatives (H3) | application | Table 2 Model 2, Figure 3
NVP is a unidimensional scale | application | Table 1, alpha 0.77
Results robust to alternative NVP, Issues and trust measures | none | supplement SM1, SM2, SM6, not shown
Sowing distrust may be a useful political tool | argument | Discussion

## Reader notes
[reader note] The abstract and Data section give N = 8,280, but Table 2 uses N = 6794; the lost cases (about 18%, my computation) are not explained beyond the 7,449 post-election re-interviews, and listwise deletion with a 40.9% cross-sectional response rate raises selection concerns that weights may not fix.
[reader note] Outcome is measured post-election (activities over the campaign or last 12 months) while trust is pre-election; trust may follow participation, and the conclusion 'greater trust decreased NVP' is causal wording for a cross-sectional association.
[reader note] The NVP count (mean 2.14, SD 2.31) is overdispersed relative to Poisson and bounded at 12; the paper reports no robust (sandwich) standard errors, no design-based variance with strata and PSUs, and no negative binomial or quasi-Poisson comparison. Weighted Poisson pseudo-likelihood is consistent for the mean, but the SEs need design-based treatment.
[reader note] Interaction sign depends on Issues being coded low = liberal; in Model 2 the trust main effect 0.12 is the slope at the liberal end only. Predicted values in Figure 3 use tertile bins, a different specification from Model 2, so the picture is not what the continuous model implies. A marginal-effects table with CIs is missing.
[reader note] Count of 12 activities mixes rare (0.03) and common (0.40) items equally weighted; alpha for binary items with differing prevalence is a weak unidimensionality test (see tetrachoric or IRT alternatives). Recoding 'haven't thought much' to the midpoint 4 in Issues is an MNAR-prone single imputation.
[reader note] Three hypotheses and many supplementary models with no multiplicity control; the Model 1 trust coefficient (p = 0.013) is modest. Trust in Government and Trust in People are controlled, but partisanship winner effects (2016 vs 2020 in-party) are not modelled, so trust may proxy for anticipated winning.
[reader note] Table 1 and the loadings show trust items load 0.82 and 0.74 but the text's trust alpha 0.74 uses only two items, where alpha is sensitive to item count; correlations between Issues and party ID (0.72) and symbolic ideology (0.75) imply collinearity not addressed.
