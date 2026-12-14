# Refuting FP3 (treated-arm breakoff, Lee bounds sharpened by the type LP)

Folder: `round2/refute-breakoff/`. Python with numpy and scipy only. Scripts import `../f1-pairs/xlp.py` read-only. All
numbers are population plug-in values with no sampling noise, except R3b.

## Verdict: holds with caveats. Headline 3 is broken as a general statement.

| FP3 claim | Status |
|---|---|
| Arithmetic (e3, e3b, e3c) | **Reproduced exactly.** Median r_min / eps_min is 19.48. Widening is 0.076 (free) and 0.058 (holders) at r = .02. LP/Lee is 0.85, 0.75 and 0.70. |
| LP nested in Lee | **True, but it is a theorem, not a finding.** The LP model implies Lee's assumptions. |
| LP is 15/25/30% narrower than Lee | **Holds, but the LP is not needed.** It equals Lee trimming plus the Blair-Imai CDF order constraints exactly (R2). |
| Breakoff cannot explain design-effect rejections (19x) | **Artifact of individual-level monotone, treated-only breakoff.** Two-sided selective nonresponse needs about 1x eps_min (R1). |
| Breakoff is silent and widens bounds | **Holds**, under monotone breakoff. Fails silently when selection is non-monotone (R3). |

## (1) Model checks

**Target.** e3 uses P(z=1) in everyone who reached the list. e3b uses P(z=1 | always-responder), which is Lee's estimand. The comparison with Lee is like for like: under no design effect and no liars, prevalence among always-responders equals the treatment effect among always-observed. So "fairness" is fine.

**Control never breaks off.** This assumption fails in the only list with reported numbers. Rosenfeld, Imai and Shapiro 2016 (Mississippi, RIS16) give list item nonresponse of 1.5% in control (n = 686) and 2.6% in treatment (n = 666). Control loss is therefore nonzero. FP3 can absorb it only if it is MCAR and nested in treated loss (individual monotonicity s1 <= s0).

**Sharpness.** The LP is sharp given q0, q1 and r. Every feasible type vector is a data-generating process that reproduces the margins. Leavers' y1 and w are unobserved and unconstrained except through eps and the liar cap, which is harmless.

**R2 (`r2_lee_fair.py`).** A 2-constraint LP over the always-responders' control pmf G reproduces the type LP to 1e-15 on all 17 lists at all three r. Its constraints are:
- 0 <= G <= q0/(1-r);
- F1(y) <= G_cdf(y) <= F1(y+1).

So the contribution is "Lee plus the coupling restriction Y1 - Y0 in {0,1}" (Blair-Imai stochastic order). Other results:
- Clipping Lee to [0,1] explains little. LP/Lee-clipped is 0.851, 0.773 and 0.733.
- The gain sits at the lower bound: median 0.009, 0.028 and 0.057. The upper bound gains only at r = .10 (0.023).

**R1 (`r1_twosided.py`). The 19x claim.** I computed the smallest nonresponse that rescues Blair-Imai on the 15 rejecting lists, measured as P(s0=0) + P(s1=0):

| Selection model | Median share | Median ratio to eps_min |
|---|---|---|
| Monotone, treated only | 0.367 | 19.5 |
| Two-sided, equal answer rates in both arms (invisible in arm sizes) | 0.025 | 1.97 |
| Two-sided, rates free | 0.017 | 1.02 |

FP3's conclusion is driven entirely by monotonicity. Selective item nonresponse ("don't know" or refusals) in both arms is as efficient as a design effect at explaining rejections.

**R5 (`r5_ris16_observed_nr.py`).** At the observed RIS16 rates, Blair-Imai is still refuted. It fits once both rates are scaled by 1.92, i.e. 2.9% and 5.0%. Under monotonicity it fits only at about 30x. At 2x the bounds are [0.394, 0.603].

**R3 (`r3_ceiling_nr.py`). Counterexample.** The mechanism is exposure-avoidant nonresponse: a respondent whose count would be the arm's maximum declines, with probability p, in either arm. Run on FP3's e3c population (pi = .30):

| p | Arm answer rates (control, treated) | eps_min | DiM | FP3 LP result | Truth |
|---|---|---|---|---|---|
| 0.5 | .976, .993 (r from arm sizes < 0) | 0 (test silent) | 0.328 | point 0.328 | 0.300 |
| 0.2 | | | | point 0.311 | 0.300 |

The control arm loses more, so FP3 sets r = 0. Adding floor avoidance gives the same pattern. FP3's own scenario D is an artificial version of this. **R4** shows that honest non-monotone bounds with known arm rates cover the truth: [0.264, 0.396]. On the 17 real lists, 2% nonresponse per arm gives a median width of 0.142, against FP3's 0.080 at r <= .02.

**R3b. r from arm sizes is useless.** At N = 1000 the SD of r-hat is 0.063, and at N = 5000 it is 0.028. With r = .02, r-hat <= 0 in 24 to 38% of draws. If breakoff is logged by arm, the SE is 0.003 to 0.006. The method therefore needs arm-level paradata.

## (2) Prior work (short search, web plus OpenAlex)

**Generic methods (not list-specific):**
- Lee 2009.
- Imai 2008, sharp bounds under truncation by death.
- Zhang and Rubin 2003.
- Huber and Mellace 2013, bounds for strata other than always-observed (relevant to the population target).
- Semenova 2025, generalized Lee bounds.
- Okamoto 2025, tightening Lee under stochastic monotonicity.
- Blanco, Flores and Flores-Lagunes 2013. Their Assumptions C and D concern mean or stochastic dominance across strata, not Y1 - Y0 in {0,1}.
- Kline and Santos 2013, breakdown analysis.

**List-specific.**
- Rosenfeld, Imai and Shapiro 2016 report nonresponse by arm and use listwise deletion.
- Kramon and Weghorst 2019: "breakdown" means estimate failure; they report no nonresponse by arm.
- Coutts and Jann 2011: the abstract reports nothing for the unmatched count technique by arm.

No list-experiment paper applying Lee, Manski or LP bounds to arm-differential nonresponse was found in a short search.

**Breakoff evidence.**
- Chen, Cernat, Shlomo and Eckman 2022 find overall web breakoff of 6.7 to 17%, and fewer breakoffs on sensitive topics (income, demographics), with order as a confound.
- Peytchev 2009 provides the framework.

## (3) Practicality

**Is r = .02 realistic?** As item nonresponse, yes: RIS16 shows a differential of 1.1 points on top of 1.5% in control. As online breakoff caused by one list item, probably much lower, since per-page hazards are small and many online lists force a response. That last point is not checked.

**Is breakoff recorded?** Most published list data sets give only answerers. Logging needs assignment recorded before the list page.

**What is genuinely new:**
1. A closed-form "Lee plus Blair-Imai order" bound for the always-responders, which practitioners can compute without an LP.
2. The observation that monotone breakoff cannot mimic a design effect, while two-sided selective nonresponse can, at about 1x to 2x eps_min.
3. A recommendation to report nonresponse by arm.

The breakdown framing should be restated as conditional on monotonicity.

## Files

- `r1_twosided.py`, `r2_lee_fair.py`, `r3_ceiling_nr.py`, `r4_twosided_bounds.py`, `r5_ris16_observed_nr.py`
- `r*_results.json`
- `e3_results.json` (rerun of FP3's e3)
