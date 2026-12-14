# a4 notes (round 3, angle: tools from neighbouring fields)

Read only: round3/BRIEF.md, seed/, sandbox/ (engine, pipeline, briefs/idea_agent.md, mechanisms.json),
OpenAlex. Nothing else under /mnt/project-files, nothing under /home/user.

## Choice of tools (mechanisms.json field: joint_test / inference, "moment-inequality test", "intersection bounds")
The engine "does not do inference" (LE.idea2.built), and rounds 1-2 report plug-in quantities on sample shares:
eps_min (VAL3, PRIV2, LE.ei4, PM.null_eps_min) and sharp bounds (empty on the 14 lists whose plug-in shares break
the BI inequalities, LE.idea4.plugin_refutation). Two econometrics tools that, as far as I found, have not been
applied to list experiments:
1. Chernozhukov, Lee and Rosen (2013) intersection-bound inference. eps_min is a max of finitely many linear
   functionals of the CDFs (closed form checked against the engine), i.e. an intersection bound; CLR gives a
   lower confidence bound and a half-median-unbiased estimate. Comparator: the plug-in eps_min (rounds 1-2
   practice) and, for the e = 0 case, the Blair-Imai test (reconstructed from record le-W2092564267 R5).
2. Cox and Shi (2023) conditional chi-square (CC) test with linear nuisance parameters. A reduced model (holder
   shares as a CDF M of the treated-condition control count in a band, TV coupling slack t) is exactly the
   engine's NoLiars + NoFalseConfessions + DesignEffectTV(eps) model (checked); test inversion gives confidence
   sets for prevalence under that model. Comparators at equal assumptions: the DiM t-interval (eps = 0, the
   point-identified case), plug-in sharp bounds, percentile bootstrap of the LP endpoints (eps > 0).
Held-out question: every computation keeps NoLiars (and NoFalseConfessions); only the design effect is relaxed.

Dropped before computing (recorded as hypotheses evaluated):
- Kline-Santos (2013) KS-distance budget for the design effect: closed-form bounds exist (band intersected with
  F0 +- k; k_min = max of the two dominance gaps vs the sum for TV), but at equal slack KS(k) is a weaker
  restriction than TV(k), so it only widens bounds; no gain over practice to show. Not pursued.
- DKW (Massart) finite-sample bands for the bounds: prevalence sums J CDF deviations, so the band CI is several
  times wider than the DiM interval. Dropped.
- Masten-Poirier falsification adaptive set: with one design-effect parameter it reduces to the bounds at eps_min,
  already used in rounds 1-2 (PRIV2). Dropped.
- Conley et al. plausibly exogenous / union of CIs for a mean-shift budget: trivial for lists (DiM - delta).
- Giacomini-Kitagawa robust Bayes: posterior emptiness probability near boundaries is not a frequentist test;
  CC covers the same need with valid size. Not pursued (time).

## ADEMP plan, idea A4-1 (CLR inference for eps_min) -- written before simulating
- Aims: does the CLR lower bound keep P(LCB > true eps_min) <= 5% at boundary and interior nulls, how biased is the
  plug-in eps_min, and how often does LCB > 0 (a test of no design effect) reject relative to the BI test and the
  CC test? Against the idea: size above ~7% at a null, or power far below BI.
- DGMs (J = 3, n0 = n1 = 600; NoLiars, NoFalseConfessions built in; y0 ~ Binomial(3, p) mixtures):
  N-int: pi = 0.3, z independent of y0 (all type shares > 0), no design effect (eps_min = 0, interior).
  N-bnd: pi = 0.08, holders only at y0 in {0, 1} (type shares 0 at y0 = 2, 3): eps_min = 0 on the boundary.
  A2 / A4: N-bnd plus a deflation design effect moving 2% / 4% of respondents from y0 = 3 to y1 = 2
  (violates NoDesignEffect; true eps_min computed exactly by the engine on the population q).
  Null placebo: artefact_check.placebo_split on all 31 datasets (5 splits each).
- Estimands: eps_min(q) of the population q of each DGM, by the engine (closed form checked).
- Methods: plug-in eps_min; CLR LCB at 0.95; CLR half-median-unbiased (p = 0.5); CC test of eps <= 0; BI-GMS
  reconstruction (Bonferroni over z). Variants listed now: CC at alpha 0.05 only; CLR gamma_n = 0.1/log n only.
