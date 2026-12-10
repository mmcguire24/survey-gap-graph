---
paper_id: poq-nfae019
doi: 10.1093/poq/nfae019
title: The Electoral Misinformation Nexus: How News Consumption, Platform Use, and Trust in News Influence Belief in Electoral Misinformation
authors: ["Camila Mont'Alverne", "Amy Ross Arguedas", "Sayan Banerjee", "Benjamin Toff", "Richard Fletcher", "Rasmus Kleis Nielsen"]
journal: POQ
date: 2024
source_url: https://europepmc.org/article/PMC/11300038
source_version: publisher version (open access via PMC)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Material (sections A-G, tables 15, 17, 18: questionnaire, attrition tests, full model output)", "Figures 1-4 (distributions and predicted-value plots) not in text", "Table 3 and 4 cell layout flattened by extraction; model-to-column assignment of some coefficients inferred"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Do different kinds of online news use (legacy versus digital-born outlets), use of digital platforms, and trust in news relate to belief in false claims about the voting system during the 2022 Brazilian presidential election, and does belief in such claims in turn lower trust in news?

## Setup and estimand
Outcome: count of false electoral claims rated somewhat or completely accurate per respondent and wave. Predictors: tracked frequency of views of 22 news brands (legacy vs digital-born) and of platforms, plus self-reported use of platforms for news; trust in news. Estimands are wave-specific interaction coefficients (news use by wave, and news use by trust by wave) from multilevel growth-curve models, read as acquisition (wave 1 to 2) and retention (waves 2 to 4) of beliefs. Five hypotheses H1a/H1b, H2, H3, H4, H5.

