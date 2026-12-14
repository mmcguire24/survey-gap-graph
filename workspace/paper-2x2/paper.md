# Two crossed list experiments identify the joint prevalence of two sensitive traits

## Abstract

List experiments measure the prevalence of one sensitive trait at a time, but many questions concern two: do people who hold one prejudice also hold another, and do borrowers who divert a loan one way also divert it another? We show that two list experiments asked of the same respondents, with the sensitive item on each list switched on by its own independent randomization, identify the full joint distribution of both traits and both control counts. The joint prevalence is a 2x2 interaction contrast of the mean product of the two counts, and the whole joint table follows from inclusion-exclusion on the four bivariate distribution functions of the reported counts. Each of the four cells is necessary: for any design that omits a cell we give an explicit perturbation of the population that leaves every fielded cell unchanged and moves the joint prevalence, so the same-arm, opposite-arm and shared-control designs used in practice only bound it. For the shared-control design the sharp bounds are Fréchet bounds conditional on the two control counts. Cross-list spillover biases the moment contrast by exactly the mean product of the two spillover shifts, so a design in which the second list cannot affect answers to the first keeps point identification. The plug-in estimator is unbiased but very noisy; centring cuts its standard error about threefold, and low-variance control lists cut it further. The nonparametric maximum likelihood estimator is far more precise but, at a thousand or two respondents, sits on the boundary of the parameter space: it overstates the marginal prevalences and, when the two traits are independent, reports a positive association of about 0.025, and percentile bootstrap intervals then miss the truth often. A likelihood-ratio test of no association, with a cutoff from a parametric bootstrap of the no-association fit or from the chi-square distribution, keeps its error rate near 5% in simulation, but its power at these sample sizes is low. On public data with five independently randomized lists (Aronow et al. 2015), the point estimates of the association between two prejudice items are positive in an original and a replication wave and close to the association from direct questions, but the calibrated test does not reject independence (p = 0.16, 0.11 and 0.25 for the original wave, the replication wave and the pooled 2,026 respondents). A placebo list in another study shows that respondent error or estimator bias can produce an apparent association with an impossible event, so a crossed design should include one.

## 1. Introduction

The list experiment, or item count technique (Raghavarao and Federer 1979; Miller 1984; Droitcour et al. 1991), hides a sensitive answer inside a count. Under randomization, no design effect and no liars, the difference in mean counts between treated and control respondents identifies the prevalence of the sensitive trait, and Imai (2011) and Blair and Imai (2012) show that the joint law of the control count and the trait is identified too. Three decades of applications, surveyed by Blair, Coppock and Moor (2020), have used the design for one trait at a time.

Many substantive questions concern the overlap of two sensitive traits: whether two prejudices are held by the same people, whether vote selling and intimidation reach the same voters, whether two illegal uses of a loan go together. The prevalence of each trait does not answer them. Fréchet bounds from the two marginal prevalences are wide, and they always contain the value under independence, so they can never sign the association.

Randomized response solved the two-trait problem long ago with crossed designs (Tamhane 1981; Fox and Tracy 1984; Christofides 2005; Lee, Sedory and Singh 2013; Xu, Sedory and Singh 2021; Naatjes, Sedory and Singh 2023). For list experiments we found no paper that identifies the joint prevalence of two list-measured traits. Imai, Park and Greene (2015) use one list-measured trait as a regressor for a directly observed outcome.

This paper studies the simplest design that works: field two lists to the same respondents and randomize the sensitive item on each list independently, giving four cells (control/control, treated/control, control/treated, treated/treated). The design itself has been fielded. Karlan and Zinman (2012) used exactly these four questionnaire versions with two sensitive uses of loan proceeds, and Aronow et al. (2015) randomized five lists independently. Both analysed each list on its own. Several later studies ask many lists of the same respondents but switch every sensitive item on or off together, which only bounds the joint prevalence (Section 4); one notes that its lists cannot be combined into an index of any violence (Agüero and Frisancho 2021). What is missing is an analysis of what such designs identify jointly and how to estimate it. Our contributions are:

1. **Identification (Theorem 1).** The 2x2 design identifies the full joint table of both control counts and both traits in closed form. The joint prevalence is the interaction contrast of the mean product of the counts.
2. **Necessity (Proposition 2).** Each of the four cells is needed. Designs that field two or three cells, including those used in practice (same arm on both lists, opposite arms as in the double list, one shared control group), leave the joint prevalence only bounded.
3. **Bounds for the shared-control design (Proposition 3):** Fréchet bounds conditional on the two control counts, in closed form.
4. **Spillover (Proposition 4).** If the arm of one list moves answers to the other, the moment contrast is biased by exactly the mean product of the two shifts. One-way spillover, which question order can enforce, leaves the joint prevalence identified.
5. **Estimation and inference.** Unbiased moment estimators with a control-variate version about three times more precise; a nonparametric maximum likelihood estimator whose small-sample bias at the boundary we document; and a likelihood-ratio test of no association that keeps its error rate near the nominal level in simulation, where bootstrap percentile intervals do not.
6. **An application with a replication wave and a placebo check.**

The identification step is the interaction contrast of a factorial experiment applied to the product of two counts, and crossed designs are standard in randomized response. We regard the joint identification for a design that has already been fielded, the necessity result, the bounds for the designs people field, the spillover analysis and the inference results as the contributions.

## 2. Setup and assumptions

Each respondent answers two lists. List A has J_A control items and sensitive item A; list B has J_B control items and sensitive item B. For a respondent let Y_A and Y_B be the control counts the respondent would report, and Z_A, Z_B in {0, 1} the two sensitive traits. The arms are t_A, t_B in {0, 1}, where 0 is the control list and 1 the list with the sensitive item. Reported counts are

```latex
R_A = Y_A + t_A Z_A, \qquad R_B = Y_B + t_B Z_B .
```

The four cells are CC = (0, 0), TC = (1, 0), CT = (0, 1) and TT = (1, 1). The target is the joint table

