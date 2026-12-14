# r1 refuter notes, round 5 (c1-SPILL, c1-DIR, c1-ADM)

Resumed run. Reused work/ copies (c1 scripts, sandbox, seed). All scripts run with `python3 -I`; c1 scripts through
work/r1scripts/runi.py (adds the script folder to sys.path, then runpy), so common.py resolves R5 = work/ and
RESULTS = work/c1/results. Held-out rule: every check relaxes only one assumption (design effect for DIR and ADM,
cross-list spillover for SPILL) and holds no liars and no false confessions.

## Known-answer tests (work/r1scripts/kat.py)
- First run (20261214T024031918618Z-7f9bd209) "failed" the coding check: my check compared raw-coordinate
  differences in means, which are identical for RIS16 and RIS16_yes by construction. Fixed to engine coordinates.
- Re-run 20261214T122300388381Z-feb9c3d1: Blair-Imai pass (17 feasible, error < 1e-7; 14 infeasible have a negative
  closed-form share); coding pass (mirror error 0; engine DiMs 0.4184 + 0.5816 = 1); Li 2019 pass (bounds/validate.py
  and m15_summary.csv are absent, so checked against the hand formula on the 17 feasible datasets, within 1e-6).

## c1-DIR: survives
- dir_check.py: closed-form thresholds (my first v=0 down formula was wrong; caught by the t +- 1e-6 check, fixed,
  stamp 20261214T122411995348Z-e17be51d). Raw: 0.632 up vs 0.091 down, 23/31, 7 of 8 exceptions share > 0.5:
  identical to c1. Engine coordinates: 0.660 vs 0.074, 28/31.
- Mover types (J=4, pi=.2): non-holders up one and holders down one are invisible (violation exactly 0); holders up
  one violates the up family (0.0073); non-holders down violates the down family.
- field_direction.py re-run identical. RIS16's nominal "up" (raw) is a down-family signal in engine coordinates.
- Stored result LE.exp2.single_list_detects_deflation_only: contradicted in substance, not only wording (examples
  violate in any coordinate). Proposed text in verdicts.json.

## c1-SPILL: survives_cut
- Closed form re-derived by hand; n=4e6 Monte Carlo agrees (spill_check.py, 20261214T122629281838Z-c955c8ed).
- Cut: the usual pooled check (effect of T_k on Y_j pooled over T_j) has the same noncentrality as the interaction
  test against interaction spillover (signal 0.5 E[B], SE half as large): power 0.304 vs 0.306 (r1), 0.327 vs 0.312
  (c1's own sim). Against two-way additive spillover only the pooled test has power. On ACCG the pooled check's
  detectability ratio is 0.986x rho (median). So "the usual check targets the harmless form" is wrong as a claim
  about which test to use; rho describes any of the checks.
- real_spill.py and spill_theory.py re-run identical (spill_theory read c1's stamped sim_spill.json, copied into
  work/c1/results; the full permutation sim was not re-run, replaced by my independent z-test sim).
- Overlap with c4-1: same decomposition and same null on ACCG; numbers consistent.

## c1-ADM: survives
- adm_check.py (DGP from the plan text): spread 0.405/0.443 vs 0.054; inflation 0.41 vs 0.538; size ok.
- adm_denier_z.py: a z-Bonferroni denier test is as weak (0.208 vs 0.185); oracle single-v ceiling 0.51.
- adm_real_check.py: nuclear main/directs-first p 0.00073 (B=200000), Holm <= 0.015; replication 0.167. M4 (the
  planned test) also 1 of 20 after Holm, so no selection among variants.
- Overlap with C5-ADM: same result, same flagged cell, agreeing p-values.
- Not checked: the Appendix C published values themselves (taken from c1's script; not re-fetched).
- Not run: artefact_check.py (no positive cross-list pattern is claimed; the real-data results are nulls from exact
  randomization tests) and compare.py (no nesting claim).
