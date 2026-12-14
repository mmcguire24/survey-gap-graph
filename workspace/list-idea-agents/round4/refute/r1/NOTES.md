# r1 refuter NOTES (round 4): B1-PRIV, B1-SHAPE, B1-DBL

I read only round4/b1, round4/sandbox, round4/seed, round4/refute/r1 and the r4 example, and wrote only under
refute/r1/. Nothing was installed and there was no literature search. Every script ran with `python3 -I` through
`runstamp.Run`, with results in work/results/<stamp>/.

This is a resumed run. The earlier r1 run was cut off by a usage limit. I checked and kept its finished runs:
kat (db270b22), priv_check (b0fc258d), priv_check2 (ee4e7e46), shape_check (1397c286) and dbl_check2 (b29ec9cc).
Two run folders are empty because those runs died: 156c0ed7 and 09949104 (shape_check2). I trimmed
shape_check2's size check to 50 reps on 6 arms and re-ran it as bc2fcb39. 20261213T212349851335Z-85cd2567 is an
earlier kat run and is superseded.

## Held-out rule
- B1-PRIV and B1-SHAPE use only control arms (and, for treated arms, a Poisson-binomial fit), so no list
  assumption is relaxed.
- B1-DBL keeps NoDesignEffect, NoLiars and NoFalseConfessions in both lists.
- Li 2019 (known-answer test only) relaxes liars and keeps NoDesignEffect and NoFalseConfessions.
- At no point were the design effect and liars, or contamination, misclassification or arbitrary answering,
  relaxed together.

## Known-answer tests (kat db270b22): pass
- Blair-Imai: engine = closed form to 1e-16. GLYNN13 refutes Blair-Imai.
- Li 2019: engine = hand formula on Coppock17 and GKN15. AMJ14_1 is correctly infeasible.
- RIS16 coding: the mirror is exact, and DiM + DiM_yes = 1.
- m15_summary.csv and validate.py are absent from the sandbox, so not run. BCM Table 4 is not used by b1.

## Counting
Control-arm counts are over 28 distinct control arms (first key of each shared arm). Treated-arm counts are
over 31 datasets.

## Placebo nulls
For these control-arm-only shape tests, placebo splits are not a valid null: half of a control arm has the
same law as the whole. I used parametric draws from each arm's fitted null law instead, with an independent
seed per arm (crc32 of key|tag). This also avoids the known placebo_split shared-seed bug.

## B1-PRIV: survives_cut
- What reproduces:
  - Theorem (min eps_int over Poisson-binomial = log J, only at p = 1/2; J = 2..8).
  - Frontier costs: J=4 0.33-0.66, J=5 0.38-0.65, J=3 equality for delta <= 1/8.
  - Audit: 5 of 28 at 95%, 8 of 28 at the point estimate.
  - Size at Bin(J,1/2): max 0.67%.
- Refuted wording 1: "negatively dependent items are necessary". Above delta = 2^-J, certified positively
  dependent laws beat the PB frontier (J=4, delta 0.15: 0.32 vs 1.39) and reach 0. The flat law that b1 itself
  cites is positively dependent. All five flagged arms are overdispersed (variance-ratio lower 95% bound
  1.26-1.88). The "necessary" claim holds only for delta <= 2^-J, where no certified positively dependent law
  beat PB on the grid.
- Refuted wording 2: "independent within respondents". Within-respondent independence allows mixtures, which
  cover every law; e.g. items i.i.d. Bernoulli(U) with U uniform give eps_int = 0. The theorem and audit concern
  population-level independence (Poisson-binomial). The audit shows "not population-level independent", not
  "dependent within respondent".

## B1-SHAPE: survives_cut
- What reproduces with my own NPMLE and PB fits:
  - Cone rejected: 12 of 28 (also with the certified lower-bound LR).
  - PB rejected: 14 of 28. At least one rejected: 21 of 28.
  - Treated arms: 21 of 31.
  - Variance-ratio CI below 1: 11 of 28.
  - Size: at 0.05/28, 0 of 150 (cone) and 1 of 150 (PB, KCG97_1); at 0.05, 0-2%.
- Cut: "any exchangeable-items model". A fixed count of 2 out of 4 exchangeable items is outside the cone (KL
  0.98 per respondent). Urn draws of 4 from N are outside it for every finite N. With "conditionally i.i.d. items
  given respondent characteristics" (which includes infinitely exchangeable items) the cone claim holds by
  definition. The dispersion pattern across lists is true by construction, not an empirical finding.

## B1-DBL: survives_cut
- What reproduces (own design matrix and least squares):
  - Identification: 36 of 36 cases.
  - Equality restrictions: J_A + J_B + 1, matching the total contrasts, 36 of 36.
- Refuted: "its only testable implication". A J_A = J_B = 1 table pair meets every equality, yet the recursion
  gives u(0,0) = -0.05, so no nonnegative joint law produces it. In the random check, 233 of 1328 valid,
  equality-satisfying pairs (J = 3, 3) have no nonnegative joint. Nonnegativity adds inequality restrictions.
- conditional_on should add "no cross-list design effect" (not computed).
- Possible overlap with round 1 DES2: it cannot be settled from the title alone.

## Not done
The brief asks a second agent to re-run each flip number from its statement alone before the verdict stands.
I have no tool to start one, so every flip number in verdicts.json is pending that re-run. Each statement is
written to be re-runnable without this file.
