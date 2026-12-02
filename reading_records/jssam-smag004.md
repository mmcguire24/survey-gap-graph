---
paper_id: jssam-smag004
doi: 10.1093/jssam/smag004
title: The Extended Crosswise Model Adjusted for Random Answering
authors: ["Khadiga H. A. Sayed", "Maarten J. L. F. Cruyff", "Andrea Petr\u00f3czi", "Peter G. M. Van der Heijden"]
journal: JSSAM
date: 2026-03-27
source_url: https://academic.oup.com/jssam/advance-article/doi/10.1093/jssam/smag004/8551423
source_version: publisher advance article HTML, CC BY
read_method: web fetch returning a detailed summary of the full text (two passes)
gaps_in_reading: ["Appendix D simulation tables (supplement)"]
read_date: 2026-12-01
record_version: 1
---

## Research question
Can the extended crosswise model (ECWM) detect and correct random answering, which its goodness-of-fit test cannot detect?

## Setup and estimand
Prevalence pi of a sensitive attribute under the ECWM with innocuous probability p != 0.5 and complementary halves; random responders (share gamma) and one-sayers (share theta). Bias of standard ECWM: E(pi_hat) - pi = (theta + gamma)(0.5 - pi).

## Data
Four WADA doping surveys of elite athletes (n = 354, 325, 915, 813). Access: not public.

## Methods
Control statement with known answer; gamma_hat = 2 x share wrong on control; moment estimator and MLE of pi with gamma fixed; one-sayer estimator; correction for athletes unaware of licence status using in/out comparison.

## Assumptions (as stated or clearly required)
Everyone knows the control answer; random responders answer all items randomly; random answering independent of item sensitivity; one-sayers do not affect the control; one-sayers and random responders disjoint; constant gamma and theta; SRS.

## Evaluation design
Simulation (10,000 samples, n = 5,000); application to four surveys.

## Key results (with numbers)
Simulation: moment estimator unbiased; MLE biased at the boundary; gamma estimator 3-20 times more efficient than Atsusaka-Stevenson. Application: ECWM fails fit in all surveys (G2 4.4-17.3); corrected prevalence 59-82 percent of the ECWM estimate (A: .166 to .098).

## Stated limitations
Control-answer knowledge untestable; constancy of gamma and theta; SRS; fixed question order; validity unknown without true prevalence.

## Stated future work
Validation studies with known prevalence; unambiguous control items; randomized order; Bayesian and multi-item designs.

## Claims and support
Random answering biases ECWM toward 0.5 | proof | Appendix A
Method gives unbiased pi | simulation | Sec. 4
Correction lowers doping estimates | application | Table 2

## Reader notes
[reader note] Text reports reduction range 18.2-25.9 percent but Table 2 implies up to 29.9. [reader note] Simulation shows bias when control error rate exceeds sensitive-item error rate; the correction is only as good as the equal-gamma assumption. [reader note] Combined model identified only with gamma fixed from outside.
