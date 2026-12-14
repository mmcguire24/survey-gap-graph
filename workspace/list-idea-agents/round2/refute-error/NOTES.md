# refute-error: refuter report on FP1 / F5-2, FP2, F5-1 / VAL1

Scripts: `r1_error_checks.py` (A1-A6, results `r1_results.json`), `r1b_primacy.py` (`r1b_results.json`),
`r2_relabel_checks.py` (B1-B4, `r2_results.json`). Engine and f1-pairs/xlp.py are imported, never edited. All numbers are
population plug-in values with no sampling noise, except the one-sided z values in A4, which are the
normal approximation at n per arm and not simulated.

## Prior work read (full text unless stated)
- **Blair, Chou and Imai 2019 (PA 27:455-480)**, full text read through WebFetch of the authors' PDF; direct download was
  blocked.
  - Top-biased error: a random subset gives J (control) or J+1 (treatment), independent of X, Y* and Z.
  - Uniform error has arm-specific rates p0 and p1, "the misreporting proportions under control and treatment".
  - Appendix A gives the DiM bias formulas p(1-tau) and p(1/2-tau).
  - p.459: the maximal value "reveals that the respondent answers the sensitive question affirmatively".
  - No bounds. Nothing says whether these errors would trigger the Blair-Imai test.
  - On the negative voter-fraud type shares, they blame "violation of assumptions or an exceedingly small number" of
    holders, without saying which assumption.
