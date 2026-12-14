# Privacy / randomized response / differential privacy angle (2026-12-13)

Five ideas, all tested with the engine (`../engine/listlp.py`, unchanged) or small LP extensions here.
Everything is population (plug-in) identification unless stated; numbers come from the `*_results.json` files.

| id | title | tag | verdict |
|---|---|---|---|
| PRIV1 | Privacy-monotone liars (liar rate nondecreasing in disclosure risk) | extend | weak |
| PRIV2 | Floor seekers: holders who deny everything to reach the zero-posterior report | extend | weak |
| PRIV3 | (eps, delta) holder privacy of list designs; geometric optimum; frontier against RR | import | survives |
| PRIV4 | Forced-count hybrid list with a true eps-LDP guarantee | import | dead |
| PRIV5 | Privacy audit and cross-list test of misreporting vs privacy loss | fill | dead |

## Scripts
- `common.py` loads the 32 lists, computes likelihood ratios, posteriors and the privacy profile of a control pmf.
- `liars.py`: privacy-ordered threshold liar models (P_k vs placebo A_k), Mississippi truth test, 6-level rate grid
  for the privacy-monotone model at eps_min (inner/outer). ~25 s.
- `monotone_closed.py`: closed form of the privacy-monotone upper bound with no design effect, checked against the
  LP and against `L.li2019`. ~2 s.
- `floorseek.py`, `floorseek_null.py`: floor-seeker structured design effect, placebos, bounds, Mississippi;
  bootstrap null for the direction of violations. ~1 min.
- `frontier.py`: (eps, delta) design LP, delta_min, RR comparison, real designs on the frontier. ~30 s.
- `hybrid.py`: forced-count hybrid and the privacy-rational-liar simulation. ~2 s.
- `crosslist.py`: privacy audit of the 31 lists and Spearman tests.

## Key findings
1. **Liars are invisible in counts.** With no design effect, Y0 <= Y1 <= Y0 + 1 holds pointwise whatever the liars do,
   so liars can neither cause nor repair a Blair-Imai violation. On all 31 lists eps_min is the same with liars
   forbidden or allowed anywhere. Any liar-placement model (privacy-ordered or not) is untestable by fit and only
   moves upper bounds.
2. **Privacy-monotone liars ≈ Li (2019).** The disclosure order of strata (LR of the truthful report, pi-free) puts the
   ceiling first on every list and is "by control count" on most. The sharp bound with no design effect is
   U = sum_y T_y / max_{y' at least as disclosing} rho_{y'} (T_y = F0(y) - F1(y), rho_y = T_y / q0(y)). It equals Li's on 13
   of 17 lists and is tighter on 4 (max 0.042, MPY14_2 0.552 -> 0.511). Mississippi at eps_min 0.031: the privacy-monotone
   upper bound reaches at least 0.676 (inner grid), so it contains the official 0.653, where Li's model is refuted and
   the no-liar upper bound is 0.541.
3. **Violations are floor-shaped, but so is noise.** 13 of 14 refuted lists refute through excess treated zeros
   (negative pi(y,1)), fully fitted at eps_min by holders moving to the zero-posterior report; a ceiling placebo fits 1.
   But non-holder deflation fits equally, and under a projected no-design-effect null 10.9 of the violations are expected
   to be 'down' anyway (observed 13, p = 0.24). If the zeros are hiding holders, bounds move a lot (AMJ14_1 [0.04, 0.11]
   -> [0.12, 0.33]; Mississippi reaches its truth at moved share 0.046 instead of 0.059).
4. **Lists as privacy mechanisms (strongest idea).** No finite list is (eps, 0)-private for holders. The smallest
   exposure is delta_min = e^{-eps J}(1 - e^{-eps}) / (1 - e^{-eps(J+1)}), attained only by the truncated geometric control
   pmf, i.e. the one-sided geometric mechanism. Variance-minimal designs at given (eps, delta) are geometric tails above a
   single mode. At equal eps, a list needs 2.6-5.2x the sample of a one-sided (Mangat-type) RR and 1.7-2.8x Warner.
   Real designs: median ceiling exposure 11% of holders (17/31 over 10%, KCG97 38.5%). Glynn-type concentrated designs
   move exposure to the near-ceiling: GLYNN13's report 4 multiplies the odds of holding by 27.6, and 35% of its
   holders land there. All 31 designs are variance-dominated by a design with the same (eps_int, delta), median 46%
   less control variance.
5. **Hybrid list + forced response** gives true eps-LDP and cuts privacy-rational lying from 17-39% to 3-6% of holders.
   But it needs rho of 0.3-0.5 for e^eps <= 3, and its RMSE (0.12-0.17) is worse than plain lists (0.07-0.09) and plain RR
   (0.04-0.06). Dominated.
6. **Cross-list test is null.** Design-level privacy loss does not predict eps_min or excess zeros (all |Spearman| <= 0.12,
   p >= 0.52).

## Prior-work check (OpenAlex and web, 2026-12-13)
- List experiments and differential privacy: no paper found tying list experiments or the item count technique (ICT)
  to (L)DP.
- Posterior-based privacy for ICT exists in the statistics ICT literature. Kowalczyk, Niemiro & Wieczorkowski
  (JSSAM 2021; 2025 conference slides) define DPP = P(Z=1 | Y=y) and note a variance-privacy trade-off. Jaworski &
  Zielinski 2024 (arXiv 2410.14301) require posterior <= tau with probability >= delta and choose the Poisson lambda.
  So "quantify the privacy of a list via the posterior" is **not new**. The LR-based (eps, delta) view for finite J-item
  lists, the delta_min impossibility, the design LP and the equal-privacy RR comparison were not found.
- RR privacy measures: Leysieffer & Warner 1976, Lanke 1976, Ljungqvist 1993 JASA (utilitarian, rational lying),
  Quatember 2019 Q&Q. RR as LDP: Wang, Wu & Hu 2016. DP-optimal RR designs: Karmakar & Ghosh 2025 (arXiv 2508.16709).
- Hybrids: randomized item count model (Alavi et al. 2020), Shaw & Pal 2024, Christofides & Manoli 2019 (ICT with no
  floor and ceiling effects), Poisson and negative binomial ICT (Tian et al. 2014).
- Liar structure: Li 2019, Blair & Imai 2012. No disclosure-ordered liar model was found.

## Caveats
- Privacy is computed against an observer who knows only the population control pmf and assumes the trait is
  independent of the control count. Covariates that predict control answers would raise disclosure, and this is not
  modelled.
- The privacy-monotone bound with a design effect is bilinear. Only coarse-grid inner and outer values are reported
  (`liars_results.json`, "monotone"). An exact branch-and-bound was tried and dropped as too slow.
- One frontier row in `hybrid.py` (e^eps = 5) shows an interior LR of inf. That is a clipping artefact of near-zero LP
  cells, not a real property.
- Plug-in only. eps_min and the violation directions carry sampling noise; the bootstrap in `floorseek_null.py` is the
  only inference done.
