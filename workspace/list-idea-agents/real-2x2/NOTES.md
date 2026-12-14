# Real data for idea A1-FACT (two cross-randomized list experiments, joint prevalence)

Date: 2026-12-13. Read-only on the repo; nothing pushed or posted. The held-out question (prevalence with the
design effect and no-liars both relaxed) was not touched: every joint number below assumes no liars and no
own-list design effect; the per-list design-effect check relaxes the design effect only.

## Result in one paragraph

Main wave (CRAN copy, 1,014): the factorial ML estimator gives the prejudice pair (upset by a Spanish-speaking
family next door; Muslims should be barred from teaching) joint prevalence 0.053 (SE 0.023), association
0.033 (95% CI -0.004 to 0.071) vs 0.032 from direct questions. **Replication wave** (Dataverse, 1,012 new people
ten months later): 0.063 (SE 0.024), association 0.039 (CI -0.003 to 0.075), direct 0.021. Same sign and size.
**Pooled** (2,026): joint 0.049 (SE 0.018), association 0.030 (bootstrap percentile CI 0.002 to 0.064; SE 0.016,
so z about 1.8: borderline), direct 0.027. The factorial model fits in both waves, no design effect is detected
on any list, and spillover tests are clean after multiplicity (the main-wave list-3 hits do not repeat in the new
wave). On fitted populations only the factorial design pins the sign (10 of 10 pairs in each wave; same-arm,
opposite-arm, shared-control 0 of 10). **Ahlquist-Mayer-Jackman 2013** (3,000): confirmed from the file that one
draw sets the arm of all four lists, so it has only same-arm and opposite-arm pairs, never the 2x2. Its
impossible-event placebo list gives a useful warning: under no liars and no design effect, the same-arm pair
(repeat voting, impossible event) has a positive association lower bound (0.017; bootstrap CI of that end 0.003
to 0.023), though the true joint with an impossible event is 0. Something outside the model (respondent error is
the usual suspect) makes treated counts move together across lists, and a joint estimator would read that as
association.

## Files

- `data/cran_list/list/data/combinedListExps.rdata` (from the CRAN `list` 9.2.6 tarball already in
  `econ-imports/dl_cran/list.tar.gz`), `list/DESCRIPTION`, `list/man/combinedListExps.Rd`.
- `scripts/acg15_factorial.py` (imports round 3 `a1/factorial_id.py` for the closed form, the design LPs and
  the spillover LP; sandbox `listlp.py` for eps_min). Run:
  `python3 -I scripts/acg15_factorial.py data/cran_list/list/data/combinedListExps.rdata results 2000 200`
- `results/20261213T202603820476Z-483ee3a7/acg15_results.json` (+ manifest). 2,000 respondent bootstraps for the
  moment estimator, 500 for the ML estimator, 200 parametric bootstraps per pair for goodness of fit.
- `data/dv29984/` (Harvard Dataverse doi:10.7910/DVN/29984, CC0): `ACCG_main_experiment.csv` (identical to the
  CRAN data on the list columns), `ACCG_replication_experiment.csv`, the authors' R scripts and readme.
- `data/dvELHTWJ/` (Dataverse doi:10.7910/DVN/ELHTWJ, CC0, Ahlquist 2017 replication archive): `AMJ_wave_2.sav`,
  `README.txt`. Simulation outputs not downloaded.
- Replication wave: `results/20261213T203530032023Z-7fbdbd42/acg15_results.json`; pooled waves:
  `results/20261213T203530032309Z-7fbdbd42/acg15_results.json` (same script; CSV input, `a.csv+b.csv` pools).
- `scripts/amj13_designs.py` -> `results/20261213T203546049760Z-11030b15/amj13_results.json` (500 respondent
  bootstraps, 200 parametric bootstraps per pair).

## Data facts (Aronow et al. 2015)

- 1,023 rows, 1,014 with all five lists and direct questions (paper: 1,014 after excluding 2 attention-check
  failures and 7 incomplete). Two orders: direct questions first (500) or lists first (514).
- Lists (J control items): 1 nuclear power should be developed (4); 2 public transportation important (3);
  3 upset by a Spanish-speaking family moving next door (4); 4 Muslims should be prohibited from teaching (3);
  5 watch CNN (4). Only 3 and 4 are socially sensitive; 1, 2, 5 are near-placebo items.