- **Ahlquist 2018** (author's accepted PDF):
  - Measurement error "induces a violation of the no liars assumption" (Z* = Z(1)) but "still leaves us with data that
    satisfy the randomization and no design effects assumptions".
  - "We do not yet have tools for determining the levels, rates, and structure of nonstrategic respondent error."
- **Blair and Imai 2012** (graemeblair.com PDF):
  - The test's null is "no design effect"; sec 3.1.1 says it "attempts to detect violation of Assumption 1".
  - "the violation of Assumption 2 alone does not lead to negative proportions of these types".
  - "certain violations of Assumption 2 may mask the presence of design effects" (3.1.4).
  - The ceiling/floor liar ML needs the truthful sensitive answer to be independent of the control items given X.
- **Li 2019**, read through the Caltech thesis chapter:
  - "liars are observationally equivalent to respondents who do not favor the sensitive item".
  - The lower bound equals DiM.
  - "Nonstrategic respondent error can lead to violations of no design effect, no liars"; such error would "undermine
    the validity of the bounds". Li does not model it.
- **Kuhn and Vivyan 2022 (PA 30:381-402)**, Durham repository copy:
  - Both of their lists pass the Blair-Imai test.
  - Nonstrategic misreporters are 0.07 (conservative) to 0.14 of respondents in their validation.
  - Nonstrategic error can bias list estimates up or down.
  - Partition validation does not identify the nonstrategic share.
- **Agerberg and Tannenberg 2021**: uniform error with placebo or mixed control lists. No test or bounds.
- OpenAlex: works citing Ahlquist that mention bounds or error. Nothing gives bounds that combine liars and
  nonstrategic error, or the masking result.

## Checks and counterexamples
**A1.** The contamination algebra is exact (max error 4e-16 on 500 random tables).
- Top error: BI shares = (1-p) clean + p at cell (J,1).
- Uniform error adds p(y+1)/((J+1)(J+2)) and p(J+1-y)/((J+1)(J+2)).

**A2. Convexity, on 568 random tables with design effects.** eps_min(mix) <= (1-a) eps_min(q*) held with 0 violations.
- The ratio median is 0.999, so in population units the masking is mostly dilution.
- The ratio minimum is 0, so full masking happens.
- The argument is valid for any constraint set that is jointly convex in (type shares, margins). Homogeneity is not
  needed. It fails for the independence and binomial (ML) restrictions.

**A3. Arm-differential error (p0 != p1, which BCI's own uniform model allows) does rescue BI-refuted lists.**
- With uniform error in the treated arm only, the treated-arm rates that rescue are:
  - KCG97_2: 0.0125
  - MPY14_1: 0.030
  - CRAN_mis: 0.0325
  - MGJ15_1: 0.0525
  - LPS16_2 and ACCG15_3: 0.0575
  - IPG15 and others: 0.075 to 0.16
- Top error rescues MPY14_1 (treated p1 = 0.0075), MGJ15_1 (control p0 = 0.0175) and RIS16_yes (p1 = 0.0325).
  RIS16 in NO coding is not rescued, so the coding matters.
- GLYNN13, AMJ14_1, AMJ14_2 and RIS16 are never rescued for p <= 0.2.
- Kuhn and Vivyan's nonstrategic share of 7-14% makes a 1-3 point arm gap plausible (a longer treated list means more
  satisficing).

**A4. Arm-symmetric nonstrategic error that is not BI-consistent: primacy truncation.**
- Setup: J = 4, the sensitive item is at position 2, and error respondents in both arms count only the first 3 items.
- pi = .05, error 10%: eps_min 0.035, DiM -0.04 (negative, as in AMJ14), min z -2.5 at n = 1000 per arm.
- pi = .3, error 20%: eps_min 0.021.
- With the sensitive item placed last, the same error is BI-consistent (eps_min 0).

**A5. Closed forms.**
- The LP matches top error with share exactly .02 on every BI-consistent YES list.
  - Free trait: [DiM - p, DiM].
  - Independent trait (BCI's model): the point (DiM - p)/(1 - p).
- F5-2's "sharp set [pi(min(pbar, p_max)), DiM]" holds only under BCI independence. With free trait it is
  [DiM - min(pbar, p_max), DiM].
- Under uniform error, pi(p) = (DiM - p/2)/(1 - p) increases in p when DiM > 1/2, so the set is
  [DiM, pi(pbar)]. Three engine lists are in this case: ACCG15_1, ACCG15_2 and RIS16_yes.

**A6. Units of "3% top error ~ 10% liar cap".**
- The 10% cap is on holders. At eps = 0 its widening is exactly DiM*0.1/0.9: median 0.035, which equals the liar
  share of everyone.
- Top error with free trait widens by exactly p.
- So both widen one-for-one per point of the population. The "3% ~ 10%" comparison is a units artefact.

**Definitions of top-biased error.** "J+1 in treatment, J in control" and "the maximum possible count" are the same in the
standard design. They differ in two cases:
- **Placebo-control designs (control list of J+1 items).** The maximum is J+1 in both arms. DiM bias becomes -p*pi
  (attenuation), not p(1-pi). Control mass at J+1 is then a count-only signal of the error.
- **NO-coded lists.** In trait coordinates the maximum is the floor, which f1-pairs handles.

**B1. Trait-dependent DE: DE allowed only among holders.**
- The data are infeasible without liars and feasible with them; the minimum liar share is 0.094.
- A trait-agnostic DE model fits the same data with no liars.
- So the relabelling needs trait-agnostic DE restrictions (F5-1 states this condition; VAL1 states the claim only under
  no DE).

**B2. Y0 independent of Z (the ML-style assumption) with ceiling liars.**
- The no-liar model is rejected by counts alone: pi from cell 0 is 0.30 and pi from cell J+1 is 0.12.
- The trait-agnostic BI model still fits.

**B3. Double-list design, no DE, list-specific ceiling lying.**
- Each list passes BI alone.
- Jointly, {no DE, no liars, no FC} is infeasible: DiM_A 0.146 against DiM_B 0.298.
- Liars-only fits with pi in [0.298, 1]; FC-only fits with pi in [0, 0.146].
- Counts alone detect "liars or FC", but not which.

**B4. Ceiling/floor liar restrictions.** These do not break the relabelling: 0 disagreements in 1500 random-table checks.

## Verdicts
- **FP1 / F5-2 (error cannot cause a rejection, only hide one).** Holds with caveats; partly known. It is true for error
  whose own report pair is BI-consistent at equal arm rates. It fails for arm-differential rates (BCI's own uniform
  model) and for position-dependent symmetric error (primacy). Ahlquist already says top and uniform error leave no-DE
  data. The DiM bias formulas are BCI Appendix A.
- **FP2.** Holds, but is mostly a formalization of known statements. The "3% ~ 10%" comparison is a units artefact. The
  additivity is trivial: each assumption moves only one bound.
- **F5-1 / VAL1.** Already known for single lists (BI 2012; Li 2019). "Never" fails under trait-dependent DE, under
  independence assumptions and in double-list designs.

Memory-worthy (main session decides): the BCI 2019, Ahlquist 2018, Blair-Imai 2012 and Li 2019 thesis-chapter quotes
above were read this session. imai.fas.harvard.edu and graemeblair.com are blocked for curl, but WebFetch reads them.
