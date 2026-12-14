# Refuter r2: notes on b2 (B2-RI and B2-AV)

I read round4/b2 (ideas.json, NOTES.md, scripts, results), round4/sandbox and round4/seed, and nothing else. All runs
used `python3 -I` with bytecode writing off, through `runstamp.Run` into `work/results/`. b2's modules (b2lib, avlib) and
the pipeline modules were imported from their own folders, read only.

| Run | Script | Purpose |
|---|---|---|
| 20261213T212425729025Z-3aff7554 | kat.py | coding check; ict port vs published; first BI attempt (infeasible lists) |
| 20261213T212438205902Z-5d169b56 | kat2.py | BI shares on BI-feasible lists; Li 2019 vs hand formula |
| 20261213T212644948198Z-ee45e922 | ri_checks.py | real-data re-run; independent LCB; adversarial null; LCB coverage |
| 20261213T212742424153Z-d05d05ab | av_checks.py | e-process validity; E1 ratio vs power; GSD comparators; peeking |
| 20261213T212900976633Z-c55c4f18 | ri_power.py | power decomposition; placebo re-run; RIS16 monitoring |

## Known-answer tests: all passed (one could not be run)
- **Blair-Imai shares.** These equal the LP type ranges on AALL1, AALL2 and ACCG15_1 (error 1e-16). KCG97_1, RIS16 and AMJ14_1 could not be used, because the BI LP is infeasible there.
- **Li 2019.** Engine lambda equals the hand value 1 - q1[J+1]/q0[J] on AALL1 and AALL2. The lower bound equals the DiM.
- **Coding.** RIS16 engine counts equal the hand-mirrored raw counts, and the two codings' DiMs sum to 1.000.
- **m15_summary.csv and validate.py.** Both are absent, so this test was not run.
- **ict.test port vs published values.** KCG97_1 gives 0.0443 (published about 0.044) and RIS16 gives 0.0030 (published 0.003).
- **Schema.** lint_ideas.py on b2/ideas.json gives 0 errors and 0 warnings.

## B2-RI: survives_cut
- **Exactness.** The Prop RI-2 argument checks: U >= oc + ot - j, and the hypergeometric is monotone in U.
  - At an adversarial bounded null tight on J+1 cells at once (holders exactly at Y0>=1), exact Bonferroni rejects 0.0245. That is under 0.05 but above b2's "max null 0.018", which is only the maximum over its 36 cells.
  - The ict port rejects 0.054 at the same null.
- **RIS16 LCB of 3.** An independent linear-scan implementation agrees on all 32 lists, and the value is coding-invariant (RIS16_yes gives 3 on the inflation side).
  - Coverage is fine.
  - The bound is very loose: with 40 true movers it averages 4.6. So "3" does not contradict the plug-in 3.06%, and only its sign compares with the round-3 LCB. The headline already says the plug-in is not a comparator.
  - NoLiars and NoFalseConfessions are not needed for the "moved" reading. A list effect outside {0,1} requires a control-item change whatever the sensitive answer. This is a logical remark only; nothing was computed under relaxed assumptions.
- **Cut: "exactness costs power".** At the same Bonferroni structure, exactness costs 0.017 (0.125 vs a z-Bonferroni 0.142, in b2's own run). The larger part of the gap to ict.test (0.173) is the GMS/chi-bar-squared combination, not exactness.

## B2-AV: survives_cut (headline 1 refuted)
- **Validity holds.** The process is a supermartingale by construction. Empirically E1 and E2 reject 0.016-0.026 at adversarial nulls (a deterministic alternating sequence; a bounded null tight on J+1 cells; horizon 3N).
- **The 0.53 headline.** It reproduces as 0.52 but is an artefact of the power level.
  - 15 of 25 datasets have power of at least 0.99 at the fielded N, using selected datasets with the observed effect as the truth. There the fixed-n comparator is powered at 99.5%.
  - At equal 80% power, E[min(T, q80)]/n_fix has median 1.18, with 0 of 25 below 1 and a cap of 2.05 times fixed n. At 90% power the median is 0.91.
  - 5-look Pocock and O'Brien-Fleming designs at the same power get 0.78/0.80 (80%), 0.67/0.73 (90%) and 0.43/0.55 (99.5%), with a maximum of 1.03-1.25 times fixed n.
- **Peeking (24.4%).** A Brownian approximation reproduces it (23.9% mean, 39.3% max). It is Armitage's result, and a calibrated GSD also holds 5%.
- **E2 power.** The headline survives: on RIS16, E2 0.415, ict 0.83, exact 0.64.

## Feedback (coarse)
- B2-RI: survives_cut. The power gap is mainly the combination rule, not exactness.
- B2-AV: survives_cut. The expected-sample saving vanishes at a pre-set design power and against group-sequential designs.

## Memory or brief items
None.
