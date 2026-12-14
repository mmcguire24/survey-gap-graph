# Estimands agent: notes (2026-12-13)

Angle: estimands the frame lacks (contrasts, ratios, sensitivity bias, joint distribution), with sharp LP bounds
under relaxed assumptions. All scripts use numpy/scipy only and the counts in `../engine/data/lists.json`; nothing
outside this folder was changed. Bounds are population (plug-in) bounds, with no sampling inference.

## Files
- `mlp.py`: a multi-arm latent-type LP (types are tuples of named potential outcomes, each arm observes a function of the type). Same pattern as `engine/listlp.py`.
- `e1_shared_control.py`, `e1b_differential.py`: EST1 (two lists sharing a control arm). About 2 minutes.
- `e2_groups.py`: EST2 (differences and ratios across independent groups). About 1.5 minutes.
- `e3_sensitivity_bias.py`: EST3 (direct question plus list, calibrated on the admitters). Simulation only.
- `e4_joint_traits.py`, `e4b_common_de.py`, `e4c_moment_check.py`: EST4 (joint distribution of two traits).
- `*_results.json`: the raw outputs. `make_ideas.py` writes `ideas.json`.

## Main findings
1. **The shared control arm adds nothing (gluing).** Under assumptions that each involve only one arm, the joint LP
   bound on piA - piB equals the difference of the two separate bounds. This holds in all 27 cells checked on
   KCG97, MPY14 and AALL. Assumptions that link the arms tighten the bound:
   - One design-effect budget for the experiment (the union) helps somewhat. At eps 0.05 it raises the breakdown
     for the sign from 0.087 to 0.144 (KCG97).
   - A differential design effect kappa = P(y1A != y1B) is the parameter that matters. At kappa = 0 with no liars,
     the difference is point identified by the gap in treated means, whatever eps is.
   - The published KCG97 contrast (affirmative action angers more people than a black family moving next door)
     survives every relaxation tried.
   - The MPY14 contrast (0.039) needs kappa < 0.013, plus a liar rate common to both items.
   - The AALL contrast (0.140) needs kappa < 0.035. With independent liar caps of 0.25 it is not signed even at
     kappa = 0.
2. **Ratios under proportional lying (an import from epidemiology).** With a liar rate common to the groups and a
   zero mean design effect, pi_0/pi_1 = DiM_0/DiM_1 for any liar rate (AALL: 1.63 against [0.81, 3.26] with
   group-specific caps at delta 0.5). With a common mean design effect, the sign of the difference holds iff
   |m_0 - m_1| < |DiM_0 - DiM_1|. Breakdowns: KCG97 0.427, AALL 0.140, LPS16 0.076, MPY14 0.039, MGJ15 0.017,
   FGMR16 0.008. Group-specific misreporting leaves 5 of 6 real contrasts unsigned at eps 0.025.
3. **Sensitivity bias with calibration on the admitters.** The admitters' list contrast identifies their mean
   design effect. Linking the deniers' mean design effect to it (within kappa) narrows the S bound from 0.343 to
   0.126 at kappa 0.05 (simulation, eps 0.05, delta 0.1, truth inside). The joint data without the link narrow it
   only 5%. Failure mode: a design effect only among deniers passes Aronow et al.'s placebo test exactly, yet puts
   the truth outside the kappa 0.05 bound.
4. **A both-items arm.** It point-identifies P(both) under the standard assumptions, by recursion or by a
   second-moment formula. It is fragile:
   - With item-specific design effects of 2.5%, the sign of the association is lost.
   - With a design effect common to the three treated arms, the sign survives eps 0.1 at kappa = 0 but not at
     kappa = 0.01.
   - The moment estimator is off by (E[y0^2] - E[y1^2])/2: +0.029 for a 3% one-item drop.

## Cross-cutting point
For any contrast estimand, the per-list relaxations (eps, delta) that the joint bound uses are the wrong sensitivity
parameters. Robustness is governed by **differential** misreporting: kappa between arms or groups, and the
difference in liar rates. A paper on contrasts in list experiments could unify EST1 and EST2 around this. Report
kappa* (the largest differential design effect that keeps the sign) next to the usual eps breakdown.

## Prior-work checks (short; the OpenAlex daily budget ran out after one semantic search, the rest via web search)
- Aronow, Coppock, Crawford & Green 2015 (JSSAM; arXiv 1312.1268): their admitter placebo test is a yes/no check,
  with no estimate or bound of the design effect. Read via fetch.
- Riambau & Ostwald 2021 (PSRM 9(1): 172-179): placebo statements equalise list length against mechanical
  inflation. This is the closest relative of the common-design-effect logic.
- Hatz & Randahl 2024 (arXiv 2409.17195): sensitivity bias that varies across subgroups, by simulation, with no
  bounds.
- Jiang & VanderWeele 2014 (AJE): with perfect specificity, multiplicative measures survive imperfect sensitivity.
  Related to the classic risk-ratio result that EST2 imports.
- Randomized response for several attributes: Tamhane 1981 (JASA), Christofides 2005 (Metrika). Item count papers
  found estimate each item separately.
- Not found: list-experiment bounds on contrasts, ratios, sensitivity bias under design effects, or joint
  prevalence. Treat this as "not found in a short search", not as established novelty.

## Not done / open
- Real joint direct x list data for EST3. The ACCG15 microdata would be needed: the CRAN `list` package's
  combined-list example, or the replication files. Not fetched.
- Global vs group-specific eps for subgroup regressions. An overall budget lets an adversary concentrate the design
  effect in one group, which widens subgroup contrasts. Not run.
- Sampling inference for any of these: the bounds are plug-in only.
- Whether the six "illustrative" pairs in EST2 are independent samples was not checked. They are used only as
  numerical illustrations of two groups.
