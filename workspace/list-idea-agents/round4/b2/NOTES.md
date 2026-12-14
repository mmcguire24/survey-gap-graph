# b2 notes (round 4): design-based randomization inference and anytime-valid inference for list experiments

Assigned mechanisms: (1) design-based finite-population inference (Fisher/Neyman randomization, exact and permutation
tests, finite-population bounds); (2) anytime-valid inference (e-values, test martingales, confidence sequences).
Inputs read: BRIEF.md, seed/, sandbox/ (pipeline, engine, data). Nothing else under /mnt/project-files or /home/user.

## Literature search (done before settling on ideas)
- OpenAlex: "list experiment" / "item count technique" combined with randomization inference, permutation test, exact
  test, finite population, design-based. Hits were finite-population ICT estimators (Shaw 2015, 2016 and similar) and
  standard list papers. I found no exact or randomization test of the design-effect null, and no count-of-movers bound.
- OpenAlex and arXiv: list experiment with sequential, e-value, anytime-valid, confidence sequence, test martingale.
  No relevant hits on lists.
- Closest general work:
  - Caughey, Dafoe, Li and Miratrix 2023 (arXiv 2101.09195): randomization inference beyond the sharp null. Thm 1a
    (effect-increasing statistics are valid for bounded nulls) is what makes my cell tests valid.
  - "Sharp design-based inference for quantiles of individual treatment effects" (arXiv 2611.00607).
  - Rosenbaum's attributable effects for binary outcomes. Fisher's exact test.
  - Howard et al. (arXiv 1810.08240); Waudby-Smith and Ramdas, betting (arXiv 2010.09686); Waudby-Smith et al.,
    design-based anytime-valid causal inference (arXiv 2103.06476).
  - "Anytime-Valid Inference in Conjoint Experiments" (arXiv 2610.28979): early stopping in >50% of runs, savings
    >25%. "Design-based anytime-valid inference with delayed outcomes" (arXiv 2603.25971). Ham 2024 dissertation:
    design-based confidence sequences.
- List side, from the seed: Blair and Imai 2012 design-effect test (asymptotic, superpopulation); round-3
  LE.r3.epsmin_lcb (superpopulation LCB, only Mississippi positive); LE.r3.cox_shi_prevalence_set;
  LE.r3.bi_test_published.

## Proofs (sketches, engine coordinate: the sensitive answer adds 1)

**Prop RI-1 (testable content of no design effect).** Each respondent has potential counts Y_i(0) and Y_i(1), and
tau_i = Y_i(1) - Y_i(0). Assume no liars and no false confessions.
- With no design effect, the control items answer the same in both arms. So tau_i equals the reported sensitive
  answer, which is 0 or 1.
- Conversely, any science with each tau_i in {0,1} is reproduced with no design effect by setting z_i = tau_i.
- Hence the minimum number of respondents with a design effect, over all sciences consistent with the potential
  outcomes, is #{i: tau_i not in {0,1}}.
- The testable null is the bounded null 0 <= tau_i <= 1.

**Prop RI-2 (exact cell test and LCB).**
- Deflation cell y (y = 0..J-1):
  - The wrong-way crossers are C'_y = #{Y(0) >= y+1, Y(1) <= y}.
  - Let U = #{i: Y_i(0) <= y}. Under complete randomization, the control count oc at or below y is Hyp(N, U, n0).
  - U = oc + ot - (crossers into the treated arm) + (...). The worst case allowed by C'_y <= j gives U* = oc + ot - j.
  - p*(j) = P(Hyp(N, U*, n0) <= oc) is valid, because the hypergeometric is stochastically increasing in U.
  - p*(j) is monotone in j, so the LCB is found by bisection.
- Inflation cells (y = 1..J) are symmetric: C_y = #{Y(0) <= y-1, Y(1) >= y+1}, U* = oc + ot + j, upper tail.
- Movers LCB = (max deflation-cell LCB) + (max inflation-cell LCB), each cell at alpha/(2J).
  - Deflation crossers have tau <= -1 and inflation crossers have tau >= 2, so the two sets are disjoint.
  - Within a direction, the max over cells is a lower bound on that direction's movers.
