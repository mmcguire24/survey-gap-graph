# Round 4 second check (rerun A), 2026-12-14

Own code only (work/). I did not open any refuter script. I also did not open the other rerun folder (rerun/work).
What I read:
- sandbox: listlp.py, listdata.py, runstamp.py, artefact_check.py;
- for definitions only: b2 NOTES, the sim_ri.py docstring and DGMs, the avlib.py E1 definition, and av_real's claim and n_fixed definitions;
- b4 NOTES, bayeslib/s3_helpers (Bonferroni type-share test, BI projection) and the MaxDisplacement definition;
- the R list::ict.test source (GitHub), for the ict port.

Rules followed:
- Every bound that relaxes the design effect passes NoLiars() and NoFalseConfessions().
- No bound relaxes the design effect and liars together.
- Placebo splits use independent seeds per dataset (SeedSequence.spawn), not artefact_check.placebo_split.

Ict port check: KCG97_1 gives 0.0443 and RIS16 gives 0.0030, matching the published values.

## Results
- **C1: partly.**
  - My values (exact Bonferroni / z Bonferroni / ict) are 0.122 / 0.144 / 0.175 at seed 41 and 0.131 / 0.150 / 0.184 at seed 42.
  - b2's file has 0.125 / 0.142 / 0.173. The levels agree within the population-redraw spread, which is about 0.005-0.009. The assignment MCSE is 0.0008.
  - The mean is over 108 alternative cells, not 81.
  - Exactness accounts for 0.023 of a 0.053 gap (seed 41) and 0.019 of 0.0525 (seed 42). The claim says 0.017 of 0.048. The picture is the same (about 35-45% of the gap), but each figure comes from a single run.
  - r2's reduced grid is not defined in the statement, so I did not check it.
- **C2: yes.**
  - Engine-coordinate quota population: 0.0211 and 0.0218 (20000 assignments each, MCSE 0.001).
  - Other population draws and the raw coordinate give 0.020-0.025.
  - Every variant is above 0.018 and below 0.05. The claimed 0.0245 sits at the high end of this range.
- **C3: yes.**
  - Median 1.159 (MCSE 0.015), range 1.07-1.50, 0 of 25 below 1.
  - The claim says about 1.18, range 1.02-1.40. My maximum is ACCG15_1 at 1.50 (SE 0.04).
- **C4: yes.** Computed by numerical integration, so there is no Monte Carlo error.
  - At 99.5% power: Pocock 0.426, OBF 0.550.
  - At 80% power: Pocock 0.787 and OBF 0.801. The Pocock value rounds to 0.79, not the stated 0.78.
- **C5: yes.** 1.652 (bootstrap SE 0.031, 400 laws). eps is exactly 0.05 on these laws.
- **C6: yes.** 12 of 31, max 11.51. This is an exact LP, so it is an exact match. The closed-form W1min equals the LP minimum of E|Y1-Y0| to within 2e-16.
- **C7: yes.** 0.591 (MCSE 0.016) vs 0.62. The gap is 1.9 of my MCSE, about 1.3 SE once the claim's own error is included.
- **C8: yes.** 0.363 (MCSE 0.027) at J = 4. For comparison: 0.25 at J = 3, 0.31 over all splits.
- **C9: yes, but fragile.**
  - At R = 10000: placebo q95 is 0.9962 (SE 0.0005). RIS16 scores 0.9992; the next datasets are GLYNN13 at 0.9940 and AMJ14_1 at 0.9938. So 1 of 31 is RIS16, as claimed.
  - At R = 1000, my run gave a threshold of 0.998 and RIS16 at 0.996, so 0 of 31. The stated 0.9978 is an R = 1000 value.
- **C10: yes.** 0.0177 (MCSE 0.0053) vs 0.024.

## Files
- results.json
- work/ scripts:
  - c1_c2_ri.py and ictport.py
  - c3_av.py
  - c4_gsd.py
  - c5_c6_tv.py
  - c7_c10_gk.py
  - c9_refine.py
  - common.py
- work/results/ run folders: one per script, plus a second-seed run for C1/C2.
