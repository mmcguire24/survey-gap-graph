# r4 refuter notes, round 5 (C5-HYB, C5-ADM, C6-1, C6-2)

Resumed run: work/ already held copies of the sandbox and the c5/c6 scripts (only the pipeline path changed). I
copied the current sandbox artefact_check.py (shared-seed fix) into work/sandbox, redirected the c6 scripts'
RES to work/c6/results (they wrote into c6/results by default), and ran everything with `python3 -I` through
runstamp.Run. scipy is installed now (c5 had none), so the engine checks c5 skipped were run.

Read: BRIEF.md, refuter brief, c5/ and c6/ ideas, NOTES, scripts and results, novelty/pwA and pwB verdicts,
refute/r1 (kat.py, runi.py, NOTES). Web: the visibility-factor review PMC6280069. Nothing else.

Held-out rule: no check relaxes the design effect and no liars together. C5-HYB's DGP draws R from the true trait
with known P(R=1|Z)=a+bZ, independent of the counts and arm; list answer Y1+Z. Confirmed.

## Known-answer tests (r4scripts/kat.py = r1's, stamp kat/results/20261214T123130994400Z-feb9c3d1): all pass.

## C5-HYB: survives_cut
- Re-runs identical (sim_hyb, real_accg, placebo_accg).
- r4scripts/c5_check.py: A engine eps_list=0 for D0-D3; eps_hyb by coupling LP equals c5's. B independent EM
  likelihood-ratio test: size 0.044-0.048, power 0.894 (D1 b=1 n=2000), 0.868 (D1 b=.75 n=4000),
  0.923/0.701 (D2), 0.717 (D3) - all within MCSE of c5's Wald. C real data own code.
- Real data uses directs-first only, so r2's post-treatment issue does not touch it. Nuclear rejection is
  admitter-driven (admitter-only p 0.0012); D=0 stratum adds about 5.7 of 22, including 2 treated non-admitters
  at J+1.
- Cut: H4's clause "the held assumptions themselves do not fit there" (a reading of infeasible cells is a
  statement about misreporting with the design effect relaxed). Counts may stay as a caveat.
- placebo_accg.py: one generator advanced across lists, no shared-seed bug. Its 0.0725 is noise: r4's own
  placebo (100 splits per list-wave) gives 0.034 / 0.052.
- full_null Wald reaches 0.0795 in one sparse crosswise cell (disclosed); 1/b^2 is rough (worse at b=0.5).

## C5-ADM: survives (only beyond c1-ADM checked)
- 10/10 reproduction re-run; sim re-run identical; spread kernel exactly mean-preserving.
- Holm over the 10 directs-first cells (valid family): still 1 of 10 (p 0.0006-0.0012; Holm <= 0.0125);
  ACCG mean test 0 of 10. Should be restated with that family.

## C6-1: survives
- Enumeration on a 5-node graph: dZ, A, AZ and tau identities exact.
- Independent SBM generator: tau-hat -> tau, ratio -> tau*delta.
- Closed-form RSE 0.815 vs simulated 0.825; n for RSE 0.25 = 21,247.
- Comparator: it is not Feehan-Salganik 2016's generalized estimator (which needs a hidden-population sample and
  can separate tau). It is the comparison-ratio method as published: the PMC6280069 review reads the NSUM/other
  ratio as the VF, the share who know. Its tau*delta limit is FS16's decomposition (known).
- Assumptions untested (built into every DGP, stated): exact d, symmetric ties, frame = population, no design
  effect from self-inclusion.

## C6-2: survives_cut
- Identity exact; invariance to visibility holds on an independent generator when visibility is unrelated to
  position and fails when tied (as the idea says).
- Cut H3: 1.0 vs 0.095 is mostly a precision gap. At equal SE (r4scripts/c6_equal_se.py) the direct test is
  0.18 vs 0.10 (n=5000) and 0.50 vs 0.17 (n=20000). Self-inclusion is less distorted, but both are oversized.
- The H1 direct-report gap is built in by the DGP (concealment only on the direct question), as stated.

## Memory note: none.
