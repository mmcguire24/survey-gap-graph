# Agent c3, round 5: verification instead of assumption

## Ideas (ideas.json, lint 0 errors 0 warnings)
- **c3-1** Verify the control items, not the sensitive item. Record-verified control items (records of each
  respondent's innocuous answers, e.g. frame fields) remove the control-count variance that hides design effects.
  NoLiars and NoFalseConfessions held everywhere; the design effect is what is examined.
- **c3-2** With trait status verified (records, pre-treatment direct admission, or an impossible item) and NO
  design effect held, the Blair-Imai type shares read inside the verified stratum are per-stratum misreport
  profiles; ceiling-only, uniform and Li-capped liar/false-confession models become testable.

## Runs (results/)
| stamp | script | what |
|---|---|---|
| 20261213T213351731953Z-6241cc7a | validate_shim.py | simplex stand-in validated (see below) |
| 20261213T213506889033Z-d9e98b13 | c3_1_verified_controls.py | widths, variance factors, RIS16 MDE |
| 20261213T213539223583Z-3e9eb4fc | c3_1_sim.py | size/power by verification type |
| 20261213T213924147598Z-a9a99026 | c3_2_identification.py | RIS16 published share reproduced; engine = closed form |
| 20261213T213925414764Z-29aafd57 | c3_2_sim.py | size/power of profile tests |
| 20261213T213923534516Z-a73b50a7 | c3_2_real.py | ACCG admitters, AMJ list 4 |
`superseded_*` folders are earlier runs of the same scripts before fixes (kept, not cited). `make_ideas.py`
writes ideas.json from these files.

## Environment problem: scipy is not installed
The brief says numpy, scipy, pandas are installed; scipy is not (no python on the machine has it) and pip is
forbidden. The engine (`listlp.py`) imports `scipy.optimize.linprog`. I wrote a dense two-phase simplex with
Bland's rule in `c3/_shim/scipy/optimize.py`; `common.py` puts it on the path only when scipy is missing.
Validation (validate_shim.py): BI bounds collapse to the DiM on the 17 datasets with nonnegative BI shares
(max error 8e-16); type_ranges equal the BI closed form (1e-16); 200 random LPs equal brute-force vertex
enumeration (8e-15); RIS16 eps_min with the official truth = 0.0590 (LE.engine.ris16_design_effect_only: about 6%).
Chi-square tails: own regularized incomplete gamma in profile_tests.py. A refuter with scipy should re-run.

## Reproductions
- RIS16 Blair-Imai share 'truthful NO, control count 4' = -0.0306 (SE 0.0103) vs published -0.03 (SE 0.01). Reproduced.
- RIS16 eps demanded by the truth 0.059 vs earlier rounds' ~6%. Reproduced.
- NOT reproduced: the record for le-W1935171624 says the difference in means gives 43.8% NO; the counts in
  lists.json give 41.8%. Probably weighting or a different analysis sample; not used for any headline.

## Held-out question: lines stopped
1. ACCG ordinary items (1 nuclear, 2 transport, 5 CNN) as two-sided individual verification. Within direct-no
   respondents the list DiM is 0.05-0.32 and within direct-yes 0.70-1.05. Reading this needs either a design
   effect that differs by stratum or the direct answer not being the list's truth (verification error, i.e. a
   sensitive answer differing from truth). Any model separating the two relaxes the design effect together with
   misreporting of the sensitive item. Stopped; nothing reported from it.
2. Calibrating the design effect on the ordinary ACCG items (no liars plausible there) and transporting it to the
   sensitive items 3 and 4 to read the remainder as liars: this relaxes both for the sensitive items. Stopped.
3. In c3-2 the maintained-model check (0 <= m_y <= p_y) can reject; its rejection is reported only as "the
   maintained model (no design effect + exact verification) fails", never attributed. ACCG main list 1 is
   such a case (nominal p 0.045, Holm 0.45).
4. In c3-1 the records may disagree with the reported CONTROL count (rate rho); this is control-item error,
   not an answer to the sensitive item, and the sensitive answer is truthful in every DGP. Flagging it in case
   the holdout guard reads it otherwise.

## Hypotheses tried (including dropped)
- c3-1: variance ordering A (aggregate truth) > B (individual sensitive truth) > D (verified controls +
  aggregate) > E (both individual): kept. Width <= 2 eps - m_out: kept (LP-checked on 600 random instances).
  All-treated allocation when records are exact (doubles D's advantage): dropped from headlines, not like with
  like. Partial verification (k of J items): not computed (lead).
- c3-2: uniform-rate Wald on single strata with >= 10 control respondents: oversize 0.11 at n = 1000 (near-
  singular covariance via the sum constraint and a sparse stratum); >= 30: same; bottom-up pooling: size
  0.042-0.064 (kept). Li test is conservative (size <= 0.036). Ceiling test at ACCG law n = 3000: 0.064
  (MC SE 0.005), slightly high; noted.
- c3-2 on listsfirst ACCG respondents: not used, admission is post-treatment there (conditioning bias).
- A full-distribution version of Aronow et al.'s Placebo Test I among admitters (BI sandwich within admitters)
  was considered as a separate idea and dropped: it is the BI test on a subsample.
- One-sided aggregate benchmark (direct yes-share as a floor) giving a liar lower bound 1 - DiM/p_D under no
  design effect: dropped as known (LE.val2 direction rules, LE.f2t_b).

## Real-data findings, with multiplicity
- AMJ list 4 (impossible event, every respondent a verified non-holder; no design effect held): false
  confession rate rises with the control count (0.01, 0.01, 0.13, 0.47, 0.87); uniform rate rejected
  (W = 46.6, df 4, p = 1.8e-9; 4 tests on this list, survives Bonferroni); ceiling-only not rejected (p = 0.13,
  weak: gamma_3 = 0.47, SE 0.29). Unweighted. Consistent with LE.fp2.top_error_equivalence and
  LE.val2.amj14_false_confessions (whether AMJ14_1/2 in lists.json are the same survey as AMJ13 wave 2 I could
  not check from the folder).
- ACCG admitters (directsfirst only): 7 of 24 structure tests nominal p < 0.05; 2 survive Holm, both on main
  wave list 1, which also strains the maintained model. No evidence of liar structure; power at ~300 admitters
  is 0.15-0.73 by simulation, and items 3, 4 have only 31-55 admitters.

## Closest known work seen
Blair and Imai 2012 (type shares; ceiling/floor liars); Li 2019 (stratum liar cap); Aronow, Coppock, Crawford,
Green 2015 Placebo Test I (admitters, mean only); Kuhn and Vivyan (partition validation, mean rates); Chou, Imai,
Rosenfeld (GMM with known county prevalence); record le-W4363676797 (known population means of non-key items);
Petroczi et al. single sample count (known population prevalence of innocuous items); Corstange LISTIT and
control items asked directly; earlier-round LE.r3.truth_mean_shift, LE.val4.zsplit_identification, EST3.
OpenAlex semantic searches (2) and one web search found no individual-level record verification of control items.

## Would have wanted
Respondent-level validated turnout lists (Kuhn-Vivyan) to test the ceiling-liar model on a sensitive item with
real records; not in the folder.
