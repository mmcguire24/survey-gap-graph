---
paper_id: poq-nfae015
doi: 10.1093/poq/nfae015
title: Voters' Expectations in Constituency Elections without Local Polls
authors: ["Lukas F. Stoetzer", "Mark A. Kayser", "Arndt Leininger", "Andreas Murr"]
journal: POQ
date: 2024-Summer
source_url: https://wrap.warwick.ac.uk/id/eprint/184945/1/WRAP-voters-expectations-constituency-elections-without-local-polls-Murr-2024.pdf
source_version: author accepted manuscript (Warwick repository, dated October 20, 2023); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures are only axis labels in the text (confidence intervals, point positions not seen)", "treatment barplot images (SM B) not seen", "pre-registration document not read", "reference list removed from text file"]
read_date: 2026-12-10
record_version: 1
---

## Research question
Can voters form more accurate expectations about candidate vote shares in constituency elections, where no local polls exist, if they are shown the last constituency result, a current national poll, or both?

## Setup and estimand
Respondents state expected constituency vote shares for candidates before and after seeing information. Outcome is absolute deviation of the expectation from the final constituency result, summarised as mean absolute error (MAE) and its standard deviation across respondents. Estimand: pre-post change in MAE in each of three information arms. A secondary estimand is a rate of adaptation, from a Bayesian updating motivation (posterior mean = prior mean + delta x (signal minus prior mean)), estimated by regressing the change in expectation on the change suggested by the signal.

## Data
Online survey of an opt-in access panel (Respondi), German federal election 2021, fielded 3-22 September 2021; 6448 respondents, at least 20 per each of 299 constituencies (20 to 26 actually). No quotas. Regression tables use 90272 respondent-candidate observations (45136 in the adaptation models). Final constituency results and 2017 results are public. Survey data access level not stated in the text (pre-analysis plan on OSF).

## Methods
Within-subject pretest-posttest design with random assignment to three arms (Last Election Result, Election Poll, Last Election Result + Election Poll); no arm re-asks without information. Pre-treatment answers of all respondents serve as baseline. Analysis by MAE and RMSE with two-sided tests, linear regression of absolute deviation on pre-post x arm, a heteroskedastic (variance) regression, rate-of-adaptation regressions, and moderator interactions (political interest, left-right distance to party, same party winning in 2017 and 2021, 2017 margin of victory, pre-treatment expectation).

## Assumptions (as stated or clearly required)
- Random assignment to arms produced comparable groups
- The pre-post change is caused by the information, not by repeating the question or by survey-taking itself (no control arm for this)
- Absolute deviation from the final result is the right accuracy criterion
- Opt-in panel respondents' updating transfers to the voting population
- Observations from the same respondent and constituency can be treated as independent in tests (clustering not mentioned)
- Panel respondents are not already pre-treated with polls and past results

## Evaluation design
Pre-registered main analysis steps. Treatment contrasts are pre-post differences within arm and differences of those differences between arms. Robustness: RMSE instead of MAE, party-specific results, conflicting versus aligned signals, subgroup analyses, control for pre-treatment expectation (ceiling check).

## Key results (with numbers)
- On average, 46.8% of respondents picked the winning candidate; in 67.6% of constituencies the same party won as in 2017
- Mean error of expected candidate vote share was 7.10 percentage points; national party vote share error was 5.45 points, stated to be 23% lower
- Last Election Result arm: MAE fell from 7.08 to 6.25 (difference -0.83, p-value < 0.001)
- Election Poll arm: 7.02 to 6.65 (difference -0.36, p-value < 0.001)
- Last Election Result + Election Poll arm: 7.19 to 6.51 (difference -0.68, p-value < 0.001)
- Difference between the first two effects: -0.46; combined arm not different from last-result arm (0.15)
- Standard deviation of expectations fell by -1.17 and -0.92 (both p-value < 0.001)
- Regression Table SM4: Pre-Post -0.36 (s.e. 0.09); interaction with Election Results -0.46 (s.e. 0.13); with Results and Poll -0.32 (s.e. 0.13); N 90272
- Expectations moved 32% closer to the poll signal and 27% closer to the last result; arm-specific adaptation 24% (last result arm), 33% (poll arm), 21% and 14% (combined arm)
- Correlation of treatment-induced changes about 0.67; for around 60% of party candidates the two signals point in opposite directions
- Uniform swing MAE 3.1 and 3.0 versus last result 4.7 (Table SM6)

