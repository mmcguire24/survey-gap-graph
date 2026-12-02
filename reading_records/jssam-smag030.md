---
paper_id: jssam-smag030
doi: 10.1093/jssam/smag030
title: Information Content in Text and Voice Response Formats for Open-Ended Survey Questions
authors: ["(names not captured)"]
journal: JSSAM
date: 2026-09-17
source_url: https://academic.oup.com/jssam/advance-article/doi/10.1093/jssam/smag030/8812674
source_version: publisher advance article HTML, CC BY (permissions metadata)
read_method: web fetch returning a detailed summary of the full text
read_date: 2026-12-01
gaps_in_reading: ["reference list", "supplement", "author names"]
record_version: 1
---

## Research question
Do voice answers to open-ended questions carry more information (length, entropy) than typed answers, and does this vary by respondent or context?

## Setup and estimand
Difference in mean word count and Shannon entropy between randomized voice and text formats, per item, among those who answered.

## Data
Smartphone-only US quota sample from Prolific, Dec 2022 - Jan 2023; 1,707 recruited, 1,461 completed (text 800, voice 661); nine open-ended items; Whisper transcription. Data availability not stated in summary. Access: unknown.

## Methods
Random assignment to format; randomized item order; per-item two-sample t-tests; linear models with format x covariate interactions (age, sex, education, SES, location, others present). Entropy base 2 via quanteda after stemming; stopwords kept.

## Assumptions (as stated or clearly required)
Comparison conditional on answering; entropy treated as information content; nonresponse handled as a separate outcome.

## Evaluation design
Two-arm randomized experiment.

## Key results (with numbers)
Voice longer for 5 of 9 items (2.2-4.4 words), 4 of 9 content-words only. Entropy higher in voice for 6 of 9 (0.1-0.6). Item response 47 percent voice vs 99 percent text; break-offs 204 vs 42.

## Stated limitations
Conditional-on-response analysis; single language and platform; entropy validity not established.

## Stated future work
Nonresponse as outcome; cross-item entropy as satisficing indicator; other lexical indices; format choice.

## Claims and support
Voice answers are more informative | t-tests conditional on answering | conclusion
Entropy is not reducible to length | assertion, no length-adjusted model | discussion

## Reader notes
[reader note] 53 percent of voice-arm respondents did not answer, so conditional comparisons are selected on a post-treatment outcome. [reader note] Effect sizes in conclusion do not match coefficients in results. [reader note] No length-adjusted entropy model though entropy rises with length. [reader note] 18 per-item tests without multiplicity control.
