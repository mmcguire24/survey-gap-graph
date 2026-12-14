# r3 notes (round 5, ideas c4-1, c4-2, c4-3)

Read only round5/ (BRIEF, c4/, novelty/ verdicts for context, refute/r1 KAT code and verdicts, refute/r2 verdict on
ACCG direct answers), plus a web search of the ACCG 2015 PDF and the AMJ/Ahlquist papers for list order.
Held-out rule kept: every model keeps no liars and no false confessions; only cross-list spillover varies.

## Known-answer tests (all pass)
work/r3scripts/kat.py (adapted from r1), stamp 20261214T123125774119Z-6b86eda4: Blair-Imai 17 feasible within 1e-7;
RIS16 mirror error 0, engine DiMs 0.4184 + 0.5816 = 1; Li 2019 hand formula within 1e-6 (validate.py and
m15_summary.csv are not in the sandbox, so the hand formula was used).

## Re-runs
All five c4 scripts copied to work/c4scripts (c4common.py RESULTS pointed at work/c4/results), run with python3 -I.
Every number in c4/ideas.json reproduces exactly (same script hashes, same seeds). Small aside: c4_1_real's listdata
cross-check fails for lists 2-5 by one respondent per list (file vs listdata aggregate); no headline depends on it.

## Independent code
work/r3scripts/r3_indep.py (stamp 20261214T123544851158Z-ce34be54): identities (i), (iii); power of three
spillover checks under c4's DGPs; c4-3 raw, centred and optimal control-variate estimators (sim and ACCG); ACCG
direct-order; AMJ order tests. work/r3scripts/amj_ident_full.py (stamp 20261214T123437361063Z-4ef88f38):
identification in AMJ's design from all 16 arm-by-order means instead of the 8 DiMs.

## Verdict-flipping numbers (for a second agent to re-run)
1. c4-1 H3: `python3 -I work/r3scripts/r3_indep.py`, key check_power_n2000. Statement: in c4's D2 (arm-interacting
   spillover, raw bias -0.094) at n=2000, the control-cell main, pooled and interaction checks reject at 0.049,
   0.052, 0.068; in D1 (harmless additive) the main check rejects at 1.00. So ACCG's 'no spillover' cannot vouch for
   the joint estimates. Consistent with refute/r1 on c1-SPILL.
2. c4-2 H2: `python3 -I work/r3scripts/amj_ident_full.py`, key R1.all_means. Statement: with all arm-by-order means,
   p1, p3 and 9 of 10 spillovers are identified under R1 (11 of 13), not 3 of 13; p2 still not identified; the
   identifying combinations for p1 and p3 remain the first-position DiMs.
3. c4-3 H4: r3_indep.json accg_joint.main_34. Statement: centred estimate 0.195 > min(p3=0.089, p4=0.135); the
   association upper Frechet limit is 0.077 (main), 0.063 (replication), below the reported CI upper ends 0.40/0.25.

## Other findings
- c4-3's centred estimator = raw - mB*IC[Y_A] - mA*IC[Y_B] exactly; optimal control-variate coefficients give SE
  0.0704 vs 0.0705: it is the generic regression/control-variate adjustment (prior-work agents: Lin 2013, Lu 2016),
  near optimal already. Like with like otherwise (same estimand, data, assumptions).
- c4-1 LP: the 1.2-1.3% breakdown is the strongest-association scenario; weaker ones break at 0.2-0.3%, with the
  general and interaction budgets equal in every scenario (supports the headline's point).
- List order: the ACCG 2015 paper describes only the direct/list block order (Study A/B), not list order within the
  block; AMJ/Ahlquist papers found do not state within-block order. Both c4 order assumptions remain unverified.
- refute/r2's post-treatment direct answers: no c4 number uses direct answers (only the randomized block order and
  directsfirst as Study A/B in the reproduction), so it does not affect c4.
