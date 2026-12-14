# Round 4 second check (rerun B), C11-C20, 2026-12-14

Own code only (work/b1_claims.py, work/b3_claims.py; runs work/results/20261214T072906781695Z-c27dc1dd and
20261214T073021060978Z-9a80af78). Read: claims.json (C11-C20 statements), listdata.py, runstamp.py, b1/NOTES.md and
b3/ideas.json for definitions. No refuter script opened. Nothing relaxed: every model here keeps randomization, no
design effect, no liars, no false confessions. Total compute about 40 s.

- C11 confirmed: eps_int = 0 at J = 3, 4, 5 (the control law is uniform on 0..J; item correlation 1/3).
- C12 confirmed: 0.3224 = log t, t = -1 + sqrt(1/delta - 1); optimum (.15, .207, .286, .207, .15). Excess variance
  is concave in q, so for each eps it is a convex program; bisection on eps. The overdispersion constraint is slack.
- C13 confirmed as the one-sided 5th percentile: 1.747, 1.260, 1.387, 1.521, 1.873 (sd of one 4000-draw run 0.001-0.0024;
  RTF10 1.873 vs claimed 1.88 is within single-run rounding). Two-sided 2.5th percentile: 1.73, 1.25, 1.37, 1.51, 1.85.
- C14 confirmed: -log(6/16) = 0.981.
- C15 confirmed: totals match; u(0,0) = -0.05; the nonnegative-joint LP is infeasible.
- C16 confirmed on the rate: 233 of 1303 in my 2000-draw run; 20000 draws give 0.1749 +- 0.0034 infeasible among
  valid vs claimed 0.1755. Valid share 0.642 +- 0.003 vs claimed 0.664 (2.0 SE), so the exact counts are seed or
  detail dependent. Reading used: a uniformly random cell of the 32-cell (Z, C_A, C_B) joint lowered, then divided by the sum.
- C17 confirmed: full rank 2J+2, max error 1.9e-15, no holder-only report in either arm. Neither arm alone identifies pi.
- C18 confirmed: median 1.320, range 1.051-1.563, 31 of 31 above 1 (Fisher information, engine coordinates, grid 0.01).
- C19 confirmed: 2 of 18 (ACCG15_1, ACCG15_2).
- C20 partly: equal-variance values exact (0.729, 0.466). Real 0.743, 0.745, 0.750 are ratios of total variance (both
  items), not per item; per-item ratios are 0.739/0.747 (AALL), 0.771/0.722 (KCG97), 0.746/0.754 (MPY14).

Files: results.json; work/*.py; work/results/<stamp>/ (b1_claims.json, b3_claims.json, manifest.json).
