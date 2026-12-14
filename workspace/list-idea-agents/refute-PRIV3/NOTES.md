# Refutation of PRIV3 (list designs as one-sided privacy mechanisms), 2026-12-13

Scripts (numpy/scipy only, independent of the proposer's code):
- `check.py`: closed form vs LP for delta_min; hockey-stick (standard approximate-DP) delta_min; two-sided version;
  efficiency of DiM vs efficient (ML) estimator vs one-sided RR and Warner at equal eps; bootstrap of GLYNN13's LR.
  Output `check_results.json`.
- `real_frontier.py`: for each of the 31 real lists, the DiM-optimal rival at the same (eps_int, delta) and the
  holders' privacy distribution under both. Output `real_frontier_results.json`.

## 1. Math

**Definitions.** Exposure delta = f(J) = P(Y0 = J) is well defined as the share of holders whose report J+1 fully
reveals them, but only under independence of trait and control count. In general it is P(Y0 = J | Z = 1), which
the control arm does not identify. The LR f(r-1)/f(r) is the right pointwise object, and with delta it is the
"probabilistic DP" (privacy-loss-tail) notion, restricted to one direction. One-sided DP (only the holder -> non-holder
direction protected; report 0 exposes non-holders and is treated as harmless) is an existing concept: Kotsogiannis,
Doudalis, Haney, Machanavajjhala, Mehrotra, "One-sided differential privacy" (ICDE 2020, https://arxiv.org/abs/1712.05888),
and Lanke (1976) already argued that only protection of the sensitive group matters for RR. In two-sided (standard)
LDP no finite list is eps-LDP, because report 0 has zero holder probability and report J+1 has zero non-holder
probability. With two-sided pointwise (eps, delta) the optimum is symmetric (J=4, e^eps=3: delta 0.059, f
peaked in the middle), not geometric.

**Proposition reproduced.** Chaining f(r) <= e^{eps(J-r)} f(J) and summing gives f(J) >= (E-1)/(E^{J+1}-1), with
equality only when every constraint is tight, i.e. the truncated geometric pmf. LP and closed form agree for every J
in 2..5 and e^eps in {2,3,5,10}. J=4, e^eps=3 gives delta_min = 2/242 = 0.00826, with f = (0.669, 0.223, 0.074, 0.025,
0.008). The minimum of the standard hockey-stick delta (holder -> non-holder) is the same in every case, so the
result does not depend on the probabilistic vs standard definition. The proof is one line.

**Is it GRS?** No, not literally. Ghosh, Roughgarden & Sundararajan (2009/2012) prove universal *utility* optimality
of the geometric mechanism under pure eps-DP for count queries. Here the question is the minimum delta for a
*bounded-support* additive noise, and that is the discrete one-sided twin of the truncated Laplace mechanism (Geng, Ding, Guo &
Kumar, AISTATS 2020, https://arxiv.org/abs/1810.00877). Their density decays at rate e^eps and the top interval of
width Delta carries mass delta, with A = (Delta/eps) log(1 + (e^eps - 1)/(2 delta)). Inverted, delta = (e^eps - 1)/(2(e^{eps A/Delta} - 1)),
the same form as (E-1)/(E^{J+1}-1), with J+1 in place of A/Delta and a factor 2 for two tails. So the closed form and the
geometric extremal are an import of known DP structure. The list-specific novelty is the mapping (control-count pmf =
bounded additive noise on a 0/1 query) and the remark that nested-threshold items can realise any pmf.

**Variance comparison: the main break.** "Equal privacy" is not quite equal: the list gets (eps, delta > 0) while
one-sided RR gets (eps, 0), and Warner is two-sided and so strictly more private. Both of these favour the list, so
the direction of the claim survives. The magnitude does not, because the 2.6 to 5.2 times figure mixes three things:
- **Estimator.** The proposer uses difference in means. The efficient (ML) estimator at the same geometric design
  and a 50/50 split needs 2.3 to 3.0 times RR1's sample, not 3.9 to 5.2 (J=4, e^eps=3: 3.0 vs 5.2). With the
  optimal split (about 40% control) it needs 2.2 to 2.9 times.
- **Unknown noise.** With f known (a known-distribution control variable, as in the Poisson ICT of Tian et al. 2014), a
  geometric list is *at least as efficient as one-sided RR*: ratio 0.75 to 0.998. This is exact: every interior report
  of a geometric list has LR e^eps, so the list is one-sided RR with a = e^-eps plus an extra fully revealed cell.
  The whole efficiency gap is the cost of learning f from a control arm, as in Greenberg et al.'s (1969)
  unrelated-question RR with an unknown innocuous prevalence. It is not a property of the privacy mechanism.
- **Liars.** The same no-liar, full-trust assumption is used for both. That is fair, but it is also the reason the
  comparison says nothing about the main practical argument for lists.

The general claim "lists are less efficient than RR" is old lore. Rosenfeld, Imai & Shapiro (AJPS 2016) found RR the
least biased in the Mississippi validation, and Blair, Imai & Zhou (JASA 2015) discuss the trade-offs. I found no
equal-privacy formal comparison.

**Real designs "dominated at the same privacy": misleading.** The rival matches only the two worst-case summaries
(max interior LR, f(J)). To cut Var(Y0) it pushes every interior report up to the worst-case LR. The holders' mean
posterior (prior 0.2) rises in 29 of 31 lists (median 0.378 -> 0.490). For GLYNN13 the rival puts 100% of holders at
posterior >= 0.8, against 36.6% for the real design. Lower DiM variance means more information about each
respondent, so the "free 46% variance saving" is bought with average-case privacy. Under any non-worst-case measure
(mean posterior, mutual information, Kowalczyk's DPP distribution) the real designs are not dominated.

**Real-list numbers.** I reproduced KCG97 delta = 227/589 = 0.385 and GLYNN13 LR(4) = 304/11 = 27.6. The bootstrap
95% interval for GLYNN13's LR is [16.9, 60.8], so it is large but rests on 11 control respondents. Five lists
(GLYNN13, AMJ14_1, LPS16_2, RIS16, ACCG15_1) have an interior LR that rests on a control cell of 15 or fewer. All of
these are plug-in figures and assume trait-control independence.

## 2. Prior work (closest first)
1. Kowalczyk, Niemiro & Wieczorkowski (JSSAM 2021; 2025 slides,
   https://kongres2025.stat.gov.pl/Content/Docs/Prezentacje/Sess22/01_Kowalczyk_Wieczorkowski_final.pdf): DPP =
   P(Z=1 | Y=y) for ICT with a known-distribution control variable. They note the variance-privacy trade-off but do
   not optimise it. Close in spirit.
2. Jaworski & Zielinski 2024 (https://arxiv.org/abs/2410.14301): Poisson ICT that chooses lambda so the posterior is at most tau with
   probability at least delta. This is a design-for-privacy rule, but posterior-based, with no LR, DP or geometric
   form.
3. Tian, Tang, Wu & Liu 2014 (SMMR, https://doi.org/10.1177/0962280214563345), and Christofides & Manoli 2019 "ICT with
   no floor and ceiling effects": the ceiling "defect" exposing holders is known and designs exist to remove it.
4. Leysieffer & Warner 1976 (JASA, "Respondent jeopardy"), Lanke 1976: LR/jeopardy-constrained optimal RR designs,
   one-sided.
5. DP side: Geng et al. 2020 truncated Laplace (the bounded-support delta formula); one-sided DP (Kotsogiannis et al.);
   Kairouz, Oh & Viswanath 2016 (https://arxiv.org/abs/1407.1338), where RR is optimal for binary inputs at high privacy;
   GRS 2009/2012.

No paper was found that states the LR-based (eps, delta) analysis for finite J-item lists, delta_min for lists, or an
equal-privacy list-vs-RR comparison. The OpenAlex and web searches returned none.

## 3. Verdict: holds with caveats (partly already known)
- (a) is correct, but it is a one-line result that is the discrete one-sided form of the known truncated-Laplace
  delta/support trade-off. The qualitative point that the ceiling exposes holders is decades old. The new part is
  only the explicit list mapping and the numbers.
- (b) holds in direction, but the 2.6 to 5.2 times figure is overstated by the DiM estimator (efficient ML: 2.2 to
  3.0 times). The gap comes entirely from estimating the control pmf, not from privacy: with f known, the geometric
  list is as efficient as one-sided RR. This reframing is the genuinely new and publishable piece: privacy-optimal
  lists are exactly one-sided RR with an unknown device.
- (c) The descriptive audit (median 11%, KCG97 38.5%, GLYNN13 27.6) holds and is useful. The "dominated at equal
  privacy, 46% less variance" claim should be dropped or restated: the rival leaks more on average in 29 of 31 lists.