## Data
Netquest online panel in Brazil, initial sample 2,200 participants, 1,321 at wave 4; 14 weeks of mobile and desktop browsing and app tracking totalling 42 million clicks; four survey waves between Aug. 2022 and Dec. 2022. Quotas on age, gender, region and social class, no weights. Model N: 6,920 person-waves, 2,176 panelists. Replication data stated to be on OSF (access level: public per the paper's data availability note, not checked).

## Methods
Multilevel growth-curve (random-effects) regressions with wave as a factor interacted with news use, controls for Lula support, political interest, education, gender, age, religion, ethnicity; three-way interactions news use x general trust x wave for H4; a model with legacy-brand trust as the outcome and belief count as predictor for H5. Attrition checked following Frankel and Hillygus (2014). All tests two-tailed.

## Assumptions (as stated or clearly required)
- Observed controls remove confounding of news use and belief (acknowledged as possibly incomplete)
- Missing waves are ignorable given covariates (growth-curve models tolerate unbalanced panels)
- Tracked views of a brand (5 seconds or more) measure exposure
- Count of agreed claims is treated as a continuous outcome comparable across waves
- Legacy versus digital-born classification of brands is correct
- Linear effects of use frequency

## Evaluation design
Observational panel with tracked behaviour and surveys; competing hypotheses for legacy use; model comparison by AIC, BIC and R2; robustness checks with trust in news in general and with individual legacy brands; supplementary models adding Bolsonaro support and other platforms.

## Key results (with numbers)
- Legacy use by wave 2: -0.12 in Model 1 and -0.15 in Models 3 to 5 (SE = 0.04); wave 3: -0.07 (SE = 0.04) in Model 1, -0.09 in later models; wave 4: -0.08 (SE = 0.05), p = 0.10 in Model 1, and -0.11 (SE = 0.05) with p = 0.03 in Model 5.
- Digital-born use by wave: wave 2 0.06 to 0.19, no reported significance; platform terms near zero, e.g. WhatsApp for news wave 2 0.10.
- Trust moderation: legacy x trust x wave 2 is -0.07 (SE = 0.03, p = 0.05), wave 3 0.02 (p = 0.62), wave 4 -0.04 (p = 0.39); digital-born x trust wave 2 -0.18 (SE = 0.10, p = 0.08).
- Belief predicting legacy trust: wave 2 -0.02 (p = 0.25), wave 3 -0.03 (SE = 0.01, p = 0.04), wave 4 -0.02 (p = 0.25); N 6,903.
- Legacy brands were 96 percent of news views, digital-born 4 percent; news was 0.8 percent of 42 million clicks.
- Fixed R2 0.07 in Model 1 and 0.14 in Model 5; total R2 0.74 to 0.76.
- Claim agreement averaged 50.9 percent, 47.3 percent, 36.4 percent and 35.6 percent for the four claims.

## Stated limitations
- No content analysis of clicked links, so exposure to misinformation or debunking is not measured
- Platform tracking cannot separate news from other use
- Possible omitted variables
- Sample not representative, fewer lower socioeconomic respondents

## Stated future work
- Test whether a similar nexus holds in other countries with high platform reliance, falling trust and polarization
- Link news consumption to electoral trust, with trust in news or platforms as mediators

## Claims and support
Legacy news use is associated with fewer false electoral beliefs over time | application | Table 3, Models 1-5
Digital-born news use does not raise belief (H2 rejected) | application | Table 3
Platform use shows no consistent link to belief (H3 not confirmed) | application | Model 5, Model 6, Supp. table 17
Trust in news strengthens the legacy-news association (H4) | application | Table 4, Figures 3-4
Belief in misinformation lowers trust in legacy news (H5) | application | Table 5, significant only at wave 3
No demographic group disproportionately lost to attrition | citation | Supp. sections C and D (not seen)
Results imply news media curb misinformation, with trust a feedback loop | argument | Discussion

## Reader notes
[reader note] The wave 1 scale is 0-2 and later waves 0-4 because two claims were added in wave 2; the wave 1 to 2 'acquisition' slope is therefore partly mechanical, and the claims added later differ in prevalence, so the count is not comparable across waves without item-level or IRT modelling.
[reader note] The data are observational; the interaction with wave identifies differential change under selective exposure, with no randomization. Reverse causation (people who already reject fraud claims choose legacy outlets), and the wave 1 level not being interacted with, mean the causal wording 'curb', 'influence' and 'effects' in title and discussion exceeds the design. An alternative is a lagged or fixed-effects specification, or an E-value sensitivity analysis.
[reader note] Legacy brands include Jovem Pan, Record TV and Gazeta do Povo, outlets often seen as aligned with the incumbent; pooling 16 heterogeneous brands into one frequency masks this. Digital-born use is 4 percent of views, so the null has little power; no power or equivalence analysis is given.
[reader note] Many coefficients (three waves, several predictors, six to eight models, all platforms) are tested with no multiplicity control; several results rest on p between 0.03 and 0.05 (legacy wave 4 in Model 5 p = 0.03; Model 7 wave 2 p = 0.05; H5 significant only at wave 3 with p = 0.04). H4 and H5 are claimed as supported although two of three wave-specific interactions are non-significant.
[reader note] Table 4 wave 2 reports -0.07 with SE = 0.03 and p = 0.05; the ratio is about 2.3, which implies p near 0.02 unless rounding is large; the reported values should be checked against the unrounded output.
[reader note] Attrition: 2,200 to 1,321 respondents is a large loss. Mixed models are valid under MAR given covariates in the model, but the claim that no demographic group was affected is only about demographics; dropout related to wave-specific belief or news use is untested. Netquest quotas without weights give no population inference.
[reader note] The count outcome (0-4, strongly skewed) is modelled as Gaussian; an ordinal or binomial multilevel model, or IRT, would be more appropriate. Tracking data cover only devices installed; shared devices and measurement error in exposure bias coefficients toward zero.
[reader note] Table 3 and Table 4 report AIC/BIC that disagree in direction (Model 4 has lowest AIC among 1-5 but a higher BIC than Models 1-3), and Model 6 has 2166 panelists with a different N, so model comparisons across Model 6 are on a different sample.
