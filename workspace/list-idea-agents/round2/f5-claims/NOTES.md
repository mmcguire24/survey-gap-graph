# F5 claims: check of asserted and simulated results (round 2)

Inputs: /tmp/lxgf/fields/list_experiments/build/seeds.json (24 F5 leads), seed/known_results_graph.json, seed/profile.json.
Engine: ../../engine/listlp.py (not edited). Code: code/. Every number is a population plug-in with no sampling noise, except
the Monte Carlo runs, which give their own SEs.

## Verdicts per claim

| Record | Claim (short) | Verdict | How |
|---|---|---|---|
| le-W2781040951 R1 | DiM unbiased if error is uncorrelated with treatment; DiM "does not require the no liars assumption" (Ahlquist 2018, Sec. 4.1 wording confirmed) | **First half holds under its condition (Cov(T,e)=0). Second half false.** Liars bias DiM by exactly -lambda*pi. Top-biased and uniform errors break the condition (Ahlquist says so for top-biased): DiM bias is p(1-pi) and p(1/2-pi) | c_ahlquist_dim.py, exact |
| le-W2092564267 R8 | Sharp bounds with ceiling/floor liars; lower bound = DiM | **Holds**, and more: ceiling/floor liars rescue 0 of 15 refuted lists. The lower bound equals DiM whenever BI fits, for ANY liar pattern | c_r8_ceiling_floor.py |
| le-W2092564267 R5 | Design-effect test; misses offsetting effects | **Holds**, but the profile's reading of it (it "tests no liars") is false: zero power against liars and false confessions | c_liars_untestable.py, proof below |
| le-W2092564267 R7 | Ceiling/floor ML relaxes no liars relative to Imai 2011 ML | **Holds under conditions**: identification comes from Y0 independent of Z given X, which Imai 2011 ML does not need. The record omits it, so this is not a pure relaxation (graph error) | derivation: middle cells y=2..J-1 give pi=(P_t(y)-q(y))/(q(y-1)-q(y)) |
| le-W2092564267 R9 | One-item deflation ML | **Same as R7**: independence omitted. The nonparametric bounds without it are almost uninformative (upper bound 0.67 to 1.0) | c_bi_q1_oneitem.py |
| le-W3047349512 R3 | List variance Eq. 2, 14x, 28,000 | **Holds under conditions** (fixed sample of N). On the population estimand used for the direct question it is 15x and 30,700 (MC confirms) | c_bcm_variance.py; equations read from the authors' PDF |
| le-W3047349512 R1 | List minus direct estimates sensitivity bias only under the listed assumptions | Holds (definitional); the list part also needs no false confessions | - |
| le-W2910397683 R3 | LICT needs no trend | **Holds under weaker conditions**: equal-weight pooling cancels any common trend. Carryover and wave-specific design effects are the real conditions | c_lict_trend.py |
| le-W2910397683 R1 | LICT gives an individual-level indicator | Holds as arithmetic (d_i = Z_i if items are time-invariant), but this is a disclosure, not a feature (the working paper concedes this) | - |
| le-W2910397683 R2 | Two-list LICT average with Biemer-Brown variance | Holds (standard) | - |
| le-W7124448000 R3/R4 | Conjugate-distance prior stays unbiased as direct misreporting grows | **Holds only when b << s or b >> s**. Bias up to 0.36 s, coverage down to 0.74 | c_conjugate_distance.py |
| le-W7241984361 R2 | Parsimonious model "drops" binomial control assumption | Holds as stated, but it adds Y0 independent of S given X; the graph records it as a pure relaxation (graph error) | - |
| le-W7241984361 R1, R3 | Saturated Bayes = Bayesian DiM; double-list product likelihood | Holds (definitional). R3's conditional independence of the two list counts given X is an extra assumption, untested | - |
| le-W2092564267 R1, R2, R4; le-W2155630254 R1; le-W2888221931 R2; le-W4386649242 R1; le-W4395674487 R1; le-W654777745 R2; le-W7124448000 R1; le-W4294691826 R2 | Estimator definitions (EM, NLS, LISTIT, SUR, HT, GREG, Bayes) | Not identification claims; correct by construction under their stated models. No check needed beyond the standard theory (HT unbiasedness, ML consistency) | - |
| le-W2913316735 R3 | Glynn piecewise truncation per list, averaged | Truncating negative type shares at zero is not a sharp-bound estimator: on refuted lists it lands outside the eps_min-consistent set. It is the plug-in that our engine replaces with min_design_effect | engine comparison by reasoning, not run |
| le-W3156234285 R7 | A placebo item signs the bias | Not checkable without the text (assumptions not recorded) | - |

