# r3 refuter NOTES: B3-1 and B3-2 (round 4)

Read only round4/b3, round4/sandbox, refute/r3 and refute/r4 (format example). Wrote only under refute/r3/.
Nothing installed. Scripts run with `python3 -I` through `runstamp.Run`; results in work/results/<stamp>/.
This pass finished an earlier r3 run that was cut off: I checked and reused its scripts and runs, and added
only work/b3_final.py (run 20261214T072444070254Z-2a7925a6; the 072439 run is a failed first attempt, superseded).
Empty or manifest-less runs (20261213T212847*, the channels.py copy 20261214T022956508249Z) were stopped early.

## Held-out rule
No design-effect relaxation in B3-1 checks. In B3-2 only the AB-cell design effect is relaxed (b32_refute F4,
b32_more G4), with NoLiars and NoFalseConfessions kept and no contamination, misclassification or arbitrary answers.

## Known answers: pass (ka.py): BI shares, Li 2019 vs hand, RIS16 coding sum 1, HM09 mirror.
m15_summary.csv and validate.py are not in the sandbox. b3's own scripts re-run identically in a copy.

## B3-1: survives_cut
- Theorem 1 counts (5892, 3348, 19156) reproduced; Theorem 1 is Scheffe's estimability criterion.
- Closed forms match LP; frontier exp(-J eps) holds in a joint search over control law and pi (J = 2..5).
  The width depends on pi for J >= 3, so b3's pi = 0.3 search alone was incomplete.
- Cut: with two treated arms (top merge + cyclic) prevalence is identified by randomization alone with no
  holder-only report (exact recovery to 5e-15). At equal assumptions that design costs variance (x1.32 median,
  1.05-1.56, 31 of 31) rather than width. So "only Poisson or a randomizer escapes" and "price = P(Y0=J)" are
  single-treated-arm statements.
- Cut: the cyclic merge is cheaper in 2 of 18 datasets where both LPs are feasible. 7 of b3's 9 have an infeasible
  top-merge LP. Placebo (pi = 0, independent seeds per list, not artefact_check's shared seed): 56 of 310.
- Equivalence with BI ceiling liars holds on top-merged data (18 of 18), not on the fielded list (17 of 17 narrower).

## B3-2: survives_cut
- All numbers reproduce: closed forms, real gains 1.13-1.34 (bootstrap never below 1), 50/50 efficiency 0.967,
  MC variance ratio, and AB-cell bias and detection (independent MC). The core design is Raghavarao-Federer 1979.
- Cut: the gain needs NoDesignEffect in multi-item cells. At equal slack with Blair-Imai the factorial is worse:
  0.729 at K = 2, 0.743-0.750 on the three studies. The interaction check's power equals 1 - main-effect
  coverage (about 0.21-0.25 at a 10% deflation, n = 1800; about 9700 needed for 80%).

## Possible memory note for the main session
None about the user.