- Performance: P(LCB > eps_min) with MC SE; mean and median of plug-in and CLR-0.5 minus truth; rejection
  rates of each test of eps_min = 0. 1000 reps (MC SE of a 5% rate about 0.7 points); BI with 1000 draws.
- Real data: all 31 listdata.datasets(), chosen before looking.

## ADEMP plan, idea A4-2 (CC confidence sets for prevalence) -- written before simulating
- Aims: coverage and width of the CC confidence set for pi under NoLiars + NoFalseConfessions + TV(eps), against
  the DiM t-interval (eps = 0) and the percentile bootstrap of the plug-in LP endpoints (eps > 0). Against the
  idea: coverage below 93% at a DGM satisfying the assumptions, or no width gain where inequalities bind.
- DGMs (J = 3, n0 = n1 = 600):
  D-int: N-int above, analysed at eps = 0.     D-bnd: N-bnd above (pi = 0.08), analysed at eps = 0.
  D-de: N-bnd plus 2% deflation, analysed at eps = 0.02 (true eps_min = assumed eps: identified set at its
  narrowest, where endpoint bootstraps are least regular) and at eps = 0.04.
  D-viol: N-bnd plus 4% deflation analysed at eps = 0.02 (assumption false; coverage expected to fail).
- Estimands: true pi (set by the DGM); identified set from the engine on population q.
- Methods: CC set (grid inversion, outer hull of accepted points); DiM +- 1.96 SE; percentile bootstrap
  (B = 200) of [lower*, upper*] with infeasible resamples dropped; plug-in bounds (no inference).
- Performance: coverage of true pi with MC SE, median width, share of empty sets. 400 reps per cell
  (MC SE about 1.1 points at 95%); cost bound by the grid inversion.
- Real data: all 31 datasets at eps in {0, 0.02, 0.05}.

## Results (all numbers from stamped runs in results/; ideas.json is generated from them by make_ideas.py)
- verify.py (results/20261213T174840706972Z-4da378e8): reduced model = engine bounds on 31 datasets x 4 eps (max diff
  1.3e-11, same feasibility); eps_min closed form = engine (1.3e-16); explicit-H and lifted CC agree (T to 4e-9, same df);
  fast bisection CI = grid CI on 6 lists.
- A4-1 real (…e56aa4d4): plug-in eps_min > 0 on 14/31; CLR LCB95 > 0 on 1/31 (RIS16 0.0058); CC rejects 2/31 (RIS16,
  KCG97_1 p 0.047); BI-GMS reconstruction 1/31. Placebo: plug-in > 0 on 0.81 of 155 splits, LCB 0.058, CC 0.045.
- A4-1 sim (…bad74d70): exceedance of LCB 0.0-0.018; plug-in at boundary null positive in 0.53 of samples; plug-in
  roughly unbiased at A2/A4; half-median-unbiased estimate is conservative (-0.011 at eps_min 0.02).
- A4-2 sims (…3dfc0365 cells) and real (…57ee135c): see ideas.json headlines.

## Weak points a refuter should check
- The BI comparator is my reconstruction (RIS16 p 0.008 vs published 0.003). The CC-vs-BI power gap may shrink against
  the real implementation (R `list::ict.test`, Stata kict), which I could not run here.
- CC df uses implicit equalities found by per-row LPs with tolerance 1e-6; a looser tolerance would raise df
  (conservative), a tighter one could lower it. Size in the simulations was at or below nominal.
- Covariance uses 0.5-count smoothing of empty cells (choice made before the runs, not tuned).
- CC prevalence sets are not intervals on 4 of 31 datasets at eps 0 (df jumps); outer hull reported.
- The real-data narrowing at eps 0 (e.g. AMJ14_1) comes from pi >= q1(J+1), which rests on NoFalseConfessions.
- The CC set can be nonempty while the CC specification test rejects (KCG97_1 at eps 0: spec p 0.047, set
  [0.0375, 0.17]); this is the usual mismatch of inverted subvector tests and specification tests.
- Simulations use J = 3, n = 600 per arm only.

## Things I would have wanted but did not read
- The R `list` package source of ict.test, to replace the BI reconstruction (not in the round3 folder).
