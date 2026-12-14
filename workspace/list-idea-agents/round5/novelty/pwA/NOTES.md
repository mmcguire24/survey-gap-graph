# Prior-work agent A, round 5 (2026-12-14)

Inputs read: novelty/restatements_with_known_check.json (14 ideas), pipeline/briefs/prior_work_agent.md,
pipeline/mechanisms.json (the brief's path said briefs/mechanisms.json; the file sits one level up in pipeline/),
seed/prior_work.json, seed/known_results.json. Nothing else under /mnt/project-files was opened; no git repositories.

Tools: OpenAlex (semantic, keyword, full-text keyword, resolve_references, get_work), web search, WebFetch,
alphaXiv discover. About 3-4 searches per idea; shared searches are listed under each idea they served.

## Verdicts (one line each)
- c1-SPILL: not found (components partly known: Transue et al. 2009; Freeman 1989 / Kahan 2013 pretest-vs-bias; seed LE.r3.*). Overlaps c4-1.
- c1-DIR: partly_known (Blair-Imai 2012 Sec. 3.1.1); contradicts/restricts seed LE.exp2.single_list_detects_deflation_only.
- c1-ADM: partly_known (ACCG 2015 Placebo Test I, distributional test mentioned in words). Overlaps C5-ADM.
- C5-ADM: partly_known (ACCG 2015; Fisher randomization tests; TV share as Kwon-Roth). Overlaps c1-ADM.
- c2-1: partly_known (Riambau-Ostwald 2021; KdJ-Nickerson 2014; Rogan-Gladen two-point form); last sentence repeats seed LE.des5.placebo_silent_failure.
- c2-2: partly_known; AMJ part repeats seed LE.val2.amj14_false_confessions and Ahlquist 2018 Sec. 3.
- c3-1: partly_known (Quatember 2023 aggregate register means); individual record verification of control items not found.
- c3-2: partly_known (Kuhn-Vivyan 2022 partition validation; BI 2012 type shares).
- c4-1: partly_known (seed LE.r3.factorial_*; Kahan 2013; negative controls). Overlaps c1-SPILL.
- c4-2: partly_known (independent vs correlated assignment is standard: Transue 2009, Tang 2010, aliasing/crossover).
- c4-3: partly_known (regression adjustment Lin 2013/Lu 2016; RR association by covariance, Fox-Tracy 1984, Kraemer 1980).
- C5-HYB: partly_known by components (ACCG 2015, known-device inversion, TV coupling); the design itself not found.
- C6-1: partly_known (Feehan-Salganik 2016 reporting identity and tau x delta decomposition); randomized self-inclusion not found.
- C6-2: partly_known (ARD mixing with observed ego: DiPrete 2011, McCormick 2010, Krivitsky-Morris 2017; seed LE.ei1.r_identified_under_bi).

## Overlaps between ideas
- c1-SPILL and c4-1: same decomposition of the factorial joint-prevalence bias (one-way additive spillover harmless;
  bias = E[(first count) x differential shift]). c1-SPILL adds the rho detectability ratio; c4-1 adds the
  two-directional product term, LP bounds per class and reverse-order negative controls.
- c1-ADM and C5-ADM: same shift-by-one permutation test among direct admitters. c1-ADM adds the denier BI inequalities
  and the sharpness of the conjunction; C5-ADM adds the TV admitter design-effect share and mean-preserving blindness.
- Also close: c2-1 and c2-2 (same placebo/known-truth arms; c2-2's gamma is c2-1's bias factor); c4-1 and c4-3
  (c4-3's centred contrast is c4-1 (iv)); C6-1 and C6-2 share the self-inclusion design.

## Must-search coverage and gaps
- Read in part: Blair-Imai 2012 (Sec. 3.1), ACCG 2015 (placebo tests), Riambau-Ostwald 2021, Ahlquist 2018 (Sec. 3),
  Kuhn-Vivyan 2022 (accepted manuscript), Quatember 2023, Feehan-Salganik 2016.
- Handbooks: Chaudhuri-Christofides 2013 contents only (chapter list; ICT chapters not read). Molinari 2020, Manski 2003,
  Tamer 2010, Kline-Tamer 2023, Fox 2016, Chaudhuri 2016, Tian-Tang 2014, Handbook of Statistics vol. 34 not opened in
  this run; their mechanisms (misclassification, exclusion violation, contaminated data) were searched by other-field
  names instead. A second agent should check Chaudhuri-Christofides 2013 ch. 3/6 and Tian-Tang 2014 for c2-1-type
  three-sample ICT variants with known items and for c3-1-type designs with known innocuous answers.
- Not read beyond metadata: Kiewiet de Jonge-Nickerson 2014 (closed), Freeman 1989, Fox-Tracy 1984, Kraemer 1980, Lu 2016.
- Lee-Sedory-Singh 2013 (crossed RR for joint proportions) did not resolve in OpenAlex; seed record used.
- The prior_work/registry.json + make_prior_work.py step of the brief was not run: this agent may write only in pwA/.
  new_works.json holds the records to add.
