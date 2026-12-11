---
paper_id: srm-v20i3-unveiling-the-truth-lessons-from
doi: 10.18148/srm/2026.v20i3.8546
title: Unveiling the Truth: Lessons from a Failed List Experiment on Experiences of Wartime Sexual Violence in Kosovo
authors: ["Julie Litchfield", "Elodie Douarin"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8546/7985
source_version: publisher version (Survey Research Methods, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplementary Information (Tables A1, model 3 controls, Figures A1 and A2) not in text file", "Figures 1 to 3 are axis labels only; plotted values not visible", "Table 1 column layout garbled in extraction (model 2 and 3 interaction cells inferred by position)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does a list experiment detect wartime sexual violence (WSV) in Kosovo beyond what a direct question reports, and why did it return a negative estimate?

## Setup and estimand
Respondents were randomised to a short list of 4 war-hardship items or a long list adding a sexual violence item (household-level wording: you or someone in your household). Estimand: prevalence of WSV in the household as the long-minus-short difference in mean counts; compared with a direct yes/no question asked to everyone at the end of the interview. Sensitive questions were meant to be self-completed on a tablet.

## Data
Own face-to-face survey, November 2023, Kosovo, 1574 respondents (1573 valid): main sample 1069 (random walk in PSUs, quota-like matching to 2014 census age, gender, rural/urban, in war-damaged municipalities) plus supplementary sample 505 rural women aged over 40; thirty interviewers. 765 treated. Units: item counts 0 to 5, direct response yes/no/prefer not to say. Access: not stated as public (survey data from the authors, restricted/unknown).

## Methods
Difference in means and the kict Stata package (Tsai 2019) for list-experiment regression; balance tests of randomisation; test for design effects; linear probability model of interviewer-assisted completion with interviewer and municipality fixed effects; OLS and Poisson regressions of count on treatment, mode and interaction; focus group with enumerators.

## Assumptions (as stated or clearly required)
- Random assignment of long list
- Truthful responses (stated as untestable)
- No design effect: adding the sensitive item does not change counts of other items
- Self-completion for privacy as planned (violated)
- Interviewer assistance independent of the potential responses (not assumed, shown questionable)

## Evaluation design
Randomised two-arm list experiment with a direct-question benchmark; ex-post diagnostics of consistency between direct and indirect answers, design-effect test, and observational analysis of response mode.

## Key results (with numbers)
- Direct question: 35 yes (2%) and 25 prefer not to say (2%) out of 1573 valid responses.
- Mean item count: short list 2.31, long list 2.25 (unweighted); weighted 2.16 and 2.14. Differences not significant by t-test.
- kict estimates negative and insignificant for full, representative, men and women samples; positive but insignificant for the supplementary sample.
- Among 765 treated, direct yes respondents had mean count 3 versus 2.30 for direct no.
- Only 51% of responses self-completed, 43% interviewer-completed, 6% family assisted. Eleven of thirty enumerators completed over 75% themselves, seven completed 95% or more.
- Table 1 model 1: treatment -0.055 (se 0.059), interviewer mode 0.180 (se 0.059), R2 0.006; model 3 mode 0.175 (se 0.082), R2 0.503; Poisson mode 0.103 (se 0.04).
- Self-completed interviews lasted 17.9 min versus 16.6 min.

## Stated limitations
- Sample too small for sub-analysis of the broken interview protocol
- Cannot identify why respondents were selected into interviewer-assisted mode
- Truthfulness untestable; design-effect test over-rejects in small samples
- Pilot did not reveal the mode issue; 2014 census weights dated; supplementary sample too small for design-effect test
- Selection into mode may depend on unmeasured victimisation or trauma

## Stated future work
- Train enumerators on self-completion mechanics and consistency
- Larger and more exhaustive piloting
- Alternative private completion (envelope, response card)
- Incentives for enumerators and respondents; larger samples

## Claims and support
List experiment failed to detect WSV (negative insignificant estimate) | application | Sect. 3.1
Randomisation of list length held | application | balance tests, Sect. 3.2
No design effect | application | kict test, Sect. 3.2
Interviewer-assisted completion raises item counts | application | Table 1
Interviewer fixed effects drive mode choice more than respondent traits | application | Sect. 3.5, Table A1 (not seen)
Possible fleeing behaviour or recognition-seeking explain pattern | argument | Sect. 4
Direct-question prevalence consistent with earlier 3 to 4% estimates | citation | Sect. 3.1

## Reader notes
[reader note] The headline difference of -0.055 has se 0.059, so the estimate is statistically compatible with a small positive prevalence; with a direct-question rate near 2%, the list design has very little power, so calling it failed and invoking fleeing is not separable from sampling noise.
[reader note] Sample counts disagree: 1574 respondents in the text, 1573 valid; main plus supplementary equals 1574 while women in the representative sample 518 and supplementary 505 are reported as valid responses.
[reader note] Text says the interaction is insignificant and the mode coefficient mostly unchanged; Table 1 shows 0.180 moving to 0.238 in model 2, and the claim that the effect is carried by the short list rests on an insignificant interaction.
[reader note] R2 of 0.503 for item count in model 3 versus 0.006 and 0.007 without fixed effects suggests the interviewer fixed effects absorb a large share of the count variance, i.e. interviewer effects on the counts themselves, which is not distinguishable from a mode effect when mode is mostly an interviewer trait.
[reader note] Standard errors are robust but not clustered at the interviewer (30 clusters) or PSU level; with interviewers working in pairs inside PSUs, clustering is likely needed (Biemer and Trewin 1997 on interviewer variance).
[reader note] If treatment was randomised before mode was set (enumerators say the mode decision preceded the question), the within-mode difference remains a valid contrast; the paper pools modes and does not report the within-mode list estimates with se, which would be the natural diagnostic.
[reader note] The household-level wording means the direct and list estimands are household victimisation, not personal; comparison with the 3 to 4% person-level benchmark is not like for like.
[reader note] The mean count of 3 versus 2.30 among direct yes/no is conditioned on a post-treatment-neutral variable but yes respondents are few; no test statistic or n is given. Combined estimators of Aronow et al. 2015 would use the direct answers formally.