- Assignment: paper says "assigned to either the treatment or control conditions of each of the five list
  experiments" with Bernoulli 0.5 randomizations. Cells per pair are 219 to 278. Pairwise independence of
  assignments: 9 of 10 pairs fine; lists 1 and 5 chi-square p = 0.007 (cells CC 278, TC 244, CT 219, TT 273;
  Bonferroni over 10 pairs 0.07). Worth a look in the raw file, but it does not bias the within-cell estimators.
- The paper's replication sample (1,012 new respondents, ten months later) is not in the CRAN file; it is in
  Harvard Dataverse doi:10.7910/DVN/29984 (run below).

## Per list (difference in means, design-effect check)

| list | n C / T | DiM (SE) | negative Blair-Imai shares | BI test p (Bonferroni) | eps_min, no liars |
|---|---|---|---|---|---|
| 1 nuclear | 497 / 517 | 0.611 (0.062) | 0 | 1.0 | 0 |
| 2 transport | 517 / 497 | 0.546 (0.051) | 0 | 1.0 | 0 |
| 3 Spanish | 486 / 528 | 0.089 (0.057) | 2 | 1.0 | 0.0087 |
| 4 Muslim | 500 / 514 | 0.135 (0.058) | 0 | 1.0 | 0 |
| 5 CNN | 522 / 492 | 0.495 (0.073) | 0 | 1.0 | 0 |

## Per pair (no DE, no liars, no spillover)

ML = nonparametric ML over types (yA, zA, yB, zB), EM, all four cells pooled; CI = bootstrap percentile.
"Direct" = same quantity from the direct yes/no questions (not truth; for comparison).

| pair | ML P11 (SE) | ML assoc. (95% CI) | direct assoc. | moment P11 (SE) | GOF p |
|---|---|---|---|---|---|
| 1-2 | 0.333 (0.049) | 0.010 (-0.050, 0.087) | -0.012 | 0.944 (0.481) | 0.68 |
| 1-3 | 0.093 (0.031) | -0.010 (-0.044, 0.036) | -0.003 | -0.782 (0.484) | 0.42 |
| 1-4 | 0.102 (0.035) | -0.005 (-0.047, 0.042) | -0.003 | 0.186 (0.432) | 0.81 |
| 1-5 | 0.307 (0.047) | 0.029 (-0.042, 0.074) | -0.008 | 0.751 (0.541) | 0.06 |
| 2-3 | 0.070 (0.036) | -0.003 (-0.045, 0.050) | -0.009 | -0.495 (0.393) | 0.20 |
| 2-4 | 0.136 (0.039) | 0.036 (-0.022, 0.068) | -0.002 | -0.066 (0.346) | 0.72 |
| 2-5 | 0.281 (0.048) | 0.047 (-0.035, 0.088) | 0.012 | -0.030 (0.417) | 0.95 |
| **3-4** | **0.053 (0.023)** | **0.033 (-0.004, 0.071)** | **0.032** | 0.459 (0.362) | 0.98 |
| 3-5 | 0.090 (0.034) | 0.001 (-0.039, 0.062) | -0.003 | 0.112 (0.394) | 0.26 |
| 4-5 | 0.082 (0.033) | -0.014 (-0.056, 0.043) | 0.003 | 0.119 (0.313) | 0.87 |

- Prejudice pair 3-4: ML marginals 0.140 and 0.143; P(Muslim item | Spanish item) 0.38 vs 0.10 without.
  By order: directs first association 0.023, lists first 0.033 (same sign).
- Closed-form joint table (bivariate CDF contrast) on raw shares: 2 to 21 negative cells per pair (pair 1-5 has
  21 of 25, min -0.21); it needs far more data than this to be read cell by cell.
- Moment estimator: SE 0.31 to 0.54 on a joint share, with estimates outside [0, 1]. The ML estimator cuts the
  SE about tenfold. For 80% power at 5% on an association of 0.033 the ML SE must be about 0.012, so roughly
  2,600 respondents at this design (SE scales as 1/sqrt(n); rough).
- ML at the boundary (many type shares at 0) makes percentile CIs approximate.

## Design comparison on the fitted populations (identification, not inference)

The four observed tables were projected (weighted L1) onto the factorial model; the fitted joint population was
then treated as truth to ask what each design identifies (round 3 `lp_bounds`).

- F (factorial) gives a point in all 10 pairs; S (same arm), O (opposite arms), M (shared control) give
  intervals, e.g. pair 3-4: S [0.014, 0.171], O [0.000, 0.154], M [0.001, 0.126], Frechet [0, 0.179].
- Sign of the association identified: F 10 of 10; S, O, M 0 of 10 (associations here are small, |cov| <= 0.05).
- Smallest cross-list spillover share that loses the sign under F: 0.001 to 0.020, median about 0.009 (pair
  3-4: 0.020). Same order as the synthetic round 3 result (median 0.0116).

