# Findings and graph fixes (2026-12-13)

## Gap cards
- LE-C1 (bias-aware BCM 2020 meta-analysis): formulas hold, numbers wrong. Under BCM's Bayesian model with the
  duplicated Kiewiet de Jonge rows removed, Delta* at |mu| - 1.96 se is: vote buying about 2.3 pp (3.1 pp one-sided 5%),
  turnout 0 (0.2 pp one-sided; 95% interval -0.014 to 0.143), religious prejudice 0. The card's 1.4 pp for turnout
  came from a DerSimonian-Laird se (0.033 vs 0.039) and a one-sided 1.645. BCM Table 4 reproduced. Delta is total
  per-study list bias, so the card need not assume no liars. Novelty partly known (Turner 2009, Mathur and VanderWeele
  2020, Manski 2019). About 1.1% ceiling liars or 9% random answering erases vote buying.
- LE-C2 (ceiling/floor liars + top-biased error): closed form proved, but only when the counts pass the BI
  inequalities; otherwise the set is empty (Ahlquist AMJ14_1 and AMJ14_2). Exact LP matches to 8e-16 on 400
  populations. On 12 consistent lists the lower bound drops 0.008 to 0.145. Needs top-biased error independent of
  the trait. Novelty open.

## Ideas that held up
- DES1 mirror arm (with caveats; partly known: Chaudhuri and Christofides 2006).
- EST1 contrast bounds sharing a control arm (proved; kappa* = Delta/J). EST3 admitter calibration (with caveats).
- DX2 untestability lemma (32/32 lists). EXP4 TV lemma (32/32). F2T-B (modest).
- FP3 breakoff only under monotone breakoff (19.48x reproduced; two-sided 1.02 to 1.97x).
- F5-3 BCM multiplier 15.0, 30,000 (SE 4.24); the agent's 15.3 / 30,700 refuted.

## Ideas that did not hold
- PRIV3 dominance claim broken on 31/31 lists (refuter used unmirrored counts on 9 NO-coded lists); efficiency gap
  2.2 to 3.05x RR. PRIV4, PRIV5, EXP1 dead. DX1 headline is an artefact (RV = gap/(J+1)). PRIV1, PRIV2, EI1, DX4
  weakened. FP2 "3% top error = 10% liar cap" is a units artefact. F5-5 closed form overstates bias about 2x.
- Known already: DES5 (Riambau and Ostwald), EST2, DX3 (Blair and Imai 2012 sec 3.1.4).

## Rejected-lead rationales
- F2 "none anchored to a question": refuted, 6 F2 leads match record questions.
- Conditional-randomization averaging: too narrow under a shared design-effect budget (0.4614 vs 0.5256); holds for a
  liar cap. F4 dq_list_consistency: bias 0 (proved).
- "Only Mississippi rejects" (Bonferroni BI test) and "15 lists refute Li" (14 distinct lists, point infeasibility)
  are both true; they test different things.

## Graph fixes (not applied; the other session owns these files)
1. Profile: LT.design_effect_test.tests -> [LA.no_design_effect]; LT.ceiling_floor_check.tests -> [];
   LA.no_liars.tested_by -> [LT.validation].
2. Drop "LA.control_betabinomial implies LA.control_binomial_mean".
3. Split LA.bounded_design_effect into a share term and a mean term (RIS16 at 0.05: [0.394, 0.618] vs [0.368, 0.468]).
4. Liar formals are written relative to Y(0), which restricts the design effect; rewrite relative to the
   treatment-arm control count. le-W2092564267 R9 is contradictory.
5. Add an LA term for control-count independence (silently used by le-W2092564267 R7, R9 and le-W7241984361 R2).
6. F4 recount: no liars is never singled out (0 of 24 entries; 11 significant validation gaps over 10 datasets are
   liars-or-design-effect jointly). No design effect: 11 entries from counts alone, 10 only jointly via validation.
7. Duplicates: 1991 NRPS (le-W2092564267 L1 = le-W2954474928 L1); Mississippi 2011 (le-W1935171624 L1 =
   le-W2773298992 L1). le-W3047349512 R4/R5 double-count Gonzalez-Ocantos.
8. Ghana koose (le-W3014448506 L2) and Russia (le-W4327605330 L13-15) are coded as validation but compare to direct
   answers. le-W2946312248 L4 has a coding or transcription error.
9. Add estimand LQ.prevalence_contrast; profile terms for mirror arm, benchmark arm, forced-response hybrid.
10. DX3 novelty -> le-W2092564267 R6. DES1 source tiered "applied", should be methods. DES4 cites Chou, Imai and
    Rosenfeld as 2020; it is 2017.
11. Field README stale: says idea 2 not built; 24 vs 25 public lists (le-W2092564267 L3); Ahlquist L1/L2 marked not
    public but their counts are in bounds/data.
12. Holdout conflict: the bounds engine commit already contains joint no-liars + design-effect results
    (bounds/README.md, examples/mississippi_eps_min.json, Prop 5 test, findings.py).
13. Big idea 2 Doc: Li match holds on 17 lists, not 31; "every assumption linear" refuted (bilinear independence,
    Li monotone needs a search, direct-question floor not in the engine).

Side note: re-running round 2 refuter scripts rewrote /mnt/project-files/list-idea-agents/round2/refute-error/
r1_results.json and r2_results.json (deterministic scripts, same inputs).
