# Refutation of EI1: the control count as a monotone IV for the trait (2026-12-13)

Scripts: `scripts/refute.py` (about 5 min) and `scripts/interior.py` (about 10 s). Results: `results/refute.json`,
`results/interior.json`, `results/refute.log`. They use numpy and scipy only, and read the engine, `lists.json` and EI1's `idea1_miv.py`
without changing them.

## Verdict: holds with caveats for the test; the interpretation and the headline tightening are broken

### 1. The test
**It reduces to a closed form.** Under Blair-Imai (BI), r(y) = P(z=1 | y0=y) = (F0(y) - F1(y)) / q0(y) is point
identified. So MIV-down under BI is a set of J (adjacent) moment inequalities on identified ratios. At the end
points the ratios are pure extreme-cell ratios: r(J) = q1[J+1]/q0[J] and r(0) = 1 - q1[0]/q0[0].
**Bootstrap validity.** EI1 bootstraps from the projection onto the null. The violated inequalities are set to bind, and the
inequalities that are slack in the sample stay slack. This is GMS with zero slackness, and it is known to over-reject.
- Size check: I drew data from the least favourable configuration (z independent of y0) and ran EI1's own test at a
  nominal 5% (B=100, 150 replications). It rejected at 13% (GKMON12), 8.7% (MPY14_2), 10.7% (LPS16_1) and 4.7% (ACCG15_1).
  It over-rejects, by up to about twice the nominal rate.
- Bonferroni with one-sided delta-method z tests on the adjacent contrasts gives 0.7-4.7% in the same check, so it is
  conservative.
- The p-value granularity was B=100, and p=0.05 counted as a rejection. At B=400, BI alone is rejected only on RIS16 and
  CRAN_mexico. AMJ14_1 and FGMR16_1 move to p=0.068, so 29 lists are "BI not rejected", not 27.

**Code note.** The docstring of `idea1_miv.py` says the statistic is eps_min(MIV) - eps_min(plain). The code uses
eps_min(BI+MIV) itself, so part of the joint rejection can come from BI near-violations. I ran the excess version as
well.

**How many of the 17 rejections survive, at 5%** (counted over the 29 lists not BI-rejected at B=400):

| procedure | of the 17 | total |
|---|---|---|
| EI1 projection bootstrap, B=400 | 17 | 19 |
| least-favourable bootstrap (r constant), same statistic | 15 (LPS16_1 and ACCG15_2 lost) | 16 |
| Bonferroni, delta method, adjacent pairs | 15 (same two lost) | 19 |
| least-favourable bootstrap and Bonferroni together | **15** | 16 |
| Bonferroni on interior pairs only (pairs that touch neither the raw all-yes nor the all-no control cell) | **5**: GKMON12 (p=.03), GLYNN13, MPY14_1, MPY14_2, MGJ15_1 | 6 (+AMJ14_1) |

So the rejection is statistically robust. **But on 15 of the 17 lists the largest violation is the pair that touches the
raw "all control items yes" cell.** Of the 5 lists that survive on interior pairs, MPY14_1 and MPY14_2 share a control
arm, and GLYNN13 and MGJ15_1 have identified r < 0 at other y. Eleven of the 17 have some identified r outside [0,1].

**Coordinates for mirrored lists are correct.** "Up" in analysis coordinates means P(yes on the sensitive item | number of
yes answers to the controls) is increasing in raw coordinates, for both YES- and NO-coded lists. So the claim is about
**answer direction**, not about the trait. An MIV-up assumption is a different substantive assumption for the two
codings, which is odd for an "IV for the trait".

### 2. An artefact can produce the same rejection
I simulated z independent of y0 (MIV-down true), J=4, N=1000 per arm. With **top-biased** non-strategic error (Blair,
Chou and Imai 2019), the share of respondents who choose the maximum count:

| top-biased share | rejection rate |
|---|---|
| 3% | 98% |
| 6% | 100% |

**Uniform error** at 6% rejects 18%, and at 10% rejects 41%.

These are design-effect or response-error mechanisms, not association. The pattern EI1 reads as "acquiescence in both
codings" is exactly what choosing-all error produces in both codings. Any design effect concentrated at the top count also
produces it. A design effect that is the same at every y (+1 with a constant probability) does not. The test cannot
separate association from such errors. Its statistic is the design-effect share needed under MIV-down, so a rejection
means "MIV-down fails, or there is a design effect or response error, or there are liars".

Glynn's advice is to make the control items negatively correlated with each other. That is about the variance and the
ceiling, not the association between the controls and the trait, so it does not predict this pattern.

### 3. The narrowing
At delta=0.1, the three largest narrowings are Coppock17 (42%), FGMR16_1 (38%) and GKN15 (24%). These are exactly the
lists where **MIV-up itself is rejected**:
- Coppock17: rejected in both directions;
- FGMR16_1: Bonferroni p<.05 against up;
- GKN15: projection p=.05.

The tightening is the assumption fighting the data. With those three excluded, the mean narrowing is 5.1% (median 1.6%,
maximum 23% on GKMON12), not 8% and 42%. At delta=0.25 it is 2.4%.

The liar-cap result ("16 lists need a design effect") uses a basic bootstrap of eps_min, which sits on the boundary at
0. That bootstrap is also not valid at a boundary (Andrews 2000). I did not rerun it.

### 4. Prior work
- **Identification of the joint distribution of (y0, z) and so of P(z | y0):**
  - Glynn 2013, POQ, "What can we learn with statistical truth serum?". Its respondent-level probabilistic measure is
    built from this. https://doi.org/10.1093/poq/nfs070
  - Blair and Imai 2012, Political Analysis, eqs. 2-3. Section 3.1 tests pi_yz >= 0 as moment inequalities with
    Bonferroni and GMS, which is the same machinery the MIV test needs. Section 3.2.2 assumes z is independent of the
    control answers given X, and warns this "may not be plausible". EI1's rejection bears on that assumption. https://doi.org/10.1093/pan/mpr048
  - Imai 2011, JASA.
- **Error mechanisms that produce the same signature:**
  - Blair, Chou and Imai 2019, Political Analysis (top-biased and uniform error). https://doi.org/10.1017/pan.2018.56
  - Ahlquist 2018, Political Analysis. https://doi.org/10.1017/pan.2017.31
- **Bounds in list experiments:** Li 2019, Political Analysis (bounds without no liars). https://doi.org/10.1017/pan.2019.7
- **No list-experiment use of MIV or monotone treatment selection found** (searched by web and OpenAlex semantic). The
  novelty is only the MIV import for bounds. The test is a monotonicity test of ratios already known to be identified.
