---
paper_id: ecta-ecta23334
doi: 10.3982/ecta23334
title: The Inference-Forecast Gap in Belief Updating
authors: ["Tony Q. Fan", "Yucheng Liang", "Cameron Peng"]
journal: Econometrica
date: 2026-07
source_url: https://researchonline.lse.ac.uk/id/eprint/131071/4/ecta70054.pdf
source_version: LSE Research Online repository copy, CC BY 4.0 (file header says published version, the fulltext index lists it as a submitted version); main text only, supplemental appendix not included; published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Supplemental Appendix (Sections A to F and Tables A4, A7, A8, A11, A12, B1, B3, B4): regressions, robustness cuts, proof of Prediction 1, Less Similar treatment results not seen", "Figures 1 to 4 (only captions in the text)", "Table X layout: the 'No inference-forecast gap' row has a single printed value, so which column it belongs to is not clear from the extraction", "Equation typesetting partly garbled in extraction (checked against surrounding text)"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Do people react differently to the same signal when asked to infer an underlying state than when asked to revise a forecast of a future outcome, and what mechanism produces the difference?

## Setup and estimand
Within-participant online experiment. A 'firm' has a fixed unknown state (Good or Bad), signals (monthly stock price growth) are i.i.d. discretized normals with mean 100 under Good and 0 under Bad, with common SD sigma. In Inference people report Pr(G|s0); in Forecast Revision they report E(s1|s0). By the law of iterated expectations the forecast answer should equal the inference answer times 100 (the 'no inference-forecast gap' condition). Outcomes: classification of answers as under-, near-rational or overreaction relative to the Bayesian benchmark, and the average 'update' (movement from the prior in the signal direction). A second part develops a similarity-based attribute-substitution model of which nontarget statistic a person reports.

## Data
Prolific online participants, US only, with more than 100 prior tasks and 99% approval or better. Baseline N=279, 2144 observations (signal of 50 excluded); Deterministic Outcome N=100 (777 obs.); Binary Signal N=140 (1120 obs.); Nudge N=100 (750 obs.); More Similar N=86 (655 obs.). Eight DGPs per part (six symmetric priors with SD from 50 to 100, two asymmetric priors 80% and 20%). Average earnings $7.08 including a $5 base. Pre-registered (AEARCTR-0007006). Access level for the microdata not stated in the text (screenshots cited as Fan, Liang and Peng 2026a).

## Methods
Randomized order of DGPs and of parts (three feasible part orders); within-person comparison of Inference and Forecast Revision answers for the same DGP and same signal; classification into Underreaction, Near-rational (within 2.5 of benchmark) and Overreaction; participant-clustered standard errors; regression of absolute update on signal SD with signal-value and participant fixed effects; detection of modal answers (Nonupdate, Exact Representativeness, Naive Extrapolation); treatments Deterministic Outcome, Binary Signal, Nudge, More Similar, Less Similar; logit-type choice model over candidate statistics with a three-dimensional similarity measure (statistical measure, essential variable, conditioning event).

## Assumptions (as stated or clearly required)
- Participants understand the DGP (comprehension questions must be answered correctly, formulas given)
- Signals are i.i.d. conditional on state and participants do not perceive autocorrelation (addressed by Deterministic Outcome)
- Answers reflect belief-updating procedures, with incentives paid by distance to the Bayesian benchmark
- Similarity aggregator is increasing and each dimension peaks at identity (Conditions 1 and 2)
- Perceived precision of each candidate statistic is Gumbel distributed with location log of the similarity (Condition 3)
- Participants cannot combine the candidate statistics into a better estimate

## Evaluation design
Same-DGP, same-signal comparison within person; robustness across eight DGPs, subsamples (answers inside [0, 100], correct-direction updates, correct reported priors), frames (stock price vs revenue), part orders; three diagnostics against 'implementation error' (Nudge treatment, correlation of biases across tasks, reaction to signal SD); mode frequencies compared across tasks and across the similarity-manipulating treatments.

