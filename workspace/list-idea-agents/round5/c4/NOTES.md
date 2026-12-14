# c4 notes (round 5, angle: order and spillover across lists)

Angle from `seed/mechanisms_map.json`: designs that make multi-list designs (including the 2x2 factorial of two
cross-randomized lists) robust to carry-over between lists; what one-directional spillover allows; what the ACCG and
AMJ order randomizations show.

Every model, simulation and real-data reading here keeps no liars and no false confessions, and no within-list
design effect for a respondent not yet exposed to another list's sensitive item. Only cross-list spillover (or an
order-dependent design effect, read with no liars and no false confessions held) is relaxed. No misreporting model
is used anywhere.

## Ideas (final)
- c4-1 (extend): with list A answered before list B and independent draws, spillover from A's treatment onto B's
  control count that does not depend on B's arm leaves the factorial joint prevalence point-identified, whatever its
  size; bias comes only from arm-interacting spillover (E[(c_A+s_A)Delta]) or two-directional spillover (E[dA dB]).
  LP: sign of the association lost at 1.20% (arm-interacting budget) vs 1.30% (unrestricted one-directional budget);
  width 0 under additive spillover in 6 of 6 scenarios. ACCG: no spillover detected (randomization tests, Holm),
  backward pairs as negative controls.
- c4-2 (extend): DiM_k bias = sum over earlier lists of rho_jk * sigma_jk (assignment correlation times mean
  additive spillover); independent draws make spillover noise. AMJ's one-draw two-block-order design identifies
  p1, p3 and sigma_34 only (3 of 13 parameters); its placebo list in order 2 estimates -sigma_34 (+ the impossible
  item's own design effect) under reading R1; 0.112 (SE 0.051), Holm 0.17 over 6 tests.
- c4-3 (fill): doubly centred factorial estimator IC[(Y_A - m_A)(Y_B - m_B)]: same target under the same
  assumptions, SE about 1/3 of the raw contrast (simulation 0.072 vs 0.232; ACCG median ratio 3.35 over 20
  pair-waves); removes arm-interacting spillover bias unrelated to A's count; does not help with two-directional
  spillover (coverage 0.41 there, raw 0.88).

## Hypotheses evaluated (pre-listed in ademp_plan.md unless marked)
c4-1 simulation: H1 raw contrast unbiased under additive one-directional spillover: held (bias -0.0049, MC SE
0.0033). H2 bias under arm-interacting spillover equals the closed form: held (-0.094 vs -0.095). H3 covariance form
unbiased under arm-interacting spillover independent of A: held (0.0018). H4 interaction test of Y_B has size 5%:
held (0.046, 0.050). H5 that test has power under D2/D3: FAILED, rejection 0.062 at n=2000 (E[Delta] about -0.025);
kept as a lead, not a headline. H6 two-directional bias equals E[dA dB]: held (+0.174 vs +0.170).
Identification: added after the first run, one-item-move LP variants (0.0208 / 0.0327) and a randomization test of
summed squared z over pairs.
c4-2: H1 formula held for one draw, rho=0.25 and independent draws; H2 independent draws unbiased held (max |bias|
0.0022); H3 order-contrast size held (0.04-0.05 in null runs); H4 variance ratio about 2 held (2.06, 1.98).
c4-3 (M2b added after the first simulation run): unbiased with nominal coverage under D0, D1, D3 held; SE ratio > 1
held.

## Dropped or stopped
- Robustness of ACCG results by `firstbyone`: dropped, because firstbyone = 2*list1treat + directsfirst exactly in
  both waves (checked in c4_1_real.py), so it carries no list-order information. ACCG list order within the list
  block is therefore taken as fixed 1-5 (assumed; the seed gives no list-order variable). If the order was in fact
  randomized, the backward-pair negative controls are no longer impossible-by-timing and c4-1's real-data headline
  should be reread.
- STOPPED (held-out question): using the ACCG direct answers as a conditioning variable or as a validation record
  while spillover or an order-dependent design effect is allowed. Any such use needs a model of how the direct answer
  differs from the truth (misreporting), and combining that with a relaxed design effect is the held-out question.
  The ACCG direct-block order test is reported only as an effect on control counts and on the DiM, with no liars and
  no false confessions held; nothing about misreporting is computed.
- A first c4-2 simulation run clipped counts at the bounds and set rho = 0.5 where 0.25 was meant; superseded.
- Optimal (variance-minimizing) centring constants for c4-3: not tried (lead).
- A "both-sensitive-first" arm to identify arm-interacting spillover directly: not worked out (lead).

## Tools and reproducibility
- Every reported number comes from a run inside runstamp.Run with root = c4/results/. All scripts were re-run on
  2026-12-14 (stamps 20261214T02...) with helper modules (c4common.py, simplex.py) and bounds/data/lists.json
  hashed into each manifest; the numbers are identical to the 2026-12-13 runs, which are superseded (one of them,
  c4_2_sim, had a script edited after its run).
- Control distributions for the synthetic populations are loaded through listdata.load("ACCG15_3"/"ACCG15_4",
  coordinate="raw"). Respondent files (ACCG main/replication, AMJ wave 2) are loaded with pandas; they are not in
  listdata. ACCG's 10 published list estimates and SEs (Tables 3, 6) reproduced 10 of 10; AMJ list 1 counts equal
  listdata AMJ14_2.
- bounds/listlp.py models one list (types y0, y1, z, w), with no cross-list spillover types, so the two-list LP
  over 1280 types is my own. It is solved with a numpy simplex written when scipy was missing; scipy is now
  installed and every one of the 2556 LP solves in c4_1_identification.py is cross-checked against HiGHS in the same
  run: max abs difference 4.4e-15; 13 status disagreements (numpy infeasible, HiGHS feasible), all at bisection
  points within 3e-7 of the smallest feasible budget in the "additive_spill" scenarios (a tolerance effect), none at
  a reported number. The simplex also matches vertex enumeration on 300 of 300 random LPs.
- min_design_effect was not used (no single-list design-effect question here). artefact_check.py works on aggregate
  lists; the cross-list patterns here are respondent-level, so I used re-randomization of every list's treatment
  column (500 draws) and backward pairs as negative controls instead.

## Closest known work seen
- Transue, Lee and Aldrich 2009 (Political Analysis), treatment spillover across survey experiments in one
  questionnaire: closest to c4-2 (general advice to randomize independently; no list-specific formula).
- Glynn 2013 (double lists), Lepine et al. 2020 (double list, fixed order), Blair and Imai 2012, Aronow et al. 2015.
- Seed: LE.r3.factorial_joint_identified, LE.r3.factorial_designs_compared (round 3's spillover model is not in the
  seed, so I could not check which form it used), F2T-D / LE.f2t_d.pooled_bias_decomposition, LE.f5_4.lict_crossover,
  Grizzle 1965 (carry-over in crossover trials), LE.des5.placebo_known / placebo_silent_failure.
- Covariate adjustment in factorial designs (Lu 2016; Lin 2013; Lei and Ding 2020): the general device behind c4-3.
- Interference literature (Rosenbaum 2007; Aronow 2012; Bowers et al. 2013): interference between units, not
  between experiments on the same unit.

## Not available here
- AMJ's within-block list order (reading R1 = numbered order assumed); the c4-2 placebo reading depends on it.
- ACCG's list order within the list block (assumed fixed 1-5).