## Main proof (F5-1)

Types t = (y0, y1, z, w). Map L: (y0, y1, 1, 1) -> (y0, y1, 0, 0) and (y0, y1, 0, 1) -> (y0, y1, 1, 0). The control answer y0 and the treatment answer
y1 + (z XOR w) are unchanged, so the two observed distributions are unchanged. Any restriction on (y0, y1) alone is unchanged.
Hence feasible(D + anything about w) = feasible(D + no liars + no false confessions). Under no false confessions L lowers pi, so the minimum
is reached with no liars. The BI dominance inequalities F_t(y) <= F_c(y) and F_t(y) >= F_c(y-1) are, by Strassen, exactly the condition that a coupling
with treatment count minus control count in {0,1} exists. That is a statement about y1 - y0 (design effect) and nonstrategic error, never about w.

## Errors found in the graph (record ids)

1. profile.json LT.design_effect_test: `tests` should be [LA.no_design_effect] (plus response error), not LA.no_liars. Its definition ("rejects no design effect and no liars jointly") is false.
2. profile.json LT.ceiling_floor_check: `tests: [LA.no_liars]`. It cannot reject anything; it is an exposure indicator.
3. Lead F4|LA.no_liars: lists le-W2092564267 L1, le-W7216671835 L3, le-W7223667245 L1 and le-W7223705709 L1 are counted only through the design-effect test. With the fix, 7 lists remain, all through validation, which tests the conjunction.
4. profile.json LA.control_betabinomial `implies` LA.control_binomial_mean: false. The beta-binomial model has mean J*expit(X'psi_Z) given Z. The marginal mean given X is then not logit-linear. Counterexample (c_lattice.py): X in {0,1,2}, expit(-2+2X) prevalence, psi_0=-1, psi_1=1.5: logit of E[Y0|X]/J = (-0.689, 0.174, 1.110), second difference 0.075. The NLS and ML control models are non-nested.
5. profile.json LA.bounded_design_effect merges a share (TV) bound and a mean bound under one level. At the same delta the two identified sets are not nested (RIS16 delta 0.05: TV [0.394, 0.618], mean [0.368, 0.468]). The levels need splitting, or "covers" can be wrong.
6. profile.json liar levels are written relative to Y(0), so they also restrict the design effect. LA.no_liars "R(t)=Y(0)+Z" forces no design effect, so the cell (no liars, bounded design effect) is empty as written. LA.one_sided_liars "R(t) <= Y(0)+Z" lets holders drop control items too, which mixes in a design effect limited to holders. LA.bounded_liars "P(R(t) != Y(0)+Z) <= lambda" bounds design effect, liars and false confessions together. Fix: write liar levels relative to the treatment-arm control count y1, as the engine does. The stated implies chain (no_liars -> ceiling_floor -> one_sided; no_liars -> bounded) is correct as set inclusion.
7. le-W2092564267 R7, R9 and le-W7241984361 R2 are recorded as relaxations but add "control count independent of trait given X", which has no term in the profile (an unmerged proposal). They are not weaker than Imai 2011 ML, so F1 and F2 coverage computed from them overstates what is relaxed. Add the term and include it in `assumes`.
8. le-W2781040951 R1: the record mixes a correct conditional with a false clause (the "no liars" part). This is the paper's own wording (Sec. 4.1), so the error is in the source. The record's R4 (3% top-biased error biases DiM upward) is the exact p(1-pi) term.
9. Source, not graph: the LICT working paper's Table 6 prints 0.56 for E+S minus E, but its own values give -0.55.

## Pattern across the field

Many asserted robustness properties are about first moments or relabelling-invariant restrictions. Those properties are blind to anything that relabels types (liars, false confessions) and sensitive to anything that changes list length (replacement errors). Three corrections follow:
(a) "DiM needs only error uncorrelated with treatment, not no liars." Strategic and replacement errors are correlated with treatment by construction: liars act only in the treatment arm, and the support grows by one item.
(b) "The design-effect test checks no liars / ceiling effects." It has zero power against them. Liars only move the upper bound.
(c) "Design A beats design B" comparisons (BCM list vs direct, LICT vs ICT, known-means single-sample vs two-sample, le-W2886805920 R2 and le-W2472449864 R4) are variance comparisons inside the point-identified model. Several also mix estimands (BCM) or hide a disclosure (LICT).
I did not find a design comparison that flips under no liars alone. By (b), liars affect every count-only design equally through the upper bound.

## Not done
The ICT-MLE large-sample limit for more control distributions (the profile likelihood was too slow; only Bin(4,.5) finished). The record le-W2913316735 R3 truncation comparison was not run.
