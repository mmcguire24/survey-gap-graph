# r4 refuter NOTES: b4-OT1 and b4-RB1

Read only: round4/b4, round4/sandbox, round4/seed. Wrote only under refute/r4/. Nothing installed. No web
search was needed. Every script runs with `python3 -I` through `runstamp.Run` (results in work/results/<stamp>/).

## Held-out rule
Every design-effect computation keeps NoLiars and NoFalseConfessions: the r4 coupling LP (work/common.py) has
no liar or false-confessor types at all (treated report = Y1 + Z). One exception, asked for in the task's
known-answer step: the Li 2019 check relaxes no liars with NoDesignEffect and NoFalseConfessions kept, so the
design effect and liars are never relaxed together.

## Known-answer tests (k1, 20261213T212544840713Z-0cf310ac): all pass
- Blair-Imai shares (AALL1, HM09, BIL14, ACCG15_1): engine LP = closed form = hand formula (1e-16).
- Li 2019 (HM09, FGMR16_2, BIL14): engine = hand formula (lambda = 1 - q1(J+1)/q0(J); upper = sum_y
  min(t_y / (1 - lambda), q0(y)); lower = DiM), to 1e-15.
- bounds/data/m15_summary.csv and bounds/validate.py are absent from the sandbox: not run.
- Coding: 'no' lists load as the hand mirror; DiM(RIS16) + DiM(RIS16_yes) = 1. All assumptions are in
  engine coordinates.

## b4-OT1: survives
1. Closed form (o1). The formula typed from ideas.json matches an independent coupling LP on 31 datasets, on 600
   random laws with J = 1..6, and on 24 edge cases. W1min equals (W1(q0,q1) + W1(q0+1,q1) - 1)/2 and the sum of
   negative BI shares. The one random mismatch is at w = W1min exactly with a cell below 1e-7 (solver tolerance).
2. W1 vs mean shift (o2, c1): reproduced (20 of 31, 0.096 vs 0.104, 17 with W1min = 0, 1 with V_up > 0, shifts
   = 2V). Units are consistent: both budgets are in items. The 11 narrower datasets are plug-in noise cases.
3. TV ratio (o2, o3, r2, c1): 2.82 reproduced; Disp(2) keeps 70% of the TV width. Two parts are cut:
   - "property of the TV restriction, not of the lists". On random laws the median is 1.7-3.7 depending on
     spread and J. Placebo splits reuse the lists' own control laws, so they cannot test this.
   - "bounded above by about J for small eps". 12 of 31 datasets exceed J at slack 0.01 (max 11.5), and 37 of
     93 placebo splits do at 0.05.
   - Units: TV(eps) vs TV(eps) + one-item moves is fair, since both budgets are shares of respondents. Reading
     the result as TV(eps) vs W1(eps) is not (units.same_scale raises UnitError). The unit-consistent form is
     that TV(eps) is as wide as W1(about 2.8 eps). compare.implies gives W1(b) => TV(b) => W1(J b).

## b4-RB1: survives, headline 2 refuted
1. Coverage (r1): 0.816 / 0.885 / 0.901 reproduced with my own GK region (exact shortest region), with GLYNN13
   at 0.355 and AMJ14_2 at 0.01. Corrections:
   - The K DGM builds in the "real lists sit at kinks" claim: it puts zeros wherever plug-in shares are negative.
   - Under-coverage also occurs without exact zeros: BIL14 covers 0.525 at w = 0.
   - Only the nominal level is equal: Bonferroni actually covers 0.995 or more.
   - 14 datasets have a kink zero, not 15: ACCG15_1's zero is the edge share q1(0).
2. Gamma law: refuted. Per-list rates are not a function of m:
   - m = 3: AMJ14_1 0.62 and AMJ14_2 0.28, against a formula value of 0.42.
   - m = 0: rates up to 0.15, against 0.
   - Placebo (m = J): 0.28 / 0.33, against 0.42 / 0.65.
   - The pooled match comes from averaging two lists per m.
3. Real data and placebo (r1, r2): the numbers reproduce, but the 6 vs 1 comparison is not at equal level. With
   GK's threshold calibrated to a 5% placebo rate, it flags 1 of 31 (RIS16), the same as Bonferroni.

## Pipeline issues found (sandbox code, not b4's)
- artefact_check.placebo_split: splits that share a seed are not independent across lists. The shuffle of
  count-sorted respondents is skewed the same way in most lists: seed 102 gives a lower first half in 27 of 31
  lists. As a result, Bonferroni's placebo rate is 26% at seed 100 and 0 at seeds 102-104, and 5.8% pooled
  versus 2.4% on 620 independent splits. Any "k% of placebo splits" figure that uses seeds shared across lists
  should be re-run.
- units.same_scale: the UnitError message swaps the two names ("DesignEffectTV is in items").
- lint_ideas.py: 1 warning on OT1 headline 2 (the comparator budget is in items, the width in respondents). The
  headline states this, so it is not an error.

## Scripts (work/)
common.py (coupling LP), k1_known_answer.py, o1_closed_vs_lp.py, o2_mean_tv.py, o3_ratio_random.py,
c1_compare_units.py, r1_gk.py, r1_lib.py (a copy of r1's functions, used by r2), r2_placebo_indep.py,
write_verdicts.py.

## For memory (from this run)
None about the user.
