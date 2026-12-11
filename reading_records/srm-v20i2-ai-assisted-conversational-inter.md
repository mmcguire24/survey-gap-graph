---
paper_id: srm-v20i2-ai-assisted-conversational-inter
doi: 10.18148/srm/2026.v20i2.8624
title: AI-Assisted Conversational Interviewing: Effects on Data Quality and Respondent Experience
authors: ["Soubhik Barari", "Jarret Angbazo", "Natalie Wang", "Leah Christian", "Elizabeth Dean", "Zoe Slowinski", "Brandon Sepulvado"]
journal: Survey Research Methods
date: 2026-08
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8624/7921
source_version: publisher version (Survey Research Methods 20(2), CC BY 4.0)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["supplementary appendix (Tables A1-A6, Figures A1-A15, SmartProbe details) not in the text file", "figure panels 2-5 extracted as garbled number strings; only values printed in the running text and tables were used", "Table 2 and Table 3 read from extracted text; column alignment assumed"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Can an LLM chatbot inside a self-administered web survey (a) live-code open-ended answers, (b) raise the quality of open-ended answers by probing, and (c) do so without hurting respondent experience?

## Setup and estimand
Three-arm randomized experiment embedded in four question modules (most important issue, economic conditions, preferred news source, occupation). Control: standardized question with no probing. Treatment 1: chatbot live-codes the answer into a codebook category and asks the respondent to confirm. Treatment 2: chatbot asks at most one elaboration or relevance probe per seed question. Estimands are OLS contrasts of each treatment against control on response-quality indicators, text-information measures, attrition and end-of-survey Likert ratings; plus accuracy, precision and recall of chatbot codes against respondent confirmation and against three human coders.

## Data
Primary experiment run on the Inca chat platform with a proprietary non-probability panel from Prodege, quota-sampled to gender, age and education margins of the 2020 ACS. Fielded 15 to 17 July 2024, with 601 completes per arm, 1803 completes, 195 partials, 1998 interviews in total. 65% of completes on smartphone, 32% desktop, 3% other. Human-coded subsamples of 100 responses per question. Replication code and data stated to be on Harvard Dataverse (public); the appendix is not in the text file.

## Methods
Zero-shot prompting of SmartProbe (fine-tuned from the InstructGPT family) with category names only. Probes limited to one per seed question. Outcomes: respondent-confirmation accuracy/precision/recall; majority human coding agreement; six human-coded quality criteria (relevance, specificity, explanation, completeness, comprehensibility, concision); word counts, unique words, lexical diversity, Shannon entropy and a KL-type divergence of word distributions; attrition (right after, any time after); four 5-point experience items normalized to 0-1. OLS with and without covariates (work status, gender, household income, education, device), 95% CIs adjusted by Benjamini-Hochberg at the level of each figure; binary outcomes also analysed by linear probability.

## Assumptions (as stated or clearly required)
- Random assignment to arms produced comparable groups and was implemented as planned
- Respondent confirmation is a valid gold standard for the true category (the authors flag acquiescence)
- Human majority coding is error-free reference
- Quality indicators and word-distribution measures proxy informativeness
- Respondents who finish the survey and rate experience are informative about the effect on all assigned (authors say ratings are biased upward)
- One model, one prompt, one platform stand for AI-assisted interviewing in general

## Evaluation design
Between-respondent randomized comparison (control vs Treatment 1 vs Treatment 2) separately by question; pre-post comparison of seed and post-probe responses within Treatment 2 as a robustness check; benchmark comparison with Schierholz et al. (2018) supervised-coding agreement.

## Key results (with numbers)
Respondent-confirmed accuracy by question (issue, econ sentiment, econ reason, news, occupation): 74, 96, 81, 66, 85 percent; precision 96, 96, 96, 93, 92; recall 74, 92, 81, 61, 85. Against majority human coding: accuracy 73, 91, 72, 71, 83; precision 80, 91, 67, 61, 78; recall 72, 91, 70, 56, 77. Respondents favour yes; 'None of the above' chosen under 5% of the time by respondents but applied 10-40% of the time by coders; category-rate correlations between coders and respondents rho = 0.48-0.87. Probes were skipped for only 1-4% of seed responses; elaboration probes were 94, 85, 68 and 98 percent of Treatment 2 seed responses (issue, econ, news, occupation). Elaboration/relevance probing raised specificity and explanation (Fig. 2 prints effects such as +72.1% and +70.0%), left concision unchanged, and did not raise KL divergence or lexical diversity. Dropouts n= 88 in Treatment 1 versus n = 43 in control; chat length 6 min in Treatment 2 versus 3 min in control; Treatment 2 raised first-question dropout by 2-3%. Experience effects in Treatment 2 were significant but under 0.05 on a 0-1 scale; Treatment 1 had none.

## Stated limitations
- Off-the-shelf platform at one point in time; prompts and parameters not varied
- Elaboration and relevance probes bundled into one arm
- Respondents knew they faced an AI; possible AI-assisted responding by panelists, not detected
- Non-probability sample, internal validity prioritised over population inference
- Experience ratings and quality are observed only for those who stay in the survey
- Only opinion questions had an open-ended control, so factual vs opinion comparisons are limited
- Question-level timing not available; probe type not recorded and had to be re-coded afterwards

## Stated future work
- Vary prompts, temperature and model type, small or audio models
- Skip buttons and categorical (rather than yes/no) confirmation to reduce acquiescence
- Mixed close-ended plus 'other, specify' formats with confirmation only on the open field
- Probability-based samples or re-weighting
- Dynamic motivational statements and feedback

## Claims and support
Chatbot live coding performs moderately well without fine-tuning | application | Tables 2-3
False positives are inflated by respondent acquiescence | argument | precision gap between Tables 2 and 3, Figure A7 (appendix, not read)
Elaboration/relevance probes raise specificity and explanation without hurting other criteria | application | Fig. 2, Fig. 3
Probing does not add new information in a word-distribution sense | application | Fig. 3
Confirmation probing does not raise attrition or hurt experience | application | Fig. 4, Fig. 5; text on dropouts n= 88 vs n = 43 points the other way
Elaboration/relevance probing carries a small experience cost | application | Fig. 4, Fig. 5
Chatbot did not hallucinate at scale | argument | pretesting and review that found 2 off-topic probes

## Reader notes
[reader note] Treatment numbering is inconsistent: Section 4.4 and Table 2 call confirmation probing Treatment 1, but one passage in 4.1 and the Section 4.4 heading refer to confirmation probing in Treatment 2 and the phrase 'second treatment condition'. The reader must infer which arm is which.
[reader note] Section 5.4 reports dropouts 'approximately twice as high' in Treatment 1 (n= 88 vs n = 43) yet states that confirmation probing 'does not appear to increase attrition'. Either the regression adjusts for something unexplained or the significance test lacks power; this should be reconciled. Note also that dropouts, not attrition rates, are quoted, and arm sizes were fixed at 601 completes, so attrition was conditioned on by the stopping rule (quota on completes), which complicates comparison of dropouts across arms.
[reader note] Precision against respondent confirmation is a biased reference: with acquiescence, a yes answer is partly independent of the true category. A latent-class or misclassification model with respondents, coders and the chatbot as three imperfect raters (Hui and Walter 1980; Dawid and Skene 1979) would give identifiable precision if errors are conditionally independent, which is doubtful because respondents see the chatbot label before confirming (anchoring).
[reader note] Quality effects are estimated on the combined seed plus post-probe text, so length-driven indicators (specificity, explanation) rise mechanically with a second turn; the pre-post comparison in Fig. A15 does not remove this. The cost-per-added-information claim is therefore not identified by word counts, and the KL measure is defined with log p/q summed over the response's own words, which depends on response length.
[reader note] Control arms differ by question: control for economic sentiment is closed-ended while Treatments are open-ended, so for those items the contrast bundles format change and chatbot probing.
[reader note] BH is applied within each figure, so the family is arbitrary and not the full set of outcome-by-question-by-arm tests; many reported significant results sit at borderline levels in the printed intervals.
[reader note] Linear probability and OLS with robust SE ignore any interviewer-like clustering: all respondents saw one model configuration, so the variance of effects across prompt or temperature draws (cf. interviewer variance, Kish 1962) is absent from the confidence intervals; the estimates describe one fixed bot, not AI probing generally.
[reader note] Experience ratings are conditional on survival; under differential dropout (2-3% more in Treatment 2) the post-treatment selection makes the Likert contrasts uninterpretable as causal effects without bounds or a selection model. The authors say the bias is positive, but this is not tested.
[reader note] Nonprobability quota sample (gender, age, education only); effects on dropout and acquiescence are likely to differ in probability panels where respondents are more or less professional.
