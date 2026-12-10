---
paper_id: poq-nfad006
doi: 10.1093/poq/nfad006
title: Public Opinion and Cyberterrorism
authors: ["Ryan Shandler", "Nadiya Kostyuk", "Harry Oppenheimer"]
journal: POQ
date: 2023-Spring
source_url: https://ora.ox.ac.uk/objects/uuid:a1e67349-3149-4c72-96e1-b892a524260e/files/rgx41mj63d
source_version: author submitted version, institutional repository, CC BY; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Figures 1-4 (only captions in text)", "Supplementary Material sections 1-5 (codebook, balance checks, marginal means by country, interactions, conjoint assumption checks)", "pre-analysis plan on OSF", "extracted table minus signs appear as /C0 glyphs"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Which features of a cyber incident lead the public to call it cyberterrorism, and are these features the same in the United States, the United Kingdom and Israel?

## Setup and estimand
Respondents see randomly generated incident vignettes with one value from each of five attributes (agent, method, motivation, outcome, target) and answer whether they would classify it as cyberterrorism (binary). Estimand: average marginal component effect (AMCE) of each attribute value versus a baseline value on the probability of the label, pooled and by country; subgroup differences via conditional marginal means.

## Data
Original conjoint experiment fielded on 26 August 2020; 3,242 recruited (United States N = 1,077; United Kingdom N = 1,042; Israel N = 1,123); 3,036 retained after dropping incomplete cases and reCAPTCHA failures; paper reports 21,238 rated scenarios, seven per respondent. Sources: Amazon Mechanical Turk (US), Prolific (UK), Midgam (Israel); opt-in nonprobability. Replication data on Harvard Dataverse (public).

## Methods
Fully randomized five-attribute conjoint (26 attribute values in total, 3,220 unique scenarios after excluding database targets combined with explosions); AMCE by regression with standard errors clustered by respondent (R packages cregg and cjoint); marginal-means differences across countries following Leeper, Hobolt and Tilley; preregistered design and hypotheses; reCAPTCHA screening and a 96 percent approval-rating requirement; speeders not removed.

## Assumptions (as stated or clearly required)
- Random assignment of attribute values (two exclusion constraints)
- No carryover between the seven ratings by one respondent (checked in supplement per authors)
- Binary label has the same meaning to respondents across countries and languages
- Panels are informative about national publics
- Respondents are attentive real people (reCAPTCHA only)

## Evaluation design
Preregistered hypothesis tests on AMCEs, pooled and per country; between-country comparison by marginal-means differences; no formal power analysis, multiplicity correction or robustness to attention filters reported in the main text.

## Key results (with numbers)
- Individual hacker lowers the cyberterrorism label by 7.3 percentage points (SE = 1.2); unaffiliated hackers by 4.1 (SE = 1.1); unknown actor by 8.7 (SE = 1.1) versus foreign country.
- Describing the method as 'an attack' rather than 'cyberattack' lowers the label by 12.7 points (SE = 1.0); USB and phishing differ little from baseline (0.013 each, SE 0.009).
- Motivation: change government policy 4.2 (SE = 0.9), overthrow 6.7 (SE = 0.8), unknown motivation lowers it by 3.1 (SE = 0.9) versus revenge.
- Outcome: minor explosion 3.5, major explosion 5.4, theft and release of sensitive data 9.0 (SE = 0.9), millions of dollars stolen 0.031.
- Shopping mall target lowers the label by 9.6 points (SE = 0.9) versus a military facility.
- US versus Israel: only 4 of 26 attribute values differ at the 5 percent level. Individual hacker: US 0.034, UK 0.070, Israel 0.117 (all negative) (p < .001 for US vs UK and vs Israel). Shopping mall: US 0.052, UK 0.103, Israel 0.130 (all negative).
- Pooled table A1: major explosion 0.054 (SE 0.013), sensitive data 0.090 (SE 0.009).