- Checked by brute-force enumeration of all assignments over 240 small populations (scripts/check_exact.py, run
  20261213T200813305185Z-60e68732):
  - no excess rejection at alpha in {0.05, 0.1, 0.2, 0.3};
  - max LCB noncoverage 0.048 at alpha = 0.2.

**Prop RI-3 (min-p permutation test).**
- Each cell's hypergeometric p at U = oc + ot is monotone in the outcomes. So min-p over the 2J cells is an
  effect-monotone statistic.
- The FRT at the sharp nulls tau = 0 (deflation side) and tau = 1 (inflation side) is therefore valid for the bounded
  null (Caughey et al. Thm 1a).
- The two sides are combined as 2 * min.

**AV validity.**
- AIPW pseudo-outcome with predictable arm means: E[phi_t | past] = g(Y_t(1)) - g(Y_t(0)). The only randomness is the
  assignment W_t ~ Bernoulli(p).
- Under H0 (tau_t <= 0 for all t), prod(1 + lambda phi) with predictable lambda in [0, 0.5/|L|] is a nonnegative
  supermartingale. Ville's inequality gives P(sup K_t >= 1/alpha) <= alpha.
- E2 averages 2J such processes, each valid under the bounded null. An average of e-processes is an e-process.

## Reproduction of the published test (round-3 lesson)
- My first "kict" was 2 * min of single-inequality z p-values. It is not what the R package does.
- I fetched R list `ict.test` (GitHub SensitiveQuestions/list, R/ict.test.R) and ported it to scripts/b2lib.py
  `bi_ict_test`:
  - Welch t per inequality;
  - GMS screening sqrt(n) pi / sd > sqrt(log n);
  - chi-bar-squared LR with the package weights;
  - printed p = min(1, 2 min(p.y1, p.y0)).
- Reproduced:
  - KCG97_1: 0.0443. The published kict is 0.0439, which uses z rather than Welch; per inequality 0.0222 vs 0.0219.
  - RIS16: 0.0030 (published .003).
- Bug found and fixed: the df = 0 chi-square tail must be 0 (R `pchisq(x, 0, lower.tail=FALSE)` = 0). Before the fix
  the port showed spurious non-monotone power.
- Dropped claim: my naive "kict-style" emulation over-rejects (up to 0.124 null rate in the sim). This is about my
  emulation, not the package; the real ict.test port stays at or below 0.054 (no null cell above 0.05 + 2 MCSE).

## Results (run folders under results/)

**Valid run folders:**

| Run | Script | Contents |
|---|---|---|
| 20261213T200813305185Z-60e68732 | check_exact | enumeration |
| 20261213T201921244778Z-e7b12656 | ri_real | fixed port; 31 datasets and placebos |
| 20261213T201928521328Z-85e25f18 | sim_ri | fixed port; no exact_minp; earlier draw of the populations |
| 20261213T202547108308Z-f634e612 | av_real | |
| 20261213T203046030966Z-61f8c650 | av_equal_power | |
| 20261213T202352080620Z-565031a0 | sim_ri | with exact_minp; source of the B2-RI simulation headline |

**Superseded (kept, do not use):**

| Run | Script | Why superseded |
|---|---|---|
| 20261213T200943273997Z-30cd6468 | ri_real | no ict port |
| 20261213T201042837644Z-9eee6666 | sim_ri | no ict port |
| 20261213T201301935632Z-6c96c1bd | ri_real | status error: int64 JSON |
| 20261213T201315353215Z-e7b12656 | ri_real | buggy df=0 tail |
| 20261213T201330719630Z-85e25f18 | sim_ri | buggy df=0 tail |

**Real data (31 datasets in listdata.datasets()):**
- Rejections at 5%:
  - ict.test port: 2 (KCG97_1 0.044, RIS16 0.003);
  - Blair-Imai Bonferroni: 1;
  - exact Fisher cells (Bonferroni): 1 (RIS16 0.016).
- Exact min-p values: RIS16 0.019, KCG97_1 0.185.
- Movers LCB95:
  - positive only for RIS16: 3 deflation movers of 1319 (0.23%);
  - the plug-in eps_min is 3.06% there, and the plug-in is positive in 14 of 31.
  - This agrees with round-3 LE.r3.epsmin_lcb (only Mississippi), now as an exact finite-sample count.
