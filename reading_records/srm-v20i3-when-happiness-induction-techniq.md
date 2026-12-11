---
paper_id: srm-v20i3-when-happiness-induction-techniq
doi: 10.18148/srm/2026.v20i3.8503
title: When Happiness Induction Techniques Make Respondents Unhappy: Failing to Induce Happiness During the Russo-Ukrainian War
authors: ["Sebastian Jungkunz", "Sabrina Jasmin Mayer"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8503/7999
source_version: publisher version (Survey Research Methods, CC BY)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary information (parts A-E, Tables A2, A3, E1, E3, wordings, preregistrations, flow diagrams) not in text file", "Figure 2 word cloud/network only as token list; Figure 1 read as quoted text", "reference list removed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do three standard happiness-induction techniques (recall of a happy situation, a happy image, happy imagined situations) raise self-reported happiness relative to a control prompt among Ukrainians during the Russo-Ukrainian war?

## Setup and estimand
Four randomized two-arm survey experiments embedded in successive waves of an online panel. Estimand: difference in mean score on a 7-point happy-sad manipulation check between treatment and control (intent-to-treat among those who finished the survey). Higher scores mean sadder.

## Data
Resettlement of Ukrainians Panel Study (ReUP), recruited through social media ads, non-random sample stratified by region, gender and age, more highly educated than official statistics. Wave 1 June 2022 (N = 19,001; panel consent = 12,150). Studies use wave 2 (24 November 2022 to 31 January 2023, N = 1980), wave 3 (11 July to 6 August 2023, N = 1542) and wave 4 split in two periods (8-24 February, N = 1059; 11 April to 6 May 2024, N = 580). No incentives. Open-ended answers machine-translated with DeepL. Access: replication materials on OSF, aggregate Table 1 public in the paper.

## Methods
Random assignment by LimeSurvey random number generator. Study 1 recall of happy situation vs breakfast (allocation 0.80 control, 0.20 treatment). Study 2 beach photo (OASIS) vs paper stack photo with a description task. Study 3 recall replication with breakfast control. Study 4 six happy questions vs an ordinary day at age 16, added halfway through wave 4. Two-sample t-tests with equal variances, two-tailed. Attrition checks by logistic regression with interactions, Manski extreme value and monotone-treatment-selection trimming bounds (footnote, SI). Text analysis of open answers: NRC lexicon sentiment, collocations with the word happy (phi values).

## Assumptions (as stated or clearly required)
- Random assignment holds and the manipulation check measures happiness
- A bipolar happy-sad item is a valid measure of happiness (authors admit it cannot separate rising sadness from falling happiness)
- Participants do not remember earlier waves (gap of around six months or more)
- Attrition not systematically related to observed covariates; bounds handle unobserved attrition
- Non-random sample is adequate for effects on emotion priming

## Evaluation design
Table 1 mean differences by study with equal-variance t-tests; robustness by including all finishers (ITT) and a preregistered exclusion of answers under 20 characters; differential dropout and item nonresponse tests; qualitative and lexicon analysis of open answers.

## Key results (with numbers)
- Study 1: control mean 4.44 (SD 1.72), treatment mean 4.73 (SD 1.73), Diff -0.30**
- Study 2: control 4.45 (SD 1.76), treatment 4.31 (SD 1.81), Diff 0.14, not significant
- Study 3: control 4.32 (SD 1.82), treatment 4.75 (SD 1.81), Diff -0.42**
- Study 4: control 4.46 (SD 1.74), treatment 4.28 (SD 1.84), Diff 0.18, not significant
- Dropout higher in treatment: Study 1 (1% vs. 3%, p < 0.01), Study 3 (2% vs. 4%, p < 0.01), Study 4 (0% vs. 3%, p < 0.01), Study 2 (1% vs. 2%)
- Item nonresponse differed only in Study 4 (25% control vs. 19% treatment, p < 0.05)
- Open answers in recall arm link happy to war; fear-related words more frequent in treatment, joy-related words (food) in control

## Stated limitations
- Bipolar scale cannot separate more sadness from less happiness
- Mechanisms (contrast, dissonance) not measured
- No cognitive pretesting
- Study 4 control prompt (age 16) may be hard for older respondents or evoke negative memories
- Non-random panel, more highly educated than official statistics, heavy attrition
- Images validated mainly on US respondents

## Stated future work
- Identify which features of happy memories turn them into painful reminders
- Pretest stimuli with think-aloud or interviews and co-develop stimuli with affected communities
- Test alternative emotional targets (resilience, calm, solidarity) and past vs present or future oriented primes
- Test whether expectation to feel happy produces dissonance

## Claims and support
Recall of a happy situation reduced reported happiness | simulation/application (randomized experiment, Studies 1 and 3) | Table 1
Image and imaginary techniques did not increase happiness | application | Table 1, Studies 2 and 4
Backfire is due to recall itself, not the breakfast control | argument | Study 4 comparison across studies, text only
Backfire arises from wartime associations | application (qualitative, lexicon) | Figs 1-2, SI part E
Conclusions robust to differential attrition | citation/argument | footnote 2, SI Table E3, not shown in text
Established induction techniques may not transfer to crisis contexts | argument | Conclusion

## Reader notes
[reader note] Study 4 does not contain a recall arm, so the claim that the age-16 control rules out the breakfast explanation rests on comparing control means across studies and waves. It is not a randomized test of recall vs the new control. A direct arm with recall vs the age-16 prompt would be needed.
[reader note] Table 1 has Ns that drop sharply between assigned and manipulation-check responses (Study 1 control 1582 vs 1301). Check nonresponse of about 18% in Study 4 control (283 to 232) is large; the stated ITT label is inconsistent with analyzing only those who answered the check, so conditional-on-response comparisons are open to post-treatment selection, and differential dropout in the treated arm is in the direction that could bias either way.
[reader note] Four tests and several subgroup/attrition tests with no multiplicity control; the two null results (Studies 2 and 4) are read as failures to induce happiness without equivalence tests or minimum detectable effects. With SDs near 1.8 and arms of about 650 to 750 (Study 2) or about 250 (Study 4) the nulls are weakly informative (Lakens TOST logic).
[reader note] The wave-based design with panel members repeatedly exposed to treatments (same people across waves 2-4) violates independence if participants are re-randomized; carryover and repeated measures are assumed away with a memory argument only. Also equal-variance t tests are unneeded given unequal arms (0.80/0.20); Welch is safer.
[reader note] Footnote 2 states bounds are now reported, but the bounds are in the SI only; with 3% vs 1% dropout, Manski bounds on a 7-point outcome are very wide and trimming bounds (Lee 2009) rely on monotonicity. The claim that backlash is robust to worst-case attrition cannot be verified from the text.
[reader note] Recall treatment effects on a bipolar item may reflect a response-scale or contrast effect rather than induced sadness; a unipolar happy and unipolar sad pair would separate these. The ordinal 7-point scale is analysed as interval (A.cardinal_scale).
[reader note] Study 4 was changed mid-field (control and arm added after half of field time); the shift in assignment probabilities and the unequal allocation in Study 1 make the pooled analysis sensitive to time-varying composition; a randomization-inference or stratified estimator would be cleaner.