## Cross-list spillover tests (does list A's count move with list B's arm, within A's arm?)

40 tests (10 pairs x 2 directions x 2 arms). Two have p < 0.05, both with list 3 treated: list 1 treated count
falls 0.27 when list 3 is treated (t p 0.006, chi-square 0.019); list 3 treated count falls 0.24 when list 2 is
treated (t p 0.005, chi-square 0.036). Bonferroni over 40: about 0.2, so no spillover is detected, but both hits
involve the Spanish-speaking list, which is the thing to check first in the replication wave.


## Replication wave and pooled waves (Aronow et al., Dataverse)

Replication wave: 1,019 rows, 1,012 complete (paper: 7 incomplete dropped). Same five lists and J; 506 per order.
Pooled: 2,026. Unweighted; pooling assumes both MTurk samples come from one population.

| list | rep n C / T | rep DiM (SE) | rep neg. BI shares, BI p, eps_min | pooled DiM (SE) | pooled eps_min |
|---|---|---|---|---|---|
| 1 nuclear | 515 / 497 | 0.470 (0.061) | 0, 1.00, 0 | 0.540 (0.044) | 0 |
| 2 transport | 528 / 484 | 0.620 (0.051) | 0, 1.00, 0 | 0.582 (0.036) | 0 |
| 3 Spanish | 521 / 491 | 0.071 (0.055) | 2, 1.00, 0.021 | 0.081 (0.040) | 0.010 |
| 4 Muslim | 473 / 539 | 0.114 (0.057) | 1, 0.85, 0.028 | 0.122 (0.041) | 0.007 |
| 5 CNN | 521 / 491 | 0.421 (0.073) | 0, 1.00, 0 | 0.458 (0.052) | 0 |

| pair | rep ML P11 (SE) | rep assoc. (95% CI) | rep direct | pooled ML P11 (SE) | pooled assoc. (95% CI) | pooled direct | GOF p rep / pooled |
|---|---|---|---|---|---|---|---|
| 1-2 | 0.311 (0.053) | 0.004 (-0.049, 0.084) | -0.019 | 0.358 (0.043) | 0.047 (-0.033, 0.088) | -0.016 | 0.16 / 0.17 |
| 1-3 | 0.075 (0.025) | 0.002 (-0.047, 0.035) | -0.006 | 0.087 (0.022) | 0.003 (-0.033, 0.029) | -0.004 | 0.82 / 0.35 |
| 1-4 | 0.150 (0.039) | 0.062 (-0.013, 0.095) | -0.001 | 0.093 (0.030) | 0.004 (-0.027, 0.052) | -0.002 | 0.11 / 0.55 |
| 1-5 | 0.222 (0.055) | 0.026 (-0.067, 0.076) | 0.001 | 0.242 (0.042) | -0.002 (-0.066, 0.058) | -0.004 | 0.89 / 0.32 |
| 2-3 | 0.087 (0.034) | -0.007 (-0.056, 0.045) | -0.011 | 0.084 (0.028) | 0.008 (-0.040, 0.038) | -0.010 | 0.32 / 0.03 |
| 2-4 | 0.088 (0.036) | -0.035 (-0.079, 0.038) | -0.009 | 0.095 (0.029) | 0.005 (-0.035, 0.043) | -0.006 | 0.68 / 0.44 |
| 2-5 | 0.271 (0.057) | 0.015 (-0.061, 0.083) | 0.009 | 0.265 (0.046) | 0.013 (-0.055, 0.078) | 0.010 | 0.16 / 0.95 |
| **3-4** | **0.063 (0.024)** | **0.039 (-0.003, 0.075)** | **0.021** | **0.049 (0.018)** | **0.030 (0.002, 0.064)** | **0.027** | 0.09 / 0.47 |
| 3-5 | 0.095 (0.028) | 0.035 (-0.016, 0.071) | 0.001 | 0.066 (0.024) | -0.001 (-0.021, 0.051) | -0.001 | 0.96 / 0.39 |
| 4-5 | 0.050 (0.027) | -0.022 (-0.064, 0.035) | 0.012 | 0.055 (0.023) | -0.017 (-0.052, 0.033) | 0.008 | 0.47 / 0.72 |

- Pair 3-4 was the target named from the main wave before the replication file was opened, so the replication
  is a test of one pre-named pair, not a search over ten. Pooled association SE 0.016 (z about 1.8); the
  percentile CI just excludes 0, the normal one just includes it: call it borderline.
