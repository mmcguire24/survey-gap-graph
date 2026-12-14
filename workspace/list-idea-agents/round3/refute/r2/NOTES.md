# Refuter r2: A2-1 (LCB for eps_min) and A2-2 (CIs for breakdown values)

Date 2026-12-13. Read only round3/a2, round3/sandbox, round3/seed. Work in `work/` (copies of a2's helpers;
`common.py` path fixed to round3). All runs with `python3 -I`. My scripts write JSON next to themselves
(`work/*.json`); I did not use runstamp for them. I did not re-run a2's `props.py` or `check_closed.py`, because
they call `listlp.min_design_effect(d)` with no assumptions, i.e. design effect, liars and false confessions all
relaxed together (the held-out combination). Every engine call of mine imposes [NoLiars, NoFalseConfessions].
For that reason I did not test A2-1's side claim that eps_min is the same without NoLiars / NoFalseConfessions;
its headlines should be read as conditional on DesignEffectTV + NoLiars + NoFalseConfessions.

## Known-answer tests (work/kat.py)
- Blair-Imai: type_ranges == blair_imai_shares on AALL1, AALL2, ACCG15_1 (<= 1.4e-16). RIS16, KCG97_1 and
  AMJ14_1 are refuted by BI (negative shares), so I used 3 BI-feasible lists.
- Li 2019 by hand (lambda = L/(L + q1(J+1)), L = min(q0(J) - q1(J+1), q1(J)); upper = sum min(h_y/(1-lambda),
  q0(y))) matches li2019 on AALL1 and AALL2 to 1e-6. m15_summary.csv and validate.py are not available.
- RIS16 engine = hand-mirrored raw; DiM(RIS16) + DiM(RIS16_yes) = 1.000000000. RIS16_yes is not in
  datasets() (31 keys). eps_min and its widened LCB are identical across the two codings.
- a2's 6 cited run stamps verify unchanged.

## Findings
A2-1 (verdict survives_cut)
- Exact form: greedy taut string = engine LP to 5e-9 on 2000 populations; two-gap form is a lower bound, strictly
  below in 74/2000, only at J >= 4 (an up-down-up path needs J >= 4). My counterexample: q0 = (0,.5,0,0,.5),
  q1 = (.2,0,.2,.4,0,.2): exact 0.6, two-gap 0.4. Survives.
- Coverage: no undercoverage for J >= 2 or eps_min > 0 (46 cells, 0.955-1.000). At J = 1 with both contrasts
  binding, max-t is exact rather than conservative and finite-sample coverage is 0.943 / 0.945 at R = 10000.
  Asymptotic validity stands; "conservative because of 2J simultaneity" is cut. DKW: 1.000 everywhere.
- Placebo and power: the fair comparator is the field's Blair-Imai Bonferroni test of eps_min = 0. Placebo:
  BI 6/620 vs widen 4/620, agreement 99.7%. Power on a2's DGMs (R = 300): F5 0.568 vs 0.571, F2 0.213 vs 0.212.
  The 41% naive-bootstrap rate is real but taken at the least-favourable null; it shows the bootstrap fails, not
  that the new bound detects better. Both headlines cut.
- Real data: only RIS16 > 0 (0.0049-0.0053 over seeds; 90% 0.0078); plug-in > 0 on 14; bootstrap on 6. Survives;
  BI-Bonferroni also rejects only RIS16.

A2-2 (verdict survives_cut)
- Real breakdown counts reproduce (25 / 23 / 11 / 19 / 9; medians 0.101 / 0.019). The 11 is seed-sensitive
  (12 in 3 of 10 seeds; LPS16_2 at 0.0194-0.0204).
- "Plug-in overstates about half the time": 0.5 is the baseline for any point estimate. Interior-b cells 0.59,
  b = 0 cells 0.89, b = inf cells 0. Cut to the boundary-bias statement.
- B = 60 in the bootstrap comparator lowers percentile coverage by 0.020 on average (paired against B = 400 in
  8 cells); it changes the "23 of 31 below nominal" count by about 1-2 only.
- Widened b-LCB and set coverage in 18 extra DGPs (J = 1, rare cells, unbalanced n): 0.935-1.000 for b, 0.956-0.996
  for the set. The single 0.935 (J = 1, b = 0, n 1000/100, R = 800) is at the MCSE edge, the same J = 1 effect as A2-1.
- Real bounds at eps = 0.02: widened L > 0.10 is 11 of 31, not 10 (the script counted only the 27 datasets with
  a non-empty plug-in set; RIS16's plug-in set is empty but its widened L is 0.225). Cut.

## Reduced reps (stated)
t_cov R = 1000; t_cov2 R = 2000; t_cov3 R = 10000; t_power R = 300 (a2 1000); t_bd R = 800; t_bootB R = 100 with
B = 400 and 200 sub-samples of 60.

## Files
work/kat.py, t_closed.py, t_cov.py, t_cov2.py, t_cov3.py, t_placebo.py, t_power.py, t_real.py, t_real2.py,
t_bd.py, t_bootB.py and their .json/.log outputs; verdicts.json.