```latex
p(a, z_A, b, z_B) = P(Y_A = a,\ Z_A = z_A,\ Y_B = b,\ Z_B = z_B), \quad 0 \le a \le J_A,\ 0 \le b \le J_B,
```

and in particular the joint prevalence P11 = P(Z_A = 1, Z_B = 1), the marginal prevalences pi_A and pi_B, and the association Cov(Z_A, Z_B) = P11 - pi_A pi_B. The assumptions are standard list by list, plus one cross-list condition.

- **A1 Randomization.** (t_A, t_B) is independent of (Y_A, Z_A, Y_B, Z_B), and every cell has positive probability. Theorem 1 needs all four cells; t_A and t_B need not be independent of each other.
- **A2 No design effect.** Each control count is the same whichever arm the respondent is in on its own list (Blair and Imai 2012).
- **A3 No liars.** Holders of a trait report it when its item is on the list (Blair and Imai 2012; Li 2019 relaxes this for one list).
- **A4 No cross-list spillover.** Y_A does not depend on t_B, and Y_B does not depend on t_A. Section 5 relaxes this.

Together A1, A2 and A4 say that the reports depend on the cell only through the added terms t_A Z_A and t_B Z_B. Floor and ceiling effects (Blair and Imai 2012; Glynn 2013) are not ruled out; they matter for privacy, not for identification. Nothing in this paper relaxes A2 and A3 together.

## 3. Identification under the 2x2 design

**Theorem 1 (Identification).** Under A1 to A4, write F_c(a, b) = P(R_A ≤ a, R_B ≤ b | cell c). For a = 0, ..., J_A and b = 0, ..., J_B,

```latex
P(Y_A = a,\ Z_A = 1,\ Y_B = b,\ Z_B = 1) = F_{CC}(a,b) - F_{TC}(a,b) - F_{CT}(a,b) + F_{TT}(a,b),
```

and the other three layers (z_A, z_B) = (1, 0), (0, 1) and (0, 0) are identified by the steps in the proof. Summing over (a, b), or directly,

```latex
P_{11} = E[R_A R_B \mid TT] - E[R_A R_B \mid TC] - E[R_A R_B \mid CT] + E[R_A R_B \mid CC].
```

The moment form also holds with (R_A - k)(R_B - m) in place of R_A R_B for any constants k and m.

*Proof.* By A1 each cell sees the same population, so F_c is the distribution function of (Y_A + t_A Z_A, Y_B + t_B Z_B) at the cell's arms. For any count Y and binary Z, P(Y ≤ a) - P(Y + Z ≤ a) = P(Y ≤ a < Y + Z) = P(Y = a, Z = 1). Applying this to list A with list B at its control arm,

```latex
F_{CC}(a,b) - F_{TC}(a,b) = P(Y_A = a,\ Z_A = 1,\ Y_B \le b),
```

and with list B at its treated arm,

```latex
F_{CT}(a,b) - F_{TT}(a,b) = P(Y_A = a,\ Z_A = 1,\ Y_B + Z_B \le b).
```

The difference of the two lines is P(Y_A = a, Z_A = 1, Y_B ≤ b < Y_B + Z_B) = P(Y_A = a, Z_A = 1, Y_B = b, Z_B = 1). Layer (1, 0) is P(Y_A = a, Z_A = 1, Y_B = b), the first display differenced in b, minus layer (1, 1). Layers (0, 1) and (0, 0) follow symmetrically and from the CC table. For the moment form, the expected product in cell (t_A, t_B) is

```latex
E[R_A R_B \mid t_A, t_B] = E[Y_A Y_B] + t_A E[Z_A Y_B] + t_B E[Y_A Z_B] + t_A t_B E[Z_A Z_B],
```

which is bilinear in (t_A, t_B), so its 2x2 interaction contrast is E[Z_A Z_B] = P11. Centring adds terms linear in t_A or in t_B only, which the contrast removes. ∎

**A compact view.** Let H_{z_A z_B}(s, u) = E[s^{Y_A} u^{Y_B}; Z_A = z_A, Z_B = z_B] be the generating function of each latent layer. Cell (t_A, t_B) observes

```latex
G_{t_A t_B}(s, u) = \sum_{z_A, z_B} s^{t_A z_A} u^{t_B z_B} H_{z_A z_B}(s, u),
```

so the map from the four layers to the four cells is the Kronecker product of [[1, 1], [1, s]] and [[1, 1], [1, u]] (rows indexed by arm, columns by trait). It is injective on finite tables (its inverse exists over formal power series), and the inverse gives (1 - s)(1 - u) H_11 = G_CC - G_TC - G_CT + G_TT. Dividing by (1 - s)(1 - u) is cumulative summation in both arguments, which is Theorem 1. Setting s = u gives the single-list design with arms control, +A, +B and +AB, in which the joint prevalence comes from second moments instead: P11 = (E[R^2 | AB] - E[R^2 | A] - E[R^2 | B] + E[R^2 | C]) / 2.

**Testable implications.** All four identified layers must be non-negative. This is the two-list version of the Blair and Imai (2012) test and a joint check of A2 to A4. In addition, A4 implies that the distribution of R_A within each arm of list A does not depend on the arm of list B, and likewise for R_B, so the marginal part of cross-list spillover can be tested directly.

**Numerical check.** On 500 random latent tables (J_A and J_B from 1 to 5, Dirichlet weights), the closed form and the plain and centred moment forms reproduce the truth to within 9e-15 (replication file identification_checks.py).

## 4. Why designs with fewer cells only bound the joint prevalence

Three designs are common when two lists are fielded together:

- **S, same arm:** one randomization sets both lists (cells CC and TT).
- **O, opposite arms:** each respondent sees exactly one sensitive item, the two-trait analogue of the double list (cells TC and CT; Glynn 2013; Diaz 2023).
- **M, shared control:** a control group plus one group per sensitive item (cells CC, TC and CT), as in multi-item designs with a common control list (Imai 2011; Blair and Imai 2012).

All three identify both marginal prevalences. None identifies P11.