- Placebo null rates (620 each):
  - exact: 1.6% (tau=0) and 1.3% (tau=1);
  - ict.test: 2.3% and 2.4%;
  - BI Bonferroni: 1.9% and 1.5%;
  - naive kict emulation: 6.0% and 6.9%.

**Sim (fixed port):**
- Max null rate: exact 0.0275, ict 0.054, BI Bonferroni 0.034.
- Mean power over the 81 alternative cells: exact 0.125, ict 0.175, BI Bonferroni 0.146.
- By N:
  - N = 200: 0.048 vs 0.103;
  - N = 500: 0.128 vs 0.177;
  - N = 1000: 0.199 vs 0.245.
- LCB max noncoverage 0.032.
- Exactness costs power, mostly from discreteness and the Bonferroni over 2J cells.

**Sim with exact min-p (run 20261213T202352080620Z-565031a0; the headline uses this run):**
- The populations are drawn afresh, so the numbers differ slightly from the run above.
- Max null rate: exact Bonferroni 0.018, exact min-p 0.027, ict 0.052, BI Bonferroni 0.041.
  - No valid test has a null cell above 0.05 + 2 MCSE.
  - The naive kict emulation reaches 0.159 and has 21 of 36 null cells above that line.
- Mean power over the 81 alternative cells: exact Bonferroni 0.125, exact min-p 0.131, ict 0.173, BI Bonferroni
  0.142.
- By N (exact min-p vs ict):
  - N = 200: 0.064 vs 0.089;
  - N = 500: 0.146 vs 0.202;
  - N = 1000: 0.185 vs 0.227.
- LCB max noncoverage 0.026.
- The min-p permutation test recovers only a little of the power gap.

**Anytime-valid (av_real, 400 sequences per dataset):**
- 25 of 31 datasets have an observed one-sided z > 1.645 ("claim datasets").
- E1 at equal power: E[min(T, N)] / n_fixed(same power) has median 0.53 (range 0.43-2.19), below 1 in 18 of 25.
- To reach 80% power with no horizon, the 80th percentile of T is a median 2.09 times the fixed n80 (1.77-2.28).
- Power at the fielded N: 0.90 vs 0.98.
- Null maxima: E1 4.25%; E2 3.25% (tau=0) and 2.25% (tau=1).
- Peeking a fixed z test every 50 respondents: 24.4% mean, 37.5% max.
- Design-effect monitoring power at N: E2 0.030 vs ict 0.122 vs exact 0.070. For RIS16: 0.405 vs 0.868 vs 0.662.
- Limitation: the alternatives use the selected datasets' observed effects as the truth.

## Hypotheses tried and dropped
- Exact CI for the number of holders by enumerating type tables. Too heavy for N ~ 1000, and the Wald interval is
  near-exact at these N.
- Neyman variance identified under the Blair-Imai structure: S_tau^2 = K(N-K)/(N(N-1)). It gives about a 3% SE
  reduction for the SATE. Minor and essentially known.
- Universal-inference robust bounds on prevalence: overlaps the round-3 moment-inequality work (Cox-Shi).
- Adaptive Neyman allocation for sequential lists: about 0.3% gain, negligible.
- Peeking inflation as a stand-alone idea: generic (Armitage). Kept only as a comparator line in B2-AV.
- "kict-style" over-rejection: dropped. It came from my emulation, not the package.

## Held-out compliance
- Every bound that allows a design effect (movers LCB, cell tests) is stated under NoLiars + NoFalseConfessions.
- I first noticed that the E1 existence e-process could be read as robust to liars if the design effect were
  restricted to deflation. That would relax the design effect and no-liars together, which is the held-out question,
  so I stopped that line. E1 is stated only under the standard assumptions: no design effect, no liars, no false
  confessions.
- No model with contaminated, misclassified or random answers was used.

## Closest known work per idea
- B2-RI:
  - Caughey et al. 2023 (bounded nulls, quantiles of individual effects); arXiv 2611.00607; Rosenbaum attributable
    effects.
  - On lists: Blair-Imai 2012 and round-3 LE.r3.epsmin_lcb. The exact finite-population form and the
    count-of-movers bound for lists were not found.
- B2-AV:
  - Waudby-Smith et al. (arXiv 2103.06476); Howard et al. (arXiv 1810.08240); conjoint anytime-valid (arXiv
    2610.28979).
  - Nothing on list experiments was found.
