# r1 refuter notes (A1-VPICT, A1-FACT)

Copy: `work/` holds a copy of the sandbox and of a1's two scripts; all runs used `python3 -I` through runstamp.Run.
Runs that count: `work/r1/results/20261213T191148853257Z-5f8f7871` (known-answer tests),
`...191537121592Z-6633c3ce` (VPICT checks), `...192053086832Z-1e050ba7` (FACT checks); a1 re-runs in `work/a1/results/`
reproduce both original result files exactly. Superseded: `...191425898589Z-7aa9e8a6` (my own harness had an
off-by-one padding bug, 400/400 "disagree" was mine, and its semiparametric MLE was unconstrained); two runs that
stopped with errors before saving.

Known-answer tests: Blair-Imai (3 lists), Li 2019 vs hand formula (2 lists), RIS16/RIS16_yes coding all pass.
m15_summary.csv / validate.py are not in the sandbox, so that test was skipped.

Verdicts
- A1-VPICT: survives_cut. H1 (sharp theta set) and H2 (kappa curve) survive independent LPs. H3 cut: the
  multiplier is 1.7 to 3.0, not 1.6 to 2.6, and n is an asymptotic Wald figure at the alternative variance; the
  paper did state pi = 0.2 for its power study. H4 cut: the plug-in misfit 0.083 is ordinary sampling noise
  (22% of parametric-bootstrap samples are worse); the conclusion that theta rides on the Poisson shape holds
  for another reason (semiparametric profile likelihood of theta flat on [0, 1]; pi stays near 0.17).
- A1-FACT: survives. Identity checked on arbitrary tables; widths, sign counts and spillover breakdown all
  reproduced by independently coded LPs. Sign counts for S/O/M come only from the r = +-1 couplings.

Paper check: Tang et al. 2025 (UHRA PDF) read through the web fetch tool (direct download was refused by the
network). a1's Table 3 alignment is the one that reproduces the printed MLE; the other reading gives
(0.36, 0.31, 2.03). Blind-test rule kept: no design-effect + liars joint relaxation computed or discussed.