## Stated limitations
- Sample is Western, democratic and technologically advanced countries, so generalization is limited
- Vignettes mimic real-world reports and may not depict objective facts; source credibility not varied
- Public beliefs may reflect lack of paradigmatic examples of attacks on civilian targets

## Stated future work
- Effect of source trustworthiness on ascription of cyberterrorism
- Wider scope conditions beyond the three democracies

## Claims and support
Public refrains from labeling attacks by unknown actors or hacker collectives as cyberterrorism | application | Figure 2, Table A1
Data theft and release is classified as terrorism more than explosions | application | Table A1 (no direct contrast test reported)
Public views are uniform across three countries | application | Figures 3-4, Tables B1-B3
Uniform public view challenges the elite-cue tenet of public opinion and IR | argument | Discussion
Public consensus may constrain policy elites | argument | Discussion
Effects are causal effects of attributes | argument | randomization of attributes, supplementary section 5 not seen

## Reader notes
- [reader note] The paper reports 3,036 respondents seven ratings each and N = 21,238 observations, but 3,036 times 7 is 21,252, and the country counts 7,084, 7,070 and 7,098 sum to 21,252, not the headline total (derived by reader). The text and the figure captions disagree, a reporting problem.
- [reader note] Country subsample sizes in the figure captions (1,012, 1,010, 1,014 respondents) differ from the recruited counts and are not reconciled with the 3,036 retained, apart from the sum.
- [reader note] Country is perfectly confounded with platform and vendor (MTurk, Prolific, Midgam), and with language and translation, so 'uniformity across countries' is also uniformity across opt-in panels; differences or similarities cannot be attributed to national publics. No weighting or population benchmarks are reported.
- [reader note] Only reCAPTCHA is used against bots and inattentive respondents on MTurk; speeders are kept. Low-quality respondents compress AMCEs toward zero and inflate apparent cross-country similarity; sensitivity analysis is absent in the main text.
- [reader note] 'Uniform' is argued from non-rejection (4 of 26 significant) with samples near 1,000 per country; this is absence of evidence, not equivalence. An equivalence test (TOST) or an omnibus interaction F test (Egami and Imai style; Leeper et al. note that marginal-means differences depend on the reference) would be needed. Differences by country also exist in magnitude, for example the UK explosion and motivation effects are about double the US ones (e.g. 0.099 versus 0.015 for major explosion).
- [reader note] Many tests (21 AMCEs pooled, 21 per country, plus pairwise country differences) with no multiplicity correction; p values reported to 'p < .005' vs 'p < .001' are not adjusted.
- [reader note] The headline that data theft is classified more than explosions is not tested directly: 0.090 versus 0.054 are estimates from the same respondents; a Wald test of the difference using the clustered covariance is required. The abstract's claim also overlooks that the two explosion levels have large SEs (0.013).
- [reader note] The preregistered hypothesis that the digital method would not matter is in effect an equivalence claim, yet the virus effect (0.028, p = .002) is significant; the 'attack' versus 'cyberattack' baseline contrast is large, so the baseline choice drives the message (marginal means would show this).
- [reader note] The hypotheses about the US individual hacker and the Jihadi group in Israel are not borne out in the tables: Jihadi effect is -0.009 in the US and 0.040 in Israel, 0.047 in UK, with no Israel-specific excess; the stated confirmation of the US hypothesis is in the opposite direction from the expectation (US respondents less, not more, likely to label individual hackers).
- [reader note] Binary yes/no outcome described as 'ratings-based'; the AMCE is a linear probability model contrast, and the claim that the unattributed actor shows reduced labeling interacts with the baseline 'foreign country'. Table 1 lists the baseline method as 'A cyberattack has taken place', text uses the same, consistent. Text says 26 attribute values, 3,220 scenarios, which matches 7 x 5 x 4 x 5 x 5 minus 280 excluded combinations (derived by reader).
- [reader note] Clustered SEs by respondent are appropriate (Hainmueller, Hopkins and Yamamoto 2014), but no profile-order or carryover test is shown; the claim of a challenge to the elite-cue theory is not identified by this design since elite cues are not manipulated.
