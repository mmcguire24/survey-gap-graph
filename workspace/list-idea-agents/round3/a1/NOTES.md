# Round 3, agent a1: estimands and designs the field cannot handle yet

Read only round3/ (BRIEF, seed/, sandbox/), plus one web search and the open-access PDF of the VPICT paper
(Tang et al. 2025, Mathematics 13(18) 2973, UHRA copy) to get its Table 3 counts and the design definition. The
held-out question was not touched: no prevalence bound with the design effect and no liars relaxed together.

Runs (runstamp, root a1/results/):
- `vpict_id.py` -> `results/20261213T174840977137Z-bf870a46/vpict_results.json`
- `factorial_id.py` -> `results/20261213T175003155791Z-618b8203/factorial_results.json`
Earlier run folders of `vpict_id.py` that stopped with Python errors (before any number was saved) were deleted
before the final run; no reported number comes from them.

Lint: `lint_ideas.py a1/ideas.json` -> 0 errors, 0 warnings.

## Idea A1-VPICT (fill: le-W4414208267 Q1)

Design. Groups g = 1, 2 report Y_g = X + Q_g. Non-holders answer W in group 1 and 1-W in group 2 (P(W=1) = p
known, W independent of everything); compliant holders answer 1; noncompliers (share theta of holders) answer 0.
With A(x) = P(X=x, Z=0), B(x) = P(X=x, Z=1, U=0), C(x) = P(X=x, Z=1, U=1):

    P_1(y) = (1-p) A(y) + p A(y-1) + B(y-1) + C(y)
    P_2(y) = p A(y) + (1-p) A(y-1) + B(y-1) + C(y)

**(i) pi by randomization alone.** P_1 - P_2 = (1-2p)(A(y) - A(y-1)); summing from 0, A(y) = sum_{k<=y}
(P_1 - P_2)(k)/(1-2p). So A, and pi = 1 - sum A, are identified for p != 1/2, with no assumption on X.

**(ii) theta is not identified without more.** Put D(y) = P_1(y) - (1-p)A(y) - pA(y-1) = B(y-1) + C(y) (the same
from either group). The data restrict (B, C) only through D. For X on 0..K: C(0) = D(0) (no B(-1)) and
B(K) = D(K+1) (no C(K+1)); for 1 <= y <= K any split B(y-1) + C(y) = D(y) with both >= 0 fits. Hence
sum C ranges over [D(0), sum_{y<=K} D(y)] = [D(0), pi - D(K+1)], and theta = sum C / pi has sharp set
[D(0)/pi, 1 - D(K+1)/pi]; for unbounded X (Poisson) the upper end is 1. Reason in words: a compliant holder with
X = x-1 and a noncomplier with X = x give the same report. Since D(0) = C(0) = pi theta P(X=0 | noncomplier),
the lower end is theta P(X=0 | noncomplier): the zero cell alone shows that noncompliance exists (theta > 0)
whenever noncompliers can have X = 0, but not how much.

**(iii) Independence of the count item and the trait identifies theta; Poisson is not needed.** If holders'
X law equals non-holders' (f = A/(1-pi), already identified), then B(x) + C(x) = pi f(x); with
B(y-1) + C(y) = D(y), B(y) = B(y-1) + pi f(y) - D(y), B(-1) = 0, so B and C, hence theta, are identified.
U may depend on X. The model is over-identified (B, C >= 0 and the top-cell identity are testable).

Checks: closed form = LP in 648 of 648 population DGPs (grid in the script); 540 of them have holders' X law
different from non-holders' (independence fails), 108 satisfy it (theta recovered exactly).

Sensitivity: TV(P(X|Z=1), P(X|Z=0)) <= kappa as an LP (L1 constraint). For theta = 0.3 at the paper's design
the interval is [0.245, 0.372] at kappa 0.01, [0.107, 0.587] at 0.05, [0.041, 0.795] at 0.10; it does not depend
on pi.

Information (Poisson(2) truth, p = 0.2): the share of the Fisher information on theta that comes from the
Poisson form (1 - Var_Poisson / Var_free-pmf, independence kept) is 0.40 to 0.67 across pi = 0.05..0.4. Sample
size for 80% power, one-sided 5%, theta = 0.3: 100,507 / 25,524 / 6,550 / 1,691 at pi = 0.05 / 0.1 / 0.2 / 0.4
with Poisson; 1.6 to 2.6 times that with a free count-item law. The paper's simulation says about 5000 or more.
pi's information barely depends on the Poisson form (per-respondent sd 4.63 vs 4.79 at pi = 0.2).