**Proposition 2 (each cell is necessary).** For each cell c there is a signed perturbation of the latent table on four types that leaves the observed table of every other cell unchanged, changes the table of c, raises P11 by e, and leaves pi_A and pi_B unchanged. With base point (a, b), a < J_A, b < J_B, add e to the two types marked + and remove e from the two marked − (types written (Y_A, Z_A, Y_B, Z_B)):

| Omitted cell | + types | − types |
| --- | --- | --- |
| TT | (a,1,b,1), (a,0,b,0) | (a,1,b,0), (a,0,b,1) |
| TC | (a,1,b,1), (a,0,b+1,0) | (a,1,b+1,0), (a,0,b,1) |
| CT | (a,1,b,1), (a+1,0,b,0) | (a,1,b,0), (a+1,0,b,1) |
| CC | (a,1,b,1), (a+1,0,b+1,0) | (a,1,b+1,0), (a+1,0,b,1) |

Hence, if the population gives positive mass to the two − types for some base point (for example under full support), P11 is not point identified by any design that omits that cell, and the same perturbation with the signs swapped lowers it. S omits TC and CT, O omits CC and TT, and M omits TT, so all three fail.

*Proof.* Each perturbation adds zero to the margins of (Y_A, Z_A) and of (Y_B, Z_B), so pi_A and pi_B are unchanged, and adds e to type (a,1,b,1) only among types with Z_A = Z_B = 1, so P11 rises by e. In generating-function terms each row is a column of the inverse of the Kronecker map, multiplied by ±s^a u^b (1 - s)(1 - u) to make it a finite table; the three cells other than c therefore see a zero change, and cell c sees a non-zero one. Directly for the TT row: in cell CC all four types report (a, b); in TC the + types report (a+1, b) and (a, b), the − types (a+1, b) and (a, b); in CT the same with B's count raised. In each case the added and removed mass cancel report by report. The other rows are checked the same way, and the check was also run by computer for every base point with J_A = J_B = 3 (identification_checks.py). ∎

The TT row has a plain reading. Within each pair of control counts (a, b), the perturbation moves the 2x2 table of (Z_A, Z_B) toward or away from independence while keeping its margins, and no cell without both sensitive items can see that.

**Proposition 3 (sharp bounds for the shared-control design M).** The cells CC, TC and CT identify, for each (a, b), n(a, b) = P(Y_A = a, Y_B = b), r(a, b) = P(Y_A = a, Z_A = 1, Y_B = b) and c(a, b) = P(Y_A = a, Y_B = b, Z_B = 1), and nothing else about the latent table. The sharp identified set for P11 is

```latex
\Big[\ \sum_{a,b} \max\{0,\ r(a,b) + c(a,b) - n(a,b)\},\ \ \sum_{a,b} \min\{r(a,b),\ c(a,b)\}\ \Big].
```

These are Fréchet bounds conditional on the two control counts. They are never wider than the unconditional Fréchet bounds, and they are strictly narrower unless r − c, and r + c − n, each keep one sign across all (a, b).

*Proof.* In generating functions, G_CC - G_TC = (1 - s)(H_10 + H_11) and G_CC - G_CT = (1 - u)(H_01 + H_11). Since G_CC is the generating function of the sum of all four layers, the data of M are equivalent to the coefficient tables of H_00 + H_10 + H_01 + H_11, H_10 + H_11 and H_01 + H_11, that is, to n, r and c at each (a, b). Given these, the 2x2 tables of (Z_A, Z_B) at different (a, b) are otherwise unrestricted, so the identified set is the product of the Fréchet sets of these tables, and P11 is their sum. ∎ On 200 random tables the closed form equals a linear program over latent types to within 6e-16.

For S and O we have no closed form; the bounds come from a linear program over the latent types.

**How wide are the bounds?** We built 675 synthetic populations from 17 published single lists whose Blair-Imai shares are all non-negative (136 pairs, less one pair of lists from the same study, leaving 135), each pair joined by five couplings from perfectly negative to perfectly positive association; 540 have a non-zero association. The truth lies inside every interval.

| Design | Cells | Median width of P11 interval | Width as share of Fréchet | Association sign identified |
| --- | --- | --- | --- | --- |
| 2x2 (F) | CC, TC, CT, TT | 0 | 0 | 540 of 540 |
| Shared control (M) | CC, TC, CT | 0.134 | 71% | 120 of 540 |
| Same arm (S) | CC, TT | 0.159 | 77% | 37 of 540 |
| Opposite arms (O) | TC, CT | 0.163 | 84% | 62 of 540 |
| Marginals only (Fréchet) | any | 0.204 | 100% | 0 |

All but one of the sign identifications by S, O and M come from the two extreme couplings; at the two moderate couplings with a non-zero association (correlation ±0.5) S, O and M sign 1, 0 and 0 of 270 populations. Widths and shares in the table are medians over populations. The sign counts depend on the coupling family and should be read as illustrations.

## 5. Sensitivity to cross-list spillover

The 2x2 design adds one assumption to the single-list case: seeing the sensitive item on one list does not change how a respondent counts the control items on the other (A4). Double lists likewise rest on identification assumptions holding in both lists, and Diaz (2023) gives tests for violations of them. Here we relax A4 while keeping A2 and A3. Let Y_A(t_B) and Y_B(t_A) be the control counts as functions of the other list's arm, and write dY_A = Y_A(1) - Y_A(0) and dY_B = Y_B(1) - Y_B(0).

**Proposition 4 (spillover bias).** Under A1 to A3 without A4, where A1 is read with the potential outcomes (Y_A(0), Y_A(1), Y_B(0), Y_B(1)) in place of (Y_A, Y_B),

```latex
E[R_A R_B \mid TT] - E[R_A R_B \mid TC] - E[R_A R_B \mid CT] + E[R_A R_B \mid CC] = P_{11} + E[\Delta Y_A\, \Delta Y_B].
```