- Pair 3-4 pooled: ML marginals 0.121 and 0.158; P(Muslim item | Spanish item) 0.40 vs 0.12 without (direct phi
  0.31). By order, pooled: directs first association 0.018, lists first 0.040 (rep alone: 0.046 and 0.019; the
  order pattern flips between waves, so no order effect is claimed).
- Moment estimator still unusable (rep SE 0.32 to 0.54; pooled 0.23 to 0.38).
- Assignment independence, rep: all 10 pairs p >= 0.06; the main wave's list 1 x list 5 oddity (p 0.007) does not
  repeat (rep p 0.94).
- Design comparison on fitted populations: sign identified F 10/10, S/O/M 0/10 in both rep and pooled. Pooled
  pair 3-4: F point 0.049, S [0.012, 0.114], O [0.003, 0.116], M [0.004, 0.095], Frechet [0, 0.149].
- Smallest spillover share that loses the sign under F: rep 0.0035 to 0.028 (median 0.014); pooled 0.0002 to
  0.014 (median 0.0045; pair 3-4 0.014).
- Spillover tests, rep: 5 of 40 at p < 0.05, smallest p 0.008 (Bonferroni about 0.3). The two main-wave hits
  (both with list 3) do not repeat; the rep hits are list 4's treated count falling about 0.21 when list 1 or
  list 2 is treated (t p 0.014 and 0.012). Pooled: 5 of 40, smallest p 0.001 (chi-square; Bonferroni 0.04, a
  distribution-shape difference with a mean shift of only -0.02), the main-wave list-3 hits carried by pooling.
  Nothing consistent across waves.

## Ahlquist, Mayer and Jackman, 2013 wave (Dataverse ELHTWJ, AMJ_wave_2.sav)

- 3,000 YouGov respondents, no missing list answers. Four lists, J = 4 each: A repeat/fraudulent voting,
  B vote buying, C a common illegal or undesirable behaviour, D an impossible event (placebo; true prevalence 0).
  Item wording is not in the file's labels beyond these descriptions.