Real data (Table 3, p = 0.75 = 9/12 assumed for birth April-December; the record does not give p): the Poisson
MLE reproduces the printed values (0.190 / 0.407 / 2.078 vs 0.193 / 0.404 / 2.077), which also confirms p.
p = 0.2 or 0.25 do not reproduce it. The randomization-only moment prevalence is 0.013 (bootstrap 95% -0.58 to
0.63). Plug-in counts violate the model (min L1 misfit 0.083 over both arms), so the theta in the paper is
carried by the Poisson shape. Table 3 alignment: the PDF extraction was ambiguous for the cells 7 and 9; I used
group 1 = (7,32,52,48,24,19,10,2,0,1), group 2 = (15,37,55,43,26,7,4), which matches the record's totals 195 and
187 and reproduces the MLE.

Numerical note: HiGHS presolve declared 9 feasible LPs infeasible at p = 0.75 (tiny cell masses); presolve is
off in `lp_theta`. Theta endpoints are divided by the pi range of the LP (pi is identified, the range is solver
tolerance, < 2e-6).

Closest known work: clark_desharnais1998 (two RR probabilities identify cheaters), Wu et al. PICTNC (cited by
the VPICT paper; not read), tian2014, LE.val1 / LE.f5_1 (liars invisible in standard lists).

## Idea A1-FACT (extend: LQ.joint_prevalence; LD.multi_sensitive with two control lists)

Proof of the closed form. F_c(a,b) = P(R_A <= a, R_B <= b) in cell c. Y_A <= a < Y_A + Z_A iff Y_A = a and
Z_A = 1, so F_CC - F_TC = P(Y_A = a, Z_A = 1, Y_B <= b) and F_CT - F_TT = P(Y_A = a, Z_A = 1, Y_B + Z_B <= b);
their difference is P(Y_A = a, Z_A = 1, Y_B = b, Z_B = 1). The other three (z_A, z_B) layers follow the same way
from the marginal Blair-Imai identities. The moment version: E[R_A R_B] is bilinear in (t_A, t_B), so its 2x2
interaction contrast is E[Z_A Z_B].

Why the other designs fail. In generating-function form, H_{zA zB}(s,u) = E[s^Y_A u^Y_B; Z_A=zA, Z_B=zB]; cell
(t_A, t_B) observes sum s^{t_A zA} u^{t_B zB} H. Four cells give four independent combinations; S (CC, TT),
O (TC, CT) and M (CC, TC, CT) give at most three, and the LP finds positive width in 675 of 675 DGPs for each.
EST4's single-list design is the same algebra with s = u.

Results: median width 0.159 (S), 0.163 (O), 0.134 (M) vs Frechet 0.204; sign of the association identified in
37 / 62 / 120 of 540 DGPs with nonzero association, vs 540 of 540 under F. Cross-list spillover (arm on one list
moves the other list's control count; own-list design effect still excluded, no liars kept): smallest share that
loses the sign under F has median 0.0116 (0.0007 to 0.069), about 0.30 |cov|, 56 of 56 J = 3 DGPs.

Caveats: DGPs are synthetic couplings of real marginals; the coupling family drives the sign counts. No real
factorial data were available in the seed (no lists.json entry holds two cross-randomised lists).

## Dropped or not pursued (hypotheses evaluated)

1. Priced lists with a binding budget (le-W7216671835 Q1). If every item costs the same, reports are
   C = min(Y*, K), T = min(Y* + Z, K), so T - C is in {0, 1} pointwise and the Blair-Imai inequalities hold in the
   population: the stated budget mechanism cannot produce the 600 LKR rejection; with a dearer sensitive item,
   substitution (dropping control items to afford it) can. Dropped as an idea: small, no counts in the record, and
   prevalence bounds under it would sit on the boundary of the held-out question (the budget footprint can be
   read as either a design effect or concealment).
2. Item sum distributional estimands (share with sensitive amount above s, median) without independence of the
   control sum: Makarov / distribution-of-treatment-effects bounds with S >= 0. Not pursued: an import close to
   EXP4 (TV and item sum) and no item-sum count data in the sandbox.
3. LISTIT item-level control answers: under assumptions stated on counts the count distribution is sufficient for
   the sharp set, so item-level data add nothing; judged too thin.
4. LICT drift bounds (le-W2910397683 Q1): balanced order makes linear drift cancel; covered by F5-4.
5. VPICT 'breakdown kappa' where the theta lower bound reaches 0: does not exist (see ii); replaced by the
   zero-cell existence result.

## What I would have wanted but did not read
Wu et al. (PICTNC) and the original triangular-model papers (Yu, Tian and Tang 2008) are the closest prior work
for A1-VPICT; Imai, Park and Greene 2015 and any 'factorial list experiment' paper for A1-FACT. Not in the seed.