*Proof.* Write R_A = Y_A(t_B) + t_A Z_A and R_B = Y_B(t_A) + t_B Z_B and expand the four cell means. The terms Z_A Y_B(1) and Y_A(1) Z_B cancel between TT and the cells TC and CT, leaving P11 + E[Y_A(1) Y_B(1) - Y_A(0) Y_B(1) - Y_A(1) Y_B(0) + Y_A(0) Y_B(0)], and the bracket factors as dY_A dY_B. ∎ The identity holds to within 1e-15 on 300 random potential-outcome tables.

Three consequences follow.

1. **One-way spillover is harmless for P11.** If list A cannot react to list B's arm (dY_A = 0), the contrast equals P11, and pi_A and pi_B stay identified. The layer P(Y_A = a, Z_A = 1, Z_B = 1) is also identified, by summing the Theorem 1 contrast over b; only the cells that split by Y_B are lost. A simple way to make spillover one-way is to field list A, record the answer, and only then show list B on a separate screen. We have not tested this recommendation with respondents.
2. **The bias needs the same people to shift on both lists.** Its size is at most J_A J_B times the share of respondents who shift on both. In a simulation in which 10% of respondents drop one control item on list B when list A is treated, the bias of the plain estimator is 0.001 (Monte Carlo SE 0.012). When the same 10% also drop one item on list A when list B is treated, the bias is 0.063, against E[dY_A dY_B] = 0.077 (Monte Carlo SE 0.012).
3. **Small two-way spillover can lose the sign.** Allowing spillover on both lists with a budget on the share of respondents whose control counts move, the smallest share at which the sign of the association is no longer identified has median 0.012 (range 0.0007 to 0.069) over 56 synthetic populations with J = 3, or about 0.30 times the absolute covariance. The smallest ratio, 0.11, equals 1/(J_A J_B), as the bound in point 2 predicts.

The marginal part of spillover is testable (Section 3). A shift that leaves the marginal law of each count unchanged but couples the two counts cannot be detected this way.

## 6. Estimation and inference

Let n_c be the number of respondents in cell c, and s_c = +1 for CC and TT and −1 for TC and CT.

### 6.1 Moment estimators

**Plug-in.** Replace the cell means in Theorem 1 by sample means:

```latex
\hat P_{11} = \sum_c s_c\, \overline{R_A R_B}_c, \qquad \widehat{\mathrm{Var}}(\hat P_{11}) = \sum_c \frac{\hat\sigma^2_c}{n_c},
```

where the second sum uses the within-cell variances of R_A R_B. The estimator equals the interaction coefficient in an OLS regression of R_A R_B on 1, t_A, t_B and t_A t_B, and the variance, with within-cell variances computed with divisor n_c − 1, is the HC2 variance of that coefficient. The marginal prevalences are estimated by the treated-minus-control difference in mean R_A, averaged over the arms of list B, and likewise for pi_B. The association estimate P11-hat minus pi_A-hat times pi_B-hat gets a delta-method variance from the covariance of the cell means of (R_A R_B, R_A, R_B), which is block diagonal across cells.

**Control variate (centred).** Under the model the interaction contrasts of mean R_A and of mean R_B are zero, also under the spillover of Section 5. So

```latex
\hat P^{\,cv}_{11} = \sum_c s_c \left( \overline{R_A R_B}_c - \beta_1 \overline{R_A}_c - \beta_2 \overline{R_B}_c \right)
```

is unbiased for the contrast of Theorem 1 for any fixed beta, conditional on the cell sizes: for P11 under A4, and for P11 + E[dY_A dY_B] under the spillover of Section 5, the same target as the plug-in. We choose beta to minimise its estimated variance. A fixed beta corresponds to centring the counts before multiplying, the centred form of Theorem 1. The estimation error in beta is of smaller order; in our simulations the plug-in variance covers at the nominal rate (Section 7).

### 6.2 Nonparametric maximum likelihood

The four cell tables are multinomial with probabilities that are linear in the latent table p, over the 4 (J_A + 1)(J_B + 1) types (Y_A, Z_A, Y_B, Z_B). The NPMLE maximises the multinomial likelihood over p ≥ 0, which we compute by EM and check against a convex solver, as Imai (2011) and Blair and Imai (2012) do for one list. On real data its standard errors are far smaller than those of the moment estimators (Section 8). Because the constraint p ≥ 0 binds for many types at realistic sample sizes, its sampling distribution is non-standard, and we study it by simulation.

### 6.3 The NPMLE near the boundary

We simulated from three populations built on the application in Section 8 (lists with J_A = 4 and J_B = 3, 80 types): T1 is the NPMLE fit to the original wave (P11 = 0.053, association 0.033), T2 the fit to the pooled waves (0.049 and 0.030), and T0 the population with T1's two single-list margins joined independently (association 0). Arms were independent Bernoulli(0.5) draws. For n = 1,014 and 2,026 we ran 500 replications with 199 bootstrap resamples each and compared three intervals: the bootstrap percentile interval, a normal interval with the bootstrap standard error, and the profile likelihood interval with the chi-square(1) cutoff (replication files coverage_sim.py and large_n.py).

| Population | n | Bias of association | Coverage: percentile | Coverage: normal | Coverage: profile likelihood |
| --- | --- | --- | --- | --- | --- |
| T1 (association 0.033) | 1,014 | −0.005 | 0.97 | 0.94 | 0.99 |
| T1 | 2,026 | −0.004 | 0.99 | 0.95 | 1.00 |
| T2 (association 0.030) | 1,014 | −0.002 | 0.99 | 0.94 | 1.00 |
| T2 | 2,026 | 0.000 | 0.98 | 0.93 | 1.00 |
| T0 (association 0) | 1,014 | +0.025 | 0.88 | 0.80 | 0.97 |
| T0 | 2,026 | +0.025 | 0.68 | 0.70 | 0.92 |

Three findings matter for practice.

