# Refuter notes: contrasts and diagnostics (2026-12-13)

Scripts here, numpy/scipy only, read-only imports of `../engine/listlp.py`, `../estimands/mlp.py` and
`../diagnostics/common.py`: `r1_est1_gluing.py` (3 s) and `r2_dx1_dx3_est2.py` (a few seconds).

## EST1: shared control arm, gluing, kappa. Holds, but it is a short lemma plus a closed form
- **Proof of gluing.** Every assumption that involves one arm is a linear restriction on the marginal of
  (y0, y1A, zA, wA) or of (y0, y1B, zB, wB). The control arm fixes the y0 marginal at q0 in both.
  - Given any feasible A-marginal and B-marginal, the coupling P_A(.|y0) P_B(.|y0) q0(y0) is feasible for the joint
    model, so min(piA - piB) = min piA - max piB.
  - This covers liar and false-confession caps whether they are global or per stratum, and per-item TV and mean
    design effects. A cap counts as "global" only within one item; it is still a one-arm restriction.
- **Rerun.** 45 cells (3 real pairs and 6 random DGPs x 5 mixed assumption sets: global or stratum liar and FC caps,
  TV and mean design effects). Largest gap between the joint and differenced bounds: 3e-15. No counterexample is
  possible.
- **Cross-arm assumptions do not always help.**
  - A pooled liar cap or pooled FC cap, added on top of the per-item caps, changed nothing.
  - "Same liars on both items" changed nothing either, on any pair tried.
  - So "only cross-arm assumptions can help" is right, but whether one helps depends on the case.
- **kappa\*.** With no liars and no false confessions the LP gives Delta +- J*kappa, so kappa\* = Delta/J exactly:
  - KCG97 0.4269/3 = 0.142
  - MPY14 0.0393/3 = 0.0131
  - AALL 0.1403/4 = 0.0351

  The LP adds nothing to this closed form at delta = 0. kappa = P(y1A != y1B) is a cross-world quantity: each
  respondent sees one list, so it is untestable. "KCG97 survives every relaxation" means kappa\* is above the 0.05
  search cap. Every share in the joint model obeys kappa <= 2 eps.

## EST2: ratio = DiM0/DiM1 under a common liar rate and zero mean design effect. Holds; already known as an import
- The algebra is one line: DiM_g = pi_g (1 - r) + m_g + (1 - pi_g) g_FC.
- It needs only zero MEAN design effects, not zero TV, and perfect specificity (no false confessions).
- It breaks with a common nonzero mean design effect (true ratio 2 vs 1.875 at m = 0.02, r = 0.3) or a common FC
  rate (1.872 at 0.02).
- **Prior work.**
  - Epidemiology: Copeland, Checkoway, McMichael & Holbrook 1977, AJE (doi 10.1093/oxfordjournals.aje.a112408),
    the standard misclassification-bias reference for relative risk. The perfect-specificity exception is textbook;
    I did not read Copeland et al.'s text to confirm the exact statement.
  - Jiang & VanderWeele 2015, AJE 181(1): multiplicative measures are unbiased when specificity is 1.
  - Hatz & Randahl 2024 (arXiv 2409.17195, read): additive framing only, with uniform polarity as the condition.
    No ratio result and no proportional-misreporting condition.
- **New** only as an explicit list-experiment statement.
- **Data problem.** 3 of the 6 illustrative "groups" (KCG97, MPY14, AALL) share one control arm (identical n0).
  They are two items in one sample, not independent groups. So a "common liar rate" there means common across
  items, a different and less plausible assumption. The breakdowns 0.427, 0.140 and 0.039 are just |DiM0 - DiM1|.

## DX1: fragility LP. The LP is correct; the headline "list beats direct is most fragile" is an artefact
- **The LP is right.**
  - The objective max(moved, confessor) counts each respondent once.
  - Leaving liars free is harmless: a liar can always be swapped for a truthful non-holder with the same
    (y0, y1). The observations are the same and pi is lower, so liars never help the adversary.
- **Coordinates are right.** All 6 lists are affirmative = True, so no mirroring applies, and the direct rate
  compares with the same-coded pi.
- **But for the three ACCG15 claims, RV_any = (DiM - c)/(J+1) exactly.** One respondent who moves by J AND falsely
  confesses shifts the mean by J+1. So the fragility is just the point-estimate gap rescaled:

  | List | RV_any | (DiM - c)/(J+1) | z of the gap (direct rate fixed) |
  |---|---|---|---|
  | ACCG15_2 | 0.0024 | 0.0024 | 0.19 |
  | ACCG15_5 | 0.0047 | 0.0047 | 0.32 |
  | ACCG15_4 | 0.0087 | 0.0087 | 0.60 |

- **These are not claims anyone could make.** The gaps are statistically zero: z = 0.19, 0.32 and 0.60, with the
  direct rate treated as fixed. DX1 creates a claim whenever DiM > direct rate. "Most fragile class" therefore
  restates "the gap is tiny". Only IPG15 and CRAN_mexico have z > 1.96 (RV 0.060 and 0.078, about 1.7 to 2.4 times
  gap/(J+1)).
- **The TV-share metric is driven by worst-case movers that shift J items.** Report gap/(J+1) next to it.
  Existence claims are not like this: there, support constraints bind and RV is 2 to 4 times gap/(J+1).

## DX3: undetectable design-effect patterns. Holds by construction; essentially known
- **Holder deflation and non-holder inflation.** These keep Y1 - y0 in {0, 1} for every respondent, so the sandwich
  F1(y) <= F0(y) <= F1(y+1) holds by construction.
  - Stronger: each pattern produces exactly the q1 of a no-design-effect model with liars (holders who drop one item
    report y0) or with false confessors (non-holders who add one report y0 + 1). Checked to machine precision.
  - The bias equals the mover share, as the misreporting would give.
  - DX2 already found that the Blair-Imai inequalities are exactly the testable content (liars and false confessions
    are untestable from one list). So DX3 restates that result.
- **"Top holders dropping one" is Blair & Imai's ceiling-liar case.** Its bias saturates at pi * q0(J): 0.016 in
  DX3's design, 0.045 in mine. It does not reach 0.10.
- **Uniform deflation is the one non-trivial case.** It leaves Y1 - y0 = -1 for non-holders, and is invisible only
  through slack: eps_min stays 0 up to e = 0.1 and is 0.009, 0.028 and 0.052 at e = 0.2, 0.3 and 0.4 (J=4, pi .3).
- **Blair & Imai 2012 already say this (Political Analysis, sec. 3.1.4).** Failing to reject "does not necessarily
  imply that Assumption 1 is validated"; the test "may fail to detect design effects if positive design effects
  from some respondents are canceled out". Power <= size against these patterns is then automatic.
- **Possibly new:** the explicit observational-equivalence map (a design effect of +-1 aligned with z is the same as
  misreporting), and the field-level Stouffer result.

## Search notes
- Web: Blair & Imai 2012 PDF (sec. 3.1.4 read via fetch); Hatz & Randahl 2024 (read); Jiang & VanderWeele 2015.
- OpenAlex: Copeland et al. 1977.
- Ahlquist 2018 (PA 26(1)) on top-biased error: abstract only. Not checked whether it discusses the diagnostics.