## Stated limitations
- The sample is not necessarily representative of the voting population (opt-in panel without quotas)
- No arm that re-answers the questions without new information
- The paper does not address consequences of inaccurate expectations (strategic voting)
- Some evidence of motivated reasoning, for example right-leaning respondents for the AfD

## Stated future work
- How past results and national polls influence strategic voting

## Claims and support
Providing national polls, last results or both increases accuracy of constituency expectations | application | Figure 1, Table SM4
Last constituency result is more informative than the national poll | application | Figure 1, Table SM4 interaction -0.46
Voters update towards the signals (mechanism) | application | Table SM5, Figure SM5
Voters use a uniform-swing heuristic | application | Table SM6, Figure SM6 (correlations only)
Effects hold even when signals conflict, and are stronger for the less politically interested | application | Figure SM7, Table SM7
Results are not due to a ceiling effect | application | Table SM11
No extra effect from combining both sources because signals are correlated | argument | correlation about 0.67

## Reader notes
[reader note] The design has no control arm that answers twice without information; the pre-post change is therefore confounded with repetition, anchoring on one's own earlier answer, demand and attention effects. Only differences between arms are causal under randomisation; the within-arm drops of -0.83, -0.36, -0.68 are not.
[reader note] Footnote 7 says the difference -0.83 to -0.68 (0.15) is not significant but prints p-value < 0.001; this is a reporting error. Figure 1 prints -0.37 for the poll arm while the text and Table SM4 give -0.36.
[reader note] The text states the last-result MAE as 4.73 for constituencies, but Table SM2 lists 5.45 under the Last Result column and 4.73 under National Polls, while Table SM6 gives last result 4.7. The column labels of Table SM2 look misaligned.
[reader note] The text says strong political interest has MAE 7.76 and no strong interest 6.5, but Table SM7 intercepts are 6.39 (strong) and 7.74 (no strong), and the SM text says less interested respondents start less accurate. The text order looks reversed. The text also cites SM B for the interest analysis, which is SM E.4.
[reader note] The footnote on the effect-size comparison cites an SD of 1.14 of constituency MAE; MAE of average versus individual expectation is not defined clearly (expected-versus-final of the average expectation, or mean of individual errors), which matters for the reading of Figure 1.
[reader note] Standard errors in Tables SM4 to SM11 appear to treat 90272 respondent-candidate rows as independent; there is repeated measurement per respondent and clustering by constituency (at least 20 per 299). Cluster-robust or respondent-level random-effect errors are needed, and p-values may be too small. Model 2 variance terms (for example 2.13) are on an unspecified scale.
[reader note] The final reported subgroup analyses (political interest, left-right, winner change, margin, pre-expectation terciles, six parties) are many tests with no multiplicity control; the text says only main steps were pre-registered. Also, in SM E.8, conditioning on pre-treatment expectation when the outcome is the absolute deviation of the post answer builds in regression to the mean; Table SM11 high-expectation effects (-1.09, -1.22) partly reflect that.
[reader note] The poll shown is the national party (second) vote share, while the outcome is candidate (first) vote share in the constituency; gains from the poll are a mix of information and anchoring on a number in the same range. The uniform-swing result (3.1) shows a better combination than either source, but the experiment never shows the swing itself, so the heuristic claim rests on correlations only.
[reader note] Updating regressions: the rate of adaptation is a slope of change in expectation on suggested change; measurement error in the prior biases it, and the Bayesian formulation in SM A swaps the labels mu0 and mu1 in places. Table SM5 interaction signs (for example -0.22) mean the combined effect is not simply the sum of arm effects, which is not discussed.
[reader note] An opt-in panel without weights limits any generalisation, and attention to the information is not measured. A known result: Hartley-Rao style design effects for clustered data (Kish deff = 1 + (m-1) rho) would inflate the variance of treatment contrasts here.