- **The marginal prevalences are overstated.** In every population the NPMLE of pi_A and pi_B is biased upward by 0.04 to 0.05 at n = 1,014 and by about 0.03 at n = 2,026. The bias comes from the non-negativity constraints: sampling noise that would push some type shares below zero is cut off, and the cut always adds prevalence.
- **Under independence the association is overstated.** When the true association is zero, the NPMLE averages +0.025 at both sample sizes, roughly the size of the associations in Section 8. The bias falls slowly: 0.024 at n = 4,056, 0.016 at n = 16,224 and 0.009 at n = 64,896 (150 replications each). The estimator is consistent, by the usual argument for maximum likelihood on a compact parameter set: the type shares are identified (Theorem 1) and map linearly and injectively to the cell probabilities. But a positive point estimate at a few thousand respondents is weak evidence.
- **Percentile intervals cannot be used to test independence.** Under T0 the percentile interval contains zero only 68% of the time at n = 2,026. Profile likelihood intervals do better (0.92 to 0.97 under T0) and are conservative under T1 and T2. For P11 itself no interval is reliable under T0: coverage is 0.22 to 0.23 for the percentile interval and 0.81 to 0.85 for the profile interval, because P11 inherits the upward bias.

### 6.4 A calibrated test of no association

For the question applied researchers usually ask, whether the two traits are associated, we recommend a likelihood-ratio test of Cov(Z_A, Z_B) = 0 calibrated by a parametric bootstrap. The statistic is twice the gap between the unconstrained log likelihood and its maximum under Cov(Z_A, Z_B) = 0. The constrained problem is not convex, but for fixed pi_A = q the constraint P11 − q pi_B = 0 is linear, so we maximise a concave function for each q and search over q. Null data sets are drawn from the constrained fit, holding each respondent's arms fixed, and the p-value is one plus the number of null statistics at or above the observed one, divided by one plus the number of draws (replication file calibrated_lr.py).

In simulation with 150 replications and 99 bootstrap draws per test, the calibrated test rejects a true null (population T0) in 8.0% of samples at n = 1,014 and 7.3% at n = 2,026, against 4.7% and 5.3% for the same statistic with the chi-square(1) cutoff. With 150 replications the Monte Carlo standard error of a 5% rate is about 1.8 points, so both cutoffs are close to their nominal level; pooled over the two sample sizes the calibrated test's 7.7% is about two standard errors above 5%, and part of that may come from using only 99 draws. So, unlike the percentile interval, the likelihood-ratio statistic is not misled by the boundary bias, and in these populations the plain chi-square cutoff does as well as the bootstrap. We report both; the bootstrap remains the safer choice where the null fit puts many type shares at zero, since the chi-square limit is not guaranteed there. Power against the association of 0.033 in T1 is low: 15% at n = 1,014 and 33% at n = 2,026 with the bootstrap cutoff (7% and 27% with the chi-square cutoff). Judging by the spread of the NPMLE across samples (standard deviation 0.020 at n = 1,014, 0.012 at n = 4,056 and 0.007 at n = 16,224 under T1), detecting an association of this size reliably needs several thousand respondents per study.

**Open problems.** Inverting the calibrated test over a grid of values would give confidence intervals for the association that hold their level at the boundary, at the cost of one bootstrap per grid point; we have not done this. Asymptotic theory for the NPMLE when the truth has zero type shares, regression adjustment with covariates (Lin 2013), regression models for the joint table in the style of Imai (2011), optimal allocation across the four cells and a formal test of the testable implications with multiplicity control are also left open.

## 7. Simulations of the moment estimators

The moment estimators are unbiased, but they are expensive: with typical control lists the plug-in estimator needs hundreds of thousands of respondents to detect a moderate association, and centring plus low-variance control lists bring that down to a few thousand.

**Design (simulate_estimators.py).** Traits come from a latent bivariate normal with pi_A = 0.30, pi_B = 0.20 and latent correlation rho = 0 or 0.5 (at rho = 0.5, P11 = 0.115 and the association is 0.055). Each list has J = 4 control items whose probabilities depend on a shared factor that is also correlated 0.3 with both traits. Cells are filled by complete randomization, n/4 each, with 2,000 replications per setting. We compare the 2x2 design (plug-in and centred) with a single list with four arms (control, +A, +B, +AB; the same four control items; second-moment estimator, plug-in and centred) and with truthful direct questions as an infeasible benchmark.

Standard deviation of the P11 estimate across replications, rho = 0.5:

| n | 2x2 plug-in | 2x2 centred | One list, four arms, centred | Direct questions |
| --- | --- | --- | --- | --- |
| 1,000 | 0.582 | 0.194 | 0.129 | 0.010 |
| 2,000 | 0.404 | 0.137 | 0.090 | 0.007 |
| 5,000 | 0.250 | 0.083 | 0.058 | 0.005 |
| 10,000 | 0.180 | 0.061 | 0.041 | 0.003 |

- **All moment estimators are unbiased and their intervals cover.** The absolute bias is below 0.013 in every setting, and 95% interval coverage is between 0.94 and 0.96 for both P11 and the association, at both values of rho.
- **Centring matters.** It cuts the standard deviation about threefold. Detecting the association of 0.055 with 80% power (two-sided 5%) needs about 830,000 respondents with the plug-in estimator and 93,000 centred.
- **The single list with four arms is more precise at equal n** (about 40,000 respondents for the same power). It puts both sensitive items on one list, which raises ceiling problems and the risk of design effects, and its joint prevalence depends on item-specific design effects being absent. The 2x2 can reuse two separately designed lists. Which design to prefer is a trade-off.
- **Low-variance control lists help a great deal (simulate_lowvar.py).** For centred counts that are independent of each other and of the traits, the variance of their product is the product of the two control-count variances, so the noise falls quickly as either variance falls. In a second run each control count is 2 + e, with e equal to −1, 0 or 1 with probabilities 0.1, 0.8 and 0.1 (variance 0.2 instead of about 1.2, the aim of the negatively correlated items of Glynn 2013), independent of the other list and of the traits (1,000 replications). There the centred 2x2 estimator has standard deviation 0.013 at n = 10,000, and about 3,800 respondents give 80% power for the same association. The single list with four arms needs about 4,600 with the same lists. This run also removes the dependence between control counts and traits in the main design, so it shows what low-variance lists can achieve rather than isolating the effect of variance alone.

