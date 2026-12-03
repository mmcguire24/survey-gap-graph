---
paper_id: poq-nfaf056
doi: 10.1093/poq/nfaf056
title: Comparing Speech-to-Text Algorithms for Transcribing Voice Data from Surveys
authors: ["Camille Landesvatter", "Jan Behnert", "Paul C. Bauer"]
journal: POQ
date: 2025-Winter
source_url: https://osf.io/vk6wj/download
source_version: submitted version (preprint on SocArXiv/OSF, CC BY); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures (waveform, spectrogram, bar chart values read only from extracted labels)", "GitHub link is a placeholder in the text", "supplementary material beyond question wording table not present", "the 'Data' footnote on removal and exact per-item results not available"]
read_date: 2026-12-03
record_version: 1
---

## Research question
Which automatic speech recognition (ASR) system transcribes spoken open-ended survey answers most accurately, and does the commonly used Google Cloud service lag newer open-source systems?

## Setup and estimand
Spoken answers recorded on smartphones are transcribed by several ASR systems out of the box. Accuracy of each system is the mean word error rate (WER) against a human consensus transcript. The comparison is among system means.

## Data
Prolific quota sample (gender, age, ethnicity vs 2015 US Census estimates), fielded December 13, 2022 to January 17, 2023; 1,461 completes, n=661 in the audio condition; random subset of n=99 voice answers (100 drawn, 1 removed for no audible speech as stated in footnote 3 wording of the paper) to 10 open questions in random order; recorded via SurveyVoice. Audio data and code said to be on GitHub (link missing in text); access level: public per authors.

## Methods
Three coders produced human reference transcripts by rules (keep fillers and punctuation); consensus by majority vote. Machine transcripts from Google Cloud Speech-to-Text, wav2vec 2.0 (base, large), NVIDIA NeMo (xxlarge), Whisper (medium, large), no finetuning. All texts normalised (punctuation, case, numbers to words, fillers removed, abbreviations expanded). WER = (S + D + I) / N_ref computed with the R wersim package. An excursus explains Whisper (16 kHz mono input, 25 ms frames, 10 ms stride, mel spectrogram, MFCC features, training, decoding).

## Assumptions (as stated or clearly required)
- Human consensus transcript is the truth
- Normalisation treats all systems and the reference alike
- The 99 answers are representative of survey voice data generally
- Out-of-the-box models reflect 2023 versions

## Evaluation design
Descriptive comparison of average WER per system over all transcripts; no uncertainty measure, test or per-respondent breakdown reported.

## Key results (with numbers)
- Whisper large: WER of only 4.7% on average
- Whisper medium: 5.6%
- NeMo: 7.2
- Google Cloud: 13.3%
- wav2vec models: 10.8% and 21.1%
- Initial exact match between two human coders: 30% of n=99 documents; with third coder 39%
- Google outperformed by four models

## Stated limitations
- Results may differ for other data sources (speakers, acoustics, linguistic features)
- Software and models evolve over time
- Only out-of-the-box models, no finetuning
- Sample underrepresents ages 58-80+

## Stated future work
- Researchers should test several ASR systems on their own data before substantive work, using WER

## Claims and support
- Whisper (large) has the lowest average WER | application | Results, Figure 4
- Google Cloud is outperformed by almost all other systems | application | Figure 4
- Findings imply need to test several ASR systems | argument | Conclusion
- Audio answers are richer than typed answers | citation | Lenzner and Hoehne 2022

## Reader notes
- [reader note] No standard errors or confidence intervals for WER; with a small sample of answers, differences such as 4.7% vs 5.6% are probably not distinguishable. Paired per-answer differences (same answers across systems) with a bootstrap or permutation test, clustered by respondent, would be needed.
- [reader note] Reference quality is weak: human coders matched exactly in only 30% of documents (39% with a third coder), so the reference carries error that is not propagated into WER. Reference noise inflates WER for all systems and may favour systems whose style resembles the coders.
- [reader note] Count inconsistency: sample described as 100 answers, n=99 and 'n=99 voice answers' with footnote saying 1 of 100 removed; the abstract says 100. Also the text says 10 questions per respondent, so answers may be clustered within respondents, and independence is not discussed.
- [reader note] Reporting inconsistency: NeMo WER is printed as 7.2 without percent sign; the abstract and conclusion say Google is outperformed by almost all other systems, while the wav2vec base model (21.1%) is worse than Google (13.3%); Figure 4 caption refers to the 'large-960h-lv60-self' variant while text calls it wav2vec (large).
- [reader note] WER is computed after removing fillers, punctuation and standardising numbers and slang; the normalisation is applied to the reference by hand-like rules and may differ in effect by system. WER is also unbounded above 100% due to insertions and weights all words equally, so downstream measures (topic or sentiment agreement) could behave differently.
- [reader note] Averaging WER over answers versus pooling errors over total reference words give different results when answers vary in length; the paper does not say which was used.
- [reader note] Multiple pairwise comparisons among six systems have no multiplicity control; also possible audio-condition selection (smartphone Prolific users, nonprobability sample) limits generalisation of speaker mix.
