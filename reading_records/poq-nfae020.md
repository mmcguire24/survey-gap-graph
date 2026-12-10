---
paper_id: poq-nfae020
doi: 10.1093/poq/nfae020
title: The Trump Effect? Right-Wing Populism and Distrust in Voting by Mail in Canada
authors: ["Cary Wu", "Andrew Dawson"]
journal: POQ
date: 2024
source_url: https://europepmc.org/article/PMC/11300042
source_version: publisher version (open access via PMC, hybrid)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-6 (images, only captions in text)", "supplementary material (tables A1-A3, figures A1-A3, OLS results)", "table 1 values only partly aligned with row labels because of extraction"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Are populist attitudes, especially among right-leaning Canadians, associated with lower trust in voting by mail, does political media exposure strengthen that association, and is the strengthening weaker in French-speaking Quebec? The authors read this as indirect evidence of cross-border spread of Trump's claims about mail voting fraud.

## Setup and estimand
Outcome: agreement that voting by mail is as trustworthy as voting in person (ordinal). Estimands are odds ratios from ordinal logit for a populism index, ideology, media exposure, and interactions (populism x right ideology, populism x media exposure), plus average marginal effects of populism at levels of media exposure. Associational, cross-sectional; causal reading is only suggested.

## Data
2021 Canadian Election Study campaign-period survey (17 August to 19 September 2021), 20,968 valid respondents, estimation N 10,171 after listwise deletion; 2021 Democracy Checkup Survey (20 May to 7 June 2021), 7,949 participants, estimation N 3,712. Both online via Leger Opinion panel with quotas on region, gender and age; weighted to the 2016 census. Public (ces-eec.ca).

## Methods
Populism index by PCA (five items in CES, two items in DCS); right ideology on a 0-10 scale (CES) or Conservative party identification (DCS, binary); media exposure from self-reported items; ordinal logistic regressions in three models (base, ideology interaction, media interaction); marginal effects plots; separate fits for Quebec and the rest of Canada; OLS as a check in supplement.

## Assumptions (as stated or clearly required)
- Proportional odds and correct specification of the ordinal logit
- Populism PCA score measures one construct (one component explaining 55 percent of variance in CES, 73 percent in DCS)
- Self-reported media exposure is a usable proxy for exposure, despite acknowledged validity problems
- Quebec vs rest of Canada differs mainly in exposure to English-language US media
- No major Canadian party campaigned against mail voting, so right-wing populism proxies Trump cues
- Listwise deletion and census weighting give valid inference for a quota panel

## Evaluation design
Observational regression on two cross-sectional surveys; replication of the same three models across surveys; subgroup comparison Quebec vs rest of Canada; no pre-2020 baseline for the outcome.

## Key results (with numbers)
- CES Model (1): populism index odds ratio 0.697, right ideology 0.804, political news engagement 0.893 (all p 0.000); text reads populism as nearly 30 percent lower odds per standard deviation
- CES Model (2): populism x right ideology 0.965 (p 0.002); populism main effect 0.848
- CES Model (3): populism x news engagement 0.919 (p 0.000)
- DCS Model (1): populism 0.779, Conservative 0.404, news consumption 1.208
- DCS Model (2): populism x Conservative 0.852 (p 0.078)
- DCS Model (3): populism x news consumption 0.915 (p 0.002); populism main effect 1.071 (p 0.544)
- Quebec coefficient 0.674 (CES Model 1) and 0.631 (DCS Model 1); Alberta 0.813 and 0.739
- Quebec/rest of Canada split: amplification significant outside Quebec, not significant in Quebec (figure 6, not visible in text)

## Stated limitations
- No earlier waves of the trust item, so no pre-Trump comparison
- Evidence is indirect and cross-sectional; no direct measure of exposure to Trump
- Survey measures of media exposure are of questionable validity
- Generalizability beyond the US-Canada pair is unclear

## Stated future work
- Panel data or experiments to test causal effects of ideology and media exposure
- Replication in other countries

## Claims and support
- Populist attitudes lower trust in voting by mail | application | Tables 2 and 3
- Association is stronger among right-leaning respondents | application | CES Model 2 (p 0.002), DCS Model 2 (p 0.078)
- Political media exposure amplifies the populism effect | application | CES Model 3, DCS Model 3
- Amplification is weaker in Quebec because of less US media exposure | application | split-sample figure 6 and table A3
- Results are evidence of a Trump effect diffusing into Canada | argument | conclusion

## Reader notes
- [reader note] H3 is tested by comparing a significant estimate outside Quebec with a nonsignificant one inside Quebec. The difference between significant and nonsignificant is not itself significant (Gelman and Stern 2006); a pooled model with a three-way interaction is needed. Quebec also differs in language, party system and media market, so the language contrast is not a clean natural experiment.
- [reader note] DCS Model 2 interaction has p 0.078, yet the text says Conservative populists are more likely to have lower trust and the conclusion says H1a is supported; this is weak by the authors' own 0.05 and 0.005 thresholds.
- [reader note] The text says Model 3 in the DCS shows that social media use intensifies the effect, but Table 3 labels the interaction as news consumption and the Data section says the main analysis uses news time. The paper is inconsistent on which DCS measure is used.
- [reader note] The DCS outcome is described as coded 1, 2, 4, 5 in one place and 1 to 4 in Table 1 and in the models; the CES model cut points are reported as exponentiated, which is unusual and unlabeled.
- [reader note] Table A3 is cited both for single-item populism results and for the Quebec split; one reference is likely wrong.
- [reader note] The CES interaction p-value is reported as p < 0.005 in text but 0.002 in the table; the p-values of 0.000 should be p < 0.001.
- [reader note] Listwise deletion drops roughly half of each sample (20,968 to 10,171; 7,949 to 3,712) with no check against missingness; ideology items or income likely drive this. Multiple imputation or weights adjusted for item nonresponse are not examined.
- [reader note] Quota sample from a commercial panel with 'proprietary' weighting; census weights do not give a probability design, and standard errors from weighted ordinal logit with nominal p-values ignore design effects of weighting. Many models and subgroups, no multiplicity control.
- [reader note] Ordinal-logit interaction terms are scale dependent (Ai and Norton 2003; Mood 2010): a significant odds-ratio interaction need not imply a significant interaction in probability, and amplification may partly be a scale artifact. The marginal-effects figures partly address this but cannot be checked here.
- [reader note] The no-pre-2020 baseline means ideology x populism cannot be separated from any prior partisan gap in trust in mail voting, or from the US-wide partisan divide in mail voting that predates and is unrelated to Canadian exposure; the identification relies on absence of a Canadian party cue, which is untested. The Conservative party sample's Quebec and Alberta dummies enter additively only.