The data-generating process is ours and not calibrated to any survey; the power figures depend on it.

## 8. Application

**Data.** Aronow, Coppock, Crawford and Green (2015) asked 1,014 MTurk respondents five list experiments, each with its own Bernoulli(0.5) assignment, together with direct questions on the same items; a replication wave asked 1,012 new respondents about ten months later. Two lists are socially sensitive: being upset by a Spanish-speaking family moving next door (J = 4) and agreeing that Muslims should be barred from teaching (J = 3). The other three (nuclear power, public transport, watching CNN) are near-placebo items. Each pair of lists is a 2x2 design, with 219 to 278 respondents per cell in the original wave. We name the prejudice pair as the target from the original wave; the replication wave was analysed after that choice, so it tests one pair rather than searching over ten.

**Results for the prejudice pair.** All figures assume A1 to A4.

| Sample | n | P11, NPMLE (95% profile CI) | Association, NPMLE (95% profile CI) | Calibrated test of no association, p | Association, centred moment (SE) | Association, direct questions |
| --- | --- | --- | --- | --- | --- | --- |
| Original wave | 1,014 | 0.053 (0.004 to 0.133) | 0.033 (−0.013 to 0.100) | 0.16 | 0.182 (0.109) | 0.032 |
| Replication wave | 1,012 | 0.063 (0.011 to 0.135) | 0.039 (−0.013 to 0.100) | 0.11 | 0.055 (0.107) | 0.021 |
| Pooled | 2,026 | 0.049 (0.009 to 0.113) | 0.030 (−0.010 to 0.088) | 0.25 | 0.122 (0.076) | 0.027 |

The point estimates of the association are positive in both waves and close to the association from direct questions, but none is distinguishable from zero. The calibrated tests use 999 bootstrap draws. The chi-square(1) p-values are similar (0.16, 0.17 and 0.17). The plug-in moment estimator is too noisy to be informative (standard errors 0.25 to 0.37). Section 6.3 explains why we do not report the bootstrap percentile intervals, which for the pooled sample would exclude zero. Read as a test, the data are consistent with no association and with an association of the size seen in direct questions. Pooling assumes the two MTurk samples come from one population.

**The marginal prevalence of the Spanish-speaking item.** The bivariate NPMLE puts this prevalence at 0.140 in the original wave, against a difference in means of 0.089 (SE 0.057). Two effects explain the gap (spanish_gap.py). First, two of the item's Blair-Imai shares are negative in the sample (−0.009 and −0.001), so the single-list NPMLE, which keeps every share non-negative, gives 0.108 rather than 0.089; in a population whose prevalence equals 0.089 exactly, the single-list NPMLE averages 0.112 at this sample size, so 0.108 is a typical draw. Second, the bivariate fit adds constraints from the other list, and the item's fitted prevalence moves with the partner list: 0.177, 0.129, 0.140 and 0.194 when paired with the four other lists. Both effects are the boundary bias of Section 6.3. The likelihood does not distinguish 0.089 from 0.108 (likelihood ratio 0.13, p = 0.72), and the profile interval for the single-list prevalence is 0.026 to 0.215. The same pattern holds in the replication wave (difference in means 0.071, single-list NPMLE 0.105).

**Checks.**

- The 2x2 model fits all ten list pairs in the original wave (parametric bootstrap goodness-of-fit p from 0.06 to 0.98; 0.98 for the prejudice pair), and the prejudice pair in the replication wave (p = 0.09) and pooled (p = 0.47).
- No design effect is detected on any list in either wave (Blair-Imai test, Bonferroni-corrected p of 0.85 or more).
- Cross-list spillover: of 40 tests per wave of whether one list's count moves with the other list's arm, two (original) and five (replication) have p below 0.05, with smallest p 0.005 and 0.008. None survives a Bonferroni correction, and the hits do not repeat across waves. In the pooled sample 5 of 40 tests have p below 0.05, and the smallest (p = 0.001, a chi-square test on the whole distribution; 0.04 after Bonferroni correction) reflects a change in the shape of the count distribution with a mean shift of only −0.02, carried by the original-wave hits involving the Spanish-speaking list.
- Assignment balance: in the original wave the arms of the nuclear and CNN lists are not independent (p = 0.007, or 0.07 after Bonferroni correction over ten pairs); the other nine pairs, and all ten in the replication wave, look independent. This does not bias the within-cell estimators.
- Identification on fitted populations: treating the weighted-L1 projection of each pair's four cell tables onto the model as the truth (these projections differ from the maximum likelihood fits in the table; for the pooled prejudice pair they have pi_A = 0.152, pi_B = 0.149 and P11 = 0.049), only the 2x2 design identifies the sign of the association, in all ten pairs in both waves; the same-arm, opposite-arm and shared-control designs identify it in none. For the pooled prejudice pair the identified intervals for P11 are S [0.012, 0.114], O [0.003, 0.116] and M [0.004, 0.095], against Fréchet bounds [0, 0.149]. A two-way spillover affecting 1.4% of respondents would be enough to lose the sign for this pair.

**A placebo list.** A 2013 YouGov wave by Ahlquist, Mayer and Jackman (3,000 respondents; distributed with the replication archive of Ahlquist 2018) has four lists, one of them about an impossible event whose true prevalence is zero. One randomization sets all four lists, so the wave has only same-arm and opposite-arm pairs and no 2x2. The placebo list alone gives a difference in means of 0.062 (SE 0.036). Fitting the model to the same-arm pair of repeat voting and the impossible event gives a positive lower bound on their association, 0.017 (bootstrap interval for that end 0.003 to 0.023), although the true association with an impossible event is zero, and the model's fit test does not flag the pair (p = 0.54). Two explanations fit: respondent error shared across lists (Ahlquist 2018), and the upward bias of boundary fits shown in Section 6.3, which also affects this bootstrap interval. Either way, an apparent association with a placebo item is what a researcher would see, which makes a placebo list a cheap check for any crossed design.

