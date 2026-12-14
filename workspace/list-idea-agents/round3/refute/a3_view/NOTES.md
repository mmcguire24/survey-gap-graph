# a3 notes (round 3, angle: validation and benchmark data)

## What I read
BRIEF.md, seed/ (known_results, earlier_ideas, prior_work, profile, records grep for truths/validation),
sandbox/bounds/listlp.py, pipeline tools and briefs. Nothing else under /mnt/project-files; not the git repo.
Two OpenAlex searches (nothing closer than Moshagen et al. 2013, a validation design for sensitive-question
techniques, and the prior_work entries Chou-Imai-Rosenfeld 2017, Horowitz-Manski 1995).

## Benchmarks available
Only RIS16 / RIS16_yes (one dataset, two codings) carries a truth in lists.json (0.653 NO, 0.347 YES).
AMJ14_1 and AMJ14_2 are voter impersonation (top cells 2.5% and 2.7% of treated match the records), a
near-zero truth in the literature but not recorded in lists.json. Austrian turnout/FPOe lists (le-W2294293221)
and Kuhn-Vivyan partition lists have truths but no count data here. County-level Mississippi truths
(Chou-Imai-Rosenfeld) are not here. Would need: county-level RIS16 counts to show a cell-truth result.

## Holdout care
Every computation keeps NoLiars and NoFalseConfessions and relaxes only the design effect. I did not relax false confessions together with the design effect on any list:
in mirrored coding (RIS16 is NO-coded) a false confession of one coding is a liar of the other, so DE + FC on
RIS16_yes is the held-out computation in disguise.

## Hypotheses tried (all, including dropped)
1. Closed form eps*(pi) = max(eps_min, |pi - DiM|/J): false in general (scratch/explore1, explore3).
2. Jump-capped closed form eps*_k = max(eps_min_k, |pi-DiM|/k): false in general (gaps up to 0.29 on
   pseudo-truth grids over 31 datasets, scratch/explore3.py); true on RIS16 for k = 1, 2, 3 (A3-1).
3. Lower bound |pi - DiM|/k: proved; 0 violations in 1807 LPs (A3-1 run).
4. Minimal solution uses whole-list moves: holds on RIS16 (4->0 and 3->0 in engine coordinates).
5. Truth-based LCB beats counts-only eps_min with no cap: no (2.84% < 3.06% point). Reported.
6. Slopes of eps*(pi) in {0, +-1/m}: 0 exceptions (90,080 pieces in scratch/slopes.py; 17,052 + 2,199 in the
   stamped run). Convexity proved; 1-Lipschitz proved under a mass condition. Slope-set proof only sketched.
7. LE.des4 15% sensitivity symmetric: no (-13% / +17%), slope at truth 1/3 not the mean slope 1/4.
8. Dropped before computing: zero-truth (AMJ14) idea that a zero benchmark makes BI holder shares into
   false-confession shares and tests top-biased error. Mostly covered by LE.val2.amj14_false_confessions and
   FP2, and the DE+FC version is too close to the holdout (see above).
9. Dropped: pooling several benchmarked lists for a common parameter. With one count-level benchmark, the pooled
   cap is a max and the pooled lower confidence bound needs Bonferroni; no real-data content. AMJ14's zero truth
   refutes misreport-free responding for any design effect (top cell), so pooling it with RIS16 under a common
   misreport-free model is refuted outright, a trivial result.
10. Dropped: simultaneous LCB over the full dual-certificate family (max-t). The single mean certificate already
   gives a closed-form valid bound; the family's extra gain at k = 4 is at most 0.036 points in the point value.
11. Dropped: cell-level (county) truths and superadditivity of the demanded design effect: no county counts.

## Runs
- results/20261213T175138694121Z-14ce5a57 (scripts/jump_frontier.py): A3-1.
- results/20261213T175226512949Z-c716fd89 (scripts/benchmark_error.py): A3-2.
scratch/ holds unstamped exploration; no reported number comes from it except where marked (hypotheses 1, 2, 6).

## Closest known work seen
LE.des4.*, LE.ei4.*, LE.val2.ris16_truth_demand, LE.engine.ris16_design_effect_only (the ~6% figure),
LE.des4.benchmark_truth_sensitivity, LE.dx2.epsmin_ks_form, LE.f5_6.one_item_deflation, PM.de_tv_mean_not_nested,
LE.val2.kv_sample_vs_population; Horowitz-Manski 1995; Chou-Imai-Rosenfeld 2017.