- Design, read from the file (variable `group`, labels "Group 1 - 5A, 4B, 4C, 5D" and "Group 2 - 4A, 5B, 5C,
  4D"): one draw per person (1,528 / 1,472, binomial p 0.32). Same-arm pairs (S): A-D, B-C. Opposite-arm pairs
  (O): A-B, A-C, B-D, C-D. This confirms the earlier guess from arm counts. A separate `order` draw sets which
  two lists come before the filler block; it does not change arms.
- Unweighted throughout (the file has YouGov weights; randomization-based analysis does not need them).

| list | n C / T | DiM (SE) | negative BI shares | BI p (Bonferroni) | eps_min, no liars |
|---|---|---|---|---|---|
| A repeat voting | 1472 / 1528 | -0.012 (0.041) | 3 | 1.00 | 0.020 |
| B vote buying | 1528 / 1472 | 0.073 (0.044) | 1 | 1.00 | 0.002 |
| C common behaviour | 1528 / 1472 | 0.223 (0.039) | 0 | 1.00 | 0 |
| D impossible event | 1472 / 1528 | 0.062 (0.036) | 0 | 1.00 | 0 |

The placebo list D gives 0.062 (two-sided p about 0.09) for an event that cannot have happened; this is the
pattern Ahlquist's paper attributes to non-strategic respondent error.

Per pair: ML over types from the two observed cells (the joint is not point identified, so this is one member
of the set), then the sharp set of P11 under the pair's own design on that fitted population, with 500
respondent bootstraps of each end. GOF = likelihood ratio vs saturated, parametric bootstrap.

| pair | design | fitted piA / piB | sharp P11 | Frechet | sharp assoc. | sign fixed? | assoc. lower end, 95% boot CI | boots with sign fixed | GOF p |
|---|---|---|---|---|---|---|---|---|---|
| A-B | O | 0.039 / 0.082 | [0.008, 0.021] | [0, 0.039] | [0.005, 0.018] | yes | (-0.001, 0.014) | 0.95 | 0.43 |
| A-C | O | 0.041 / 0.208 | [0.009, 0.035] | [0, 0.041] | [0.001, 0.027] | yes | (-0.008, 0.012) | 0.51 | 0.41 |
| A-D | S | 0.045 / 0.087 | [0.021, 0.030] | [0, 0.045] | [0.017, 0.026] | yes | (0.003, 0.023) | 0.99 | 0.54 |
| B-C | S | 0.077 / 0.224 | [0.005, 0.060] | [0, 0.077] | [-0.013, 0.043] | no | (-0.029, 0.001) | 0.03 | 0.93 |
| B-D | O | 0.094 / 0.081 | [0.010, 0.030] | [0, 0.081] | [0.003, 0.022] | yes | (-0.004, 0.015) | 0.85 | 0.22 |
| C-D | O | 0.230 / 0.058 | [0.023, 0.036] | [0, 0.058] | [0.010, 0.023] | yes | (-0.009, 0.017) | 0.77 | 0.82 |

- Unlike the Aronow fitted populations (S and O fixed no sign), here S and O fix a positive sign in 5 of 6
  pairs. So the difference comes from the data, not the design. My guess, not checked: counts are strongly
  correlated across lists here (the same people give high counts everywhere), which forces a positive overlap.
- That overlap includes the impossible event in all three of its pairs, most clearly A-D (lower end of the
  association CI 0.003 to 0.023, 99% of bootstraps). Since the true joint with D is 0, the no-liars,
  no-design-effect, no-spillover model is wrong for these data in a way its own fit test does not see (GOF p 0.54).
  For A1-FACT this means a placebo list (or a list with a known-zero or known-value item) should be part of any
  real 2x2 study, because errors shared across lists show up as joint prevalence.
- The fitted margins (0.039 to 0.094 for A and B) are above the difference in means (A -0.012) because ML keeps
  shares non-negative; ends near 0 are biased up, so percentile CIs are rough.
- Nothing here relaxes no-liars and the design effect together.

## Candidates, ranked by usefulness for A1-FACT

1. **Aronow, Coppock, Crawford, Green 2015** (MTurk, 5 lists, independent Bernoulli per list, 1,014; joint table
   and direct questions in the file). Public on CRAN `list` (`combinedListExps`) and Harvard Dataverse
   doi:10.7910/DVN/29984 with the replication wave (1,012). Both waves run above.
2. **Karlan and Zinman 2012, Philippines (First Macro Bank)**: four questionnaire versions = 2x2 (debt-repayment
   item x household-spending item), each client got one version at random. True factorial on two sensitive
   uses of loan proceeds, but small (text says 260; Table 4 says about 750: inconsistent). No public data found.
3. **Ahlquist, Mayer, Jackman 2013 YouGov wave** (n 3,000; four lists incl. an impossible-event placebo). One draw
   sets all four arms (read from the file): S and O pairs only, bounds only. Run above; useful as a placebo
   check, not as a 2x2.
4. **Chuang, Dupas, Huillery, Seban 2021, Cote d'Ivoire** (2,011; 12 sexual-behaviour items as double lists;
   one A/B draw: group A sees all 12 items in set 1, group B in set 2). For any item pair each person gives four
   counts, so more than S or O; bounds by LP. Data: World Bank Microdata Library catalog 6775 (PEJEDEC midline)
   and Dupas's site: World Bank host blocked here, access tier not seen.
5. **Aguero and Frisancho 2022, Peru** (992 women; 7 IPV lists; one individual-level draw, so S; direct DHS
   questions for control women). No data statement found.
6. **Cullen 2023, Nigeria (3 IPV lists) and Rwanda (2)**: one method draw per person; list arms appear shared
   (S). Data on request from the author.
7. **Asadullah et al. 2021, Bangladesh** (2,020 girls; domestic-violence and child-marriage lists; groups A/B
   "acted as either control or treatment for the first or second list", so O). No data statement found.
8. **Understanding Society Innovation Panel 8-9** (longitudinal item count, 3 sexual-orientation items, two random
   groups: S/O). UK Data Service registration needed.
- One list plus a directly measured second trait: `mexico` in CRAN `list` (vote selling list + turnout checked on
  registration cards, Imai-Park-Greene) is public and individual-level; Aronow et al. also has direct questions.
- Not usable for joints: Alvarez et al. 2019 double lists (organizations X and Y are mutually exclusive per
  respondent); 1991 NRPS `multi` (one list, three arms); Karlan-Zinman Peru (nested lists, one per person);
  Coppock 2017 and Nanes 2021 (one list each).

## Couldn't open
- dataverse.harvard.edu: refused at first, reachable after the setting change (20:32 UTC); file downloads
  redirect to dvn-cloud-iqss.s3.amazonaws.com, which also worked.
- microdata.worldbank.org: refused by this container's network settings (403). Not retried.
- Kramon and Weghorst 2019 (POQ PDF failed to load); Frye et al. 2017 memo does not say whether respondents saw
  several Putin lists; Blattman et al. 2016 Liberia design not checked.