**What remains.** The data of Karlan and Zinman (2012), the one fielded 2x2 with two sensitive items from the same domain, were not available to us.

## 9. Related work

The closest work is in randomized response, where estimating two sensitive traits and their overlap from one sample is established. For lists, the crossed design has been fielded (Karlan and Zinman 2012) but analysed only list by list. OpenAlex lists 149 works citing Karlan and Zinman. We screened all titles, searched the full texts that OpenAlex indexes for terms such as joint, overlap, correlation, both lists, factorial and cross-randomized, and opened the closest 21. Eight were read in full (Agüero and Frisancho 2021; Aksoy, Carpenter and Sansone 2024; An and Liu 2020; Bertelli et al. 2025, in its 2024 working-paper version; Gutiérrez and Rubli 2023; Javaid et al. 2017; Lépine, Treibich and D'Exelle 2020; Listo, Muñoz and Sansone 2026) and 13 as abstracts or summaries only, because their publishers' pages could not be opened. None estimates a joint prevalence, overlap or correlation of two sensitive items from list data, or says that crossed lists could identify one.

| Work | What it does | How this paper differs |
| --- | --- | --- |
| Tamhane 1981; Fox and Tracy 1984; Christofides 2005 | Randomized response for several sensitive attributes, joint proportions, measures of association | Randomized response, not counts; no comparison of list designs |
| Lee, Sedory and Singh 2013; Xu, Sedory and Singh 2021; Naatjes, Sedory and Singh 2023 | Crossed randomized-response designs estimating two prevalences and their overlap from one sample | Closest in purpose; the list analogue needs four cells and has its own failure mode (spillover) |
| Imai 2011; Blair and Imai 2012 | Joint law of control count and trait for one list; several sensitive items with a shared control list; design-effect test | Their shared-control design is our M; Proposition 3 gives its sharp bounds for the joint prevalence |
| Imai, Park and Greene 2015 | One list; the predicted latent trait is a regressor for a directly observed outcome | No second list and no joint prevalence of two latent traits |
| Glynn 2013; Diaz 2023 | Double list experiments for one trait; tests of the identification assumptions in both lists | Our O design is the two-trait analogue; Proposition 4 gives the size of the bias, not only a test |
| Karlan and Zinman 2012 | Every client answered two lists, each optionally carrying a sensitive use of loan proceeds; four randomly assigned versions (58, 77, 59 and 66 clients) form the full 2x2. Reports the two marginal prevalences (0.340 and 0.228) | The design was fielded here, so the design is not our contribution. No joint quantity is estimated. The text gives the four versions with 260 clients, but Table 4 reports N = 750 (364 and 386 by arm for the first item, 392 and 358 for the second) without explaining the difference |
| Javaid et al. 2017; Agüero and Frisancho 2021; Bertelli et al. 2025 | Ask 2, 7 and 8 lists of the same respondents with one treatment assignment per respondent (per household in Javaid et al.) for all lists; marginal prevalences only | This is design S, which only bounds the joint prevalence; drawing each list's arm separately would have identified it at no extra cost per respondent |
| Aksoy, Carpenter and Sansone 2024; Listo, Muñoz and Sansone 2026 | Double list experiments for two or three key statements on the same respondents, with the key statements' long lists moving together; marginals only | Not crossed; we have not worked out what their tied design identifies jointly |
| Lépine, Treibich and D'Exelle 2020; Chuang, Dupas, Huillery and Seban 2021 | Consistency checks comparing two list estimates of the same item | One trait at a time; our placebo check is a joint-level analogue |
| Ahlquist 2018 | Non-strategic respondent error in list experiments | Shared errors across lists appear as joint prevalence (Section 8) |

Also relevant: Li (2019) relaxes the no-liars assumption for one list; Aronow et al. (2015) combine list and direct questions; Chou, Imai and Rosenfeld (2020) add auxiliary information; Blair, Coppock and Moor (2020) meta-analyse sensitivity bias across list experiments.

## 10. Discussion

A researcher who wants the overlap of two sensitive traits should cross-randomize the two lists rather than share a control group or tie the arms together, and should plan for precision from the start.

- **Design.** Randomize each list's sensitive item independently. Every alternative in common use leaves the joint prevalence only bounded, and with associations of realistic size those bounds rarely sign it.
- **Question order.** Show the lists one at a time in a fixed order, so that spillover can only run from the first list to the second; Proposition 4 then keeps the joint prevalence identified. Test the marginal part of spillover with the four cell tables.
- **Precision.** Use low-variance control lists, centre the counts, and expect to need several thousand respondents for associations of a few percentage points.
- **Inference.** Use the NPMLE for estimation if desired, but test for association with the likelihood-ratio test (bootstrap-calibrated, with the chi-square cutoff as a check), not with bootstrap percentile intervals, and report the moment estimators alongside it.
- **Placebo list.** Add a list whose sensitive item is impossible or has a known value. Shared respondent errors and boundary bias both show up as joint prevalence, and in the one dataset with such a list the model's own fit test did not catch them.
- **When not to use it.** If a single list can carry both sensitive items without ceiling or design-effect concerns, the single list with four arms can be more precise with high-variance control lists; with low-variance lists the 2x2 did better in our simulation.

**Limits.** All results assume no liars and no own-list design effect; the bounds for designs S and O have no closed form; boundary-valid confidence intervals for the association and for P11 are not settled; and the only real 2x2 application, one MTurk study in two waves, is too small to detect an association of the size direct questions suggest.

## Replication files and data

Code and results are in the replication folder: identification_checks.py (Theorem 1 and Propositions 2 to 4), simulate_estimators.py and simulate_lowvar.py (Section 7), and in inference/ the files ml2x2.py, coverage_sim.py, large_n.py, calibrated_lr.py, spanish_gap.py and moment_waves.py (Sections 6 and 8), each with its saved results. The synthetic bound comparisons (Section 4 and Section 5, point 3) come from factorial_id.py, and the per-pair checks in Section 8 from acg15_factorial.py and amj13_designs.py, all kept with the earlier analysis files. Data: Aronow et al. (2015), original wave from the CRAN package list (combinedListExps) and both waves from Harvard Dataverse doi:10.7910/DVN/29984; the Ahlquist, Mayer and Jackman wave from Harvard Dataverse doi:10.7910/DVN/ELHTWJ.

## References

- Agüero, J. M. and Frisancho, V. (2021). Measuring violence against women with experimental methods. Economic Development and Cultural Change 70(4): 1565–1590 (volume dated 2022; online 2021). doi:10.1086/714008.
- Ahlquist, J. S. (2018). List experiment design, non-strategic respondent error, and item count technique estimators. Political Analysis 26(1): 34–53.
- Aksoy, B., Carpenter, C. S. and Sansone, D. (2024). Understanding labor market discrimination against transgender people: evidence from a double list experiment and a survey. Management Science, published online April 2024. doi:10.1287/mnsc.2023.02567.
- An, Y. and Liu, P. (2020). Eliciting information from sensitive survey questions. Working paper, SSRN 3685581, doi:10.2139/ssrn.3685581; arXiv:2009.01430.
- Aronow, P. M., Coppock, A., Crawford, F. W. and Green, D. P. (2015). Combining list experiment and direct question estimates of sensitive behavior prevalence. Journal of Survey Statistics and Methodology 3(1): 43–66.
- Bertelli, O., Calvo, T., Lavallée, E., Mercier, M. and Mesplé-Somps, S. (2025). What one thinks, what one says and what one does: male justifications and practices of gender-based violence in Mali. Journal of Development Economics 176: 103479. doi:10.1016/j.jdeveco.2025.103479.
- Blair, G., Coppock, A. and Moor, M. (2020). When to worry about sensitivity bias: a social reference theory and evidence from 30 years of list experiments. American Political Science Review 114(4): 1297–1315.
- Blair, G. and Imai, K. (2012). Statistical analysis of list experiments. Political Analysis 20(1): 47–77.
- Chou, W., Imai, K. and Rosenfeld, B. (2020). Sensitive survey questions with auxiliary information. Sociological Methods and Research 49(2): 418–454 (online 2017). doi:10.1177/0049124117729711.
- Christofides, T. C. (2005). Randomized response technique for two sensitive characteristics at the same time. Metrika 62(1): 53–63.
- Chuang, E. K., Dupas, P., Huillery, É. and Seban, J. (2021). Sex, lies, and measurement: consistency tests for indirect response survey methods. Journal of Development Economics 148: 102582.
- Diaz, G. (2023). Assessing the validity of prevalence estimates in double list experiments. Journal of Experimental Political Science 11(2): 162–174 (online 2023). doi:10.1017/xps.2023.24.
- Droitcour, J., Caspar, R. A., Hubbard, M. L., Parsley, T. L., Visscher, W. and Ezzati, T. M. (1991). The item count technique as a method of indirect questioning: a review of its development and a case study application. In P. P. Biemer, R. M. Groves, L. E. Lyberg, N. A. Mathiowetz and S. Sudman (eds.), Measurement Errors in Surveys, 185–210. New York: Wiley.
- Fox, J. A. and Tracy, P. E. (1984). Measuring associations with randomized response. Social Science Research 13(2): 188–197.
- Glynn, A. N. (2013). What can we learn with statistical truth serum? Design and analysis of the list experiment. Public Opinion Quarterly 77(S1): 159–172.
- Gutiérrez, E. and Rubli, A. (2023). Challenges for measuring the LGBT+ population and homophobia in Mexico. Inter-American Development Bank. doi:10.18235/0004747.
- Imai, K. (2011). Multivariate regression analysis for the item count technique. Journal of the American Statistical Association 106(494): 407–416.
- Imai, K., Park, B. and Greene, K. F. (2015). Using the predicted responses from list experiments as explanatory variables in regression models. Political Analysis 23(2): 180–196.
- Javaid, S. U. et al. (2017). Underreporting of gender-based violence in Kerala, India: an application of the list randomization method. World Bank Policy Research Working Paper 8044.
- Karlan, D. and Zinman, J. (2012). List randomization for sensitive behavior: an application for measuring use of loan proceeds. Journal of Development Economics 98(1): 71–75.
- Lee, C.-S., Sedory, S. A. and Singh, S. (2013). Estimating at least seven measures of qualitative variables from a single sample using randomized response technique. Statistics and Probability Letters 83(1): 399–409.
- Lépine, A., Treibich, C. and D'Exelle, B. (2020). Nothing but the truth: consistency and efficiency of the list experiment method for the measurement of sensitive health behaviours. Social Science and Medicine 266: 113326.
- Li, Y. (2019). Relaxing the no liars assumption in list experiment analyses. Political Analysis 27(4): 540–555.
- Lin, W. (2013). Agnostic notes on regression adjustments to experimental data: reexamining Freedman's critique. Annals of Applied Statistics 7(1): 295–318.
- Listo, A., Muñoz, E. and Sansone, D. (2026). Measuring the sources of taste-based discrimination using list experiments. Journal of Economic Behavior and Organization 249: 107692. doi:10.1016/j.jebo.2026.107692.
- Miller, J. D. (1984). A new survey technique for studying deviant behavior. PhD dissertation, George Washington University.
- Naatjes, D., Sedory, S. A. and Singh, S. (2023). New randomised response models for two sensitive characteristics: theory and application. International Statistical Review 91(3): 511–534. doi:10.1111/insr.12555.
- Raghavarao, D. and Federer, W. T. (1979). Block total response as an alternative to the randomized response method in surveys. Journal of the Royal Statistical Society, Series B 41(1): 40–45.
- Tamhane, A. C. (1981). Randomized response techniques for multiple sensitive attributes. Journal of the American Statistical Association 76(376): 916–923.
- Xu, T., Sedory, S. A. and Singh, S. (2021). Two sensitive characteristics and their overlap with two questions per card. Biometrical Journal 63(8): 1688–1705. doi:10.1002/bimj.202000395.