## Key results (with numbers)
Baseline (Table IV): Inference 60.8% Underreaction, 15.2% Near-rational, 24.1% Overreaction, mean update 14.3 (0.7); Forecast Revision 39.7%, 6.4%, 53.9%, mean update 32.7 (2.0); rational update 23.3 (0.3). Deterministic Outcome: Inference mean update 13.4 (1.3), Forecast Revision 34.1 (3.5), rational 23.1 (0.4). Binary Signal: Inference 11.0 (0.9), Forecast Revision 14.2 (2.2), rational 18.7 (0.0); gap significant only at the 10% level. Nudge: Inference 10.1 (1.3), Forecast Revision 29.8 (3.0), Expectation Formation 14.7 (2.3); expectation-formation mistakes explain 23% of the gap. Correlation of overreaction between tasks is 0.07 at the round level and 0.12 at the participant level (0.27 and 0.25 in Nudge). Table IX: the coefficient on signal SD is -0.434 for the Bayesian benchmark, -0.163 (0.024) for Inference and -0.016 (0.056) for Forecast Revision. Modes (Table X): Nonupdate 29.7% in Inference vs 21.9% in Forecast Revision; Exact Representativeness 2.6% vs 20.3%; Naive Extrapolation 3.2% vs 11.9%; only 3.3% of answers fit no gap and no mode. Excluding observations with an Exact Representativeness or Naive Extrapolation answer shrinks the gap by 36%. More Similar: Inference modes Exact Representativeness 15.3% and Naive Extrapolation 18.3%; mean update 31.0 (4.0) in Inference vs 38.0 (3.7) in Forecast Revision, remaining gap p = 0.079.

## Stated limitations
- The experimental mapping from states to outcomes is deliberately simple; external validity to field settings is untested and discussed only suggestively
- Bound salience and representational complexity plausibly contribute to the gap
- A residual gap remains in More Similar, possibly from the temporal nature of the elicited statistic
- The framework needs extending to substitute one component inside a known formula (Aina and Schneider case)
- Additional decision rules beyond the three modes are not identified

## Stated future work
- Test external validity of the heuristics in field data
- Identify further decision rules
- Extend the similarity framework to other statistics (median, variance) and to formula-component substitution

## Claims and support
An inference-forecast gap exists: underreaction in Inference, overreaction in Forecast Revision | application | Tables IV, V, VII, VIII
The gap is not due to misperceived autocorrelation (hot hand) | application | Deterministic Outcome treatment, Table V
The gap is not due to implementation errors of infer-then-LoIE | application | Nudge (Table VIII), weak correlation 0.07 and 0.12, Table IX
The gap is largely driven by Exact Representativeness and Naive Extrapolation | application | Table X, 36% shrinkage
Similarity between target and nontarget statistics governs heuristic choice | argument for the logit result, application for the treatments | Result 1, Predictions 1 and 2 (proof in unseen appendix), Tables XII and XIII
The gap helps reconcile field under- and overreaction | argument | Section 6.3

## Reader notes
[reader note] Incentives pay by distance to the Bayesian or LoIE benchmark (quadratic loss, bonus probability), not by a proper scoring rule on realized outcomes. Reports are therefore tests of computing the benchmark, and a risk-neutral person who believes the benchmark is the 'correct' answer will report it; this is not an elicitation of subjective beliefs, which weakens the reading of mode answers as beliefs rather than answers to a puzzle.
[reader note] The key statistic is a difference between two task-specific updates measured on the same persons. Standard errors are clustered by participant, which is right, but the paper runs many treatments, subsamples and regressions with no multiplicity control; the Binary Signal gap is only significant at the 10% level.
[reader note] Classification into Near-rational uses a band of 2.5 chosen to cover a multiple of five, because answers heap on multiples of five and signals are discretized to multiples of 10. Category shares are therefore sensitive to rounding and noise in answers. Heaping in expectation questions is a known issue in survey data (Manski and Molinari 2010; Giustinelli, Manski and Molinari 2022).
[reader note] Mode definitions are criteria on exact values and answers may fall in several modes. Nonupdate is defined as answer equal to the prior; a Bayesian answer coincides with the prior for signals near 50, so true Bayesians contaminate the Nonupdate mode. The mode shares are not estimates of a mixture with identified weights.
[reader note] The similarity model leaves the aggregator and the dimension similarities unspecified. Shares in Result 1 identify only ratios of similarity to the baseline computation weight, so Prediction 1 conditions (tolerance ratios) involve unobservables and are hard to test directly; the empirical support is directional (modes rise or fall), which many models also predict (for example Ba, Bohren and Imas 2025; the attention model of BCGK+ 2025).
[reader note] Text and tables: the exact reading of Table X's 'no inference-forecast gap' row is ambiguous (single number). Percentages in Table X are internally plausible only if that row counts in both tasks, which is not stated.
[reader note] Part orders are not fully randomized (only three orders), and in most orders Inference precedes Forecast Revision; learning or carryover is possible although the order check is reported as having no qualitative effect.
[reader note] Survey relevance: the same split between a state probability and a point expectation exists in household expectation surveys (probability bins and a point forecast on the same variable). The paper's design suggests elicitation format alone can move the reported expectation; the experiment uses an opt-in online panel with no weights, so it gives no population estimate.
