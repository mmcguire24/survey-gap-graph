---
paper_id: srm-v20i3-corruption-partisanship-and-voti
doi: 10.18148/srm/2026.v20i3.8548
title: Corruption, Partisanship, and Voting: Lessons from a Survey Experiment during the Brazilian Presidential Election
authors: ["Emily Elia", "Leslie Schwindt-Bayer", "Sofia Vera"]
journal: Survey Research Methods
date: 2026-10
source_url: https://ojs.ub.uni-konstanz.de/srm/article/download/8548/7963
source_version: publisher version (CC BY 4.0), Survey Research Methods 20(3)
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["Appendix tables A1-A21 (balance, regressions, perception distributions, word counts) not in text file", "Figures 1-5 are only axis labels in the text; point estimates and intervals not visible", "Preregistration not read", "Cross-tab Table 1 column layout may be garbled by extraction"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does information about a candidate's corruption lower intended vote for that candidate, and does the penalty differ among positive partisans, negative partisans and nonpartisans of the candidate's party? If effects are null, which diagnostics from pre-treatment items explain the null?

## Setup and estimand
Three-arm randomised survey experiment: control (neutral poll news), Bolsonaro corruption excerpt, Lula corruption excerpt, all real news text. Outcomes: likelihood of voting for Lula and for Bolsonaro on a 1-4 scale. Estimands: difference in mean vote likelihood between treatment and control, overall and by partisan type (positive, negative, non-partisan of PT or PL), via treatment-by-partisanship interactions. Ten preregistered hypotheses (H1, H2a-c, H3a-c, H4a-c).

## Data
Online survey of 1500 likely voters in Brazil fielded by Netquest between the first and second rounds of the 2022 presidential election. Opt-in panel with quota sampling; sample slightly over-represents younger and college-educated Brazilians. Subsamples 723 non-PT, 263 positive PT, 516 negative PT; pure nonpartisans n = 289; 319 respondents (21%) did not vote for Lula or Bolsonaro in round one. Access level: the paper and appendix are public; respondent data availability not stated in the text (treat as unknown).

## Methods
Difference-in-means tests; OLS interaction models of treatment by partisan type with predicted values and 95% confidence intervals; subgroup on those passing a manipulation check; exploratory diagnostics (corruption-perception distributions to check ceiling effects, open-ended reason word counts, cross-tabs of corruption perception by partisanship, regressions of perceptions on partisan identity with controls).

## Assumptions (as stated or clearly required)
- Random assignment to the three arms was implemented as planned
- Vote-intention items measure true likelihood of voting (stated intentions)
- Partisanship measured by identification and never-vote questions is pre-treatment and correctly classified
- Quota opt-in sample is informative for Brazilian likely voters
- Treatment text is received and read (partially checked by manipulation check)

## Evaluation design
Preregistered randomised experiment with a power statement, followed by exploratory robustness and mechanism analyses. Alternative explanations (ceiling effects, undecided voters, low issue salience, weak real-world treatment, entrenched polarised preferences) are examined using pre-treatment questions.

## Key results (with numbers)
- No evidence that corruption information reduced vote intention for either candidate (difference in means, Appendix Table A2).
- 63% passed the manipulation check; effects among passers are small and not distinguishable from zero.
- Treatment effects do not differ by partisan type; nonpartisans are as unresponsive as partisans.
- Pure nonpartisans (n = 289): Lula treatment lowers vote intention for Lula only at the 0.10 level; no effect for Bolsonaro.
- First-round vote correlates with vote likelihood at r = 0.85.
- Among the 319 respondents who did not vote for Lula or Bolsonaro in round one (control 111, Bolsonaro prime 107, Lula prime 101) no significant differences.
- Table 1: 129 PT positive partisans rated Lula not at all corrupt versus none of the PL positive partisans; 155 PL positive partisans rated Lula very corrupt versus 5 PT positive partisans; 477 PT negative partisans rated Lula very corrupt.
- Words starting with corrup rank 12th and appear 85 times in open-ended vote reasons.
- Partisanship correlates with candidate-specific but not general corruption perceptions (Figure 5, Table A21).

## Stated limitations
- Using real candidates and real news probably weakened the treatment in a polarised election
- Treatment may carry no new information and may be discounted by motivated reasoning
- Even nonpartisans may hold grounded preferences about both candidates
- Sample slightly over-represents younger and college-educated Brazilians
- Experiment embedded in a longer survey: no timing for the experiment alone, so speeding not examined
- Diagnostic explanations are exploratory

## Stated future work
- Pilot studies to pre-test treatment strength
- Compare hypothetical and real primes in less polarised settings
- Use real but lesser-known candidates
- Routine diagnostic analysis with pre-treatment variables

## Claims and support
Corruption information does not lower vote intention for Lula or Bolsonaro | application | difference-in-means, Appendix Table A2
No heterogeneity in the corruption effect by positive, negative or non-partisan type | application | interaction models, Figures 1-2, Tables A4-A5
Pure nonpartisans do not penalise corruption robustly | application | Figure 3, Table A6
Null is not due to ceiling effects, decided round-two voters or low salience | application | Table A14, Figure 4, Table A10, Table A15
Null arises because candidate corruption perceptions are entrenched and tied to partisanship | argument | Table 1, Figure 5, Table A21 (exploratory, not randomised)
A sample of 1500 gives adequate power to detect subgroup effects of about 0.25-0.35 points | argument | footnote 2, no calculation shown

## Reader notes
[reader note] The null is read as absence of effect, but no equivalence test or confidence-interval bound is reported for the effect; with subgroups of 263 and 516 and a 1-4 scale, the interaction tests have low power, and the footnote 2 power claim concerns main effects within subgroups, not the difference between subgroup effects, which has larger variance. Absence of significance is not evidence of no heterogeneity (Altman and Bland 1995).
[reader note] Ten preregistered hypotheses and many exploratory models (Tables A4-A21) are reported with no multiplicity adjustment, and the p < 0.10 finding for pure nonpartisans is a post hoc subgroup; it should not be used as support either way.
[reader note] Table 1 does not reconcile with the stated subsample sizes. My own sums of the printed cells: PT positive partisans 242 for Lula and 253 for Bolsonaro versus 263 in footnote 2; PT negative 508 and 487 versus 516; PL positive 163 and 160; PL negative 224 and 235. The footnote 3 shares (17%, 34%) and the 289 pure nonpartisans versus 21% of 1500 (my arithmetic: about 315) are also not clearly consistent. Item nonresponse in the perception questions might explain the gaps but is not stated.
[reader note] The text calls option 3 'corrupt' and Table 1 labels it 'Somewhat corrupt'; the Lava Jato scandal is dated 2005 in the text, which seems to be an error for the 2014 investigations. Reporting problems, not validity problems.
[reader note] The 63% manipulation check pass rate means conditioning on passers is post-treatment selection; if passing differs by arm the passer subgroup is not randomised. Lee (2009) trimming bounds or principal-stratification bounds apply. The 63% also implies the ITT effect is diluted, so the intent-to-treat null is compatible with a larger effect among readers.
[reader note] Partisan type is a pre-treatment moderator, so subgroup comparisons are valid conditional on randomisation, but negative partisanship defined by 'never vote for' is close to the outcome itself; with first-round vote correlating at r = 0.85 with the outcome, the outcome has little variance left to move (a floor and ceiling issue at the individual level) despite the argument against ceiling effects at the perception level. The ceiling check examines perceptions, not the vote outcome distribution, and the 1-4 scale without midpoint compresses movement.
[reader note] The mechanism claim (entrenched perceptions explain the null) rests on correlations between pre-treatment variables; it cannot be tested without randomising prior strength. The observed cross-tab is equally consistent with a true corruption penalty that is small everywhere. Opt-in quota sample and stated-intention outcomes limit generalisation (Baker et al. AAPOR nonprobability task force).
[reader note] Whether results were analysed with weights is not stated.
