# r3 refuter notes (round 3; ideas A3-1 and A3-2 parts i-ii)

Read only refute/a3_view, sandbox/, seed/ (seed only for the LE.des4 / LE.engine entries). One web lookup:
Chou-Imai-Rosenfeld (Imai's site, auxiliary.pdf) for the RIS16 treated item wording ("voted yes on the
personhood initiative"). Every LP keeps NoLiars and NoFalseConfessions (types with w = 0 only). No
contamination shares or mixture bounds computed; no bound with the design effect and liars/false confessions
relaxed together.

## Known-answer tests (work/known.py, run work/results/20261213T191259062985Z-dc3da1ec)
- Blair-Imai: type_ranges = blair_imai_shares on AALL1, AALL2, ACCG15_1 (<= 1.4e-16). RIS16 is BI-refuted;
  its most negative BI share is -0.0306 = -eps_min_counts (consistent).
- Li 2019 by hand (a_y = F0 - F1, lambda = 1 - q1[J+1]/q0[J]) on AALL1, AALL2 = engine. m15_summary.csv and
  bounds/validate.py are not in the sandbox: the brief's m15 check could not be run.
- RIS16 engine counts = hand mirror; DiM 0.41841 + 0.58159 = 1. Truth 0.653 is NO (RIS16, mirrored),
  0.347 YES (RIS16_yes, raw). Raw counts tally "voted yes". Gap 0.2346 in both codings.
- Re-runs in work/a3copy (common.py path patched only): jump_frontier.py reproduces its run exactly;
  benchmark_error.py (redacted copy, sha aa4425b1, not the c716fd89 script cited) reproduces the redacted json.

## Independent tests (work/indep.py, run work/results/20261213T191720324754Z-da5ec7cb)
Own primal and dual LPs; a TV reformulation eps*(pi) = min_a TV(q0, law of y1) as a third route.
- A3-1: all four eps*_k, the mean identity, the frontier and uniqueness of the 4->0 / 3->0 split confirmed.
  LCB numbers and validity confirmed (triangle inequality; placebo 3.4%). Cut: "2.84% not above 3.06%"
  compares a 95% lower bound with a point estimate. Like for like the truth does add information
  (bootstrap: eps*(truth) > eps_min in 98.5% of resamples; p05 3.46% vs 1.40%).
- A3-2 (i): convex (dual feasible set independent of pi, value = max of affine functions). 1-Lipschitz holds on
  the whole feasible domain [q1(J+1), 1 - q1(0)]: the "mass condition" is exactly membership in the domain,
  so it never fails where eps* is finite. Flat region on RIS16 [0.4490, 0.5409] confirmed.
- A3-2 (ii): 9,171 exact one-sided dual slopes on 800 instances (J 2..6, Dirichlet, sparse with zero cells,
  tiny n, few-type data at their own prevalence) + 1,550 on the 31 datasets: 0 outside {0, +-1/m, m <= J}.
  The first run with dual tolerance 1e-9 (results/20261213T191527420567Z-d66d09b2, superseded) gave 83 false
  flags (e.g. 823/816) near domain edges; tolerance 1e-12 and one-sided finite differences (recheck.py,
  unstamped) clear all of them. Cut: the "17,052 / 2,199 linear pieces" are grid triples; distinct pieces
  about 1,112 / 156 (piececount_datasets.py, run 20261213T191941497217Z-129e375a).
- RIS16 slope at the truth 1/3 both sides; exact kink at pi = 0.64871 (1/4 below); -3/+3 points give
  -0.786 / +1.000 points (-13.3% / +16.9%).
- Slope set: proof sketch via the TV form in verdicts.json (two-point extreme directions, m = j - i <= J).

## Verdicts
A3-1 survives_cut (H1, H2 survive; H3 comparator cut). A3-2 survives_cut (H1 survives; H2 cut for the
piece-count denominator and the redundant mass condition; the slope property itself survives).
