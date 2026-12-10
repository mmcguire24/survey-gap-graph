---
paper_id: poq-nfae053
doi: 10.1093/poq/nfae053
title: Affective Polarization towards Parties and Leaders, and Electoral Participation in 13 Parliamentary Democracies, 1980–2019
authors: ["Frederico Ferreira da Silva", "Diego Garzia"]
journal: POQ
date: 2024-Winter
source_url: https://europepmc.org/article/PMC/11957244
source_version: publisher version (publishedVersion, PMC, hybrid open access)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1 to 3 not in the text file, so no coefficient or marginal-effect values could be read", "Supplementary Material (tables A1 to A6, figures A1 to A6) not available", "Main text contains no printed coefficients, standard errors or sample sizes"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do polarized feelings toward parties (PAP) and toward party leaders (LAP) both go with higher turnout in parliamentary democracies, and has the leader component become more important over time, as Ahn and Mutz found for US presidential elections?

## Setup and estimand
Individual-level association between two affective polarization scores and self-reported post-election turnout, pooled over elections, plus the change of that association with election year. Estimand: average marginal effects of a one-unit change in PAP and LAP, with no explicit causal claim.

## Data
Post-election national election studies from 13 Western democracies (Austria, Canada, Denmark, Finland, Germany, Greece, Ireland, the Netherlands, Norway, Portugal, Sweden, Switzerland, United Kingdom); 87 elections, 1980 to 2019; individual survey respondents. Turnout is self-reported; validated turnout used only for Norway, Sweden and the United Kingdom. Election studies are public; the list of elections is in the supplement. Respondent counts not printed in the text.

## Methods
PAP follows Wagner (2021): the party with the top 0-10 like-dislike score is the in-party; the score is the vote-share-weighted mean distance of the other parties from it (range 0 to 10). LAP uses leader like-dislike items identically. Pooled logistic regression with country fixed effects, controls for age, gender, education, political interest, strength of partisanship and election year; second model interacts PAP and LAP with year; robustness with half-decade dummies, per-country models, VIF, PAP and LAP entered separately, extra left-right controls, a six-country long-series subsample, and validated turnout models.

## Assumptions (as stated or clearly required)
- Like-dislike scores are comparable across parties, leaders, countries and decades
- Self-reported turnout is close enough to true turnout (checked only for three countries)
- Logistic model with linear year interaction and country fixed effects is adequate
- Observations independent across respondents within elections
- Controls available in all studies are sufficient; no causal identification is claimed

## Evaluation design
Observational comparison of marginal effects across specifications and subsamples; no simulation or formal test of equality of PAP and LAP trends.

## Key results (with numbers)
- 87 elections in 13 countries, 1980 to 2019
- Pooled model: both PAP and LAP significantly associated with turnout, with comparable effects (values only in Figure 1, not in text)
- Interaction model: PAP by year not significant; LAP by year positive and significant
- In recent elections the LAP marginal effect is comparable to, if not greater than, that of PAP
- When PAP is entered alone, it does increase significantly over time, but its interaction stays substantially smaller than that of LAP
- Validated turnout in Norway, Sweden and the United Kingdom confirms the pooled finding; LAP rises over time in Sweden and the United Kingdom (PAP also rises in the United Kingdom); in the latest Swedish elections only LAP is significant

## Stated limitations
- Further controls cannot be added because of limited availability across countries and time
- Left-right and perceived polarization controls dropped from main models because they would shrink the sample
- Validated turnout available only for three countries

## Stated future work
Future work should include leader evaluations when measuring effects of affective polarization on turnout and study personalization and polarization jointly in comparative and longitudinal perspective.

## Claims and support
- PAP and LAP are both positively associated with turnout in parliamentary democracies | application | Figure 1, Supplementary table A2
- Only LAP has become more strongly related to turnout over 1980 to 2019 | application | Figure 2, interaction model
- LAP effect is now comparable to or greater than PAP effect | application | Figure 2 (no formal test of the difference)
- Results robust to alternative specifications | application | Figure 3, Supplementary tables A3 to A6
- Results robust to validated turnout | application | Supplementary figure A6, three countries only
- Leader-based polarization reflects personalization of politics | argument | theory section, not tested

## Reader notes
- [reader note] The headline contrast (PAP by year not significant, LAP by year significant) compares significance levels; it is not a test that the two slopes differ (Gelman and Stern 2006). A Wald test of equal interaction coefficients is needed, and the paper itself reports that PAP also rises over time when entered alone.
- [reader note] Respondents are nested in 87 elections and 13 countries, but the text gives no clustering of standard errors; with election-level shocks to turnout and polarization, respondent-level standard errors are likely too small for the year interaction, which varies only at the election level.
- [reader note] Year interactions, half-decade dummies, per-country models and many subsample checks make a large family of tests with no multiplicity control; the reading rests on visual agreement of marginal effects.
- [reader note] Wagner's measure uses vote-share-weighted distances from the most-liked party, so it depends on the number and size of parties and on leader sets that change across elections; trends in LAP and PAP may partly reflect party-system and item changes (cross-time invariance is assumed, not tested).
- [reader note] Like-dislike scores are treated as cardinal; leaders are rated by fewer respondents (missing leader items are not discussed), which can differ from PAP in sample composition.
- [reader note] Self-reported turnout overreporting that correlates with expressive polarized attitudes biases the effect upward; the validated check covers three countries only, so a bounds or sensitivity analysis for the other ten is feasible with published overreporting rates.
- [reader note] Association only: polarization, turnout and leader popularity may share causes (political interest, mobilization), and reverse causation is possible in post-election surveys, where evaluations are measured after the vote.
