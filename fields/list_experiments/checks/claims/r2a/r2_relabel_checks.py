# Run: python3 r2_relabel_checks.py. 2026-12-13 printed: B1 DE among holders only: infeasible without liars, min liar share 0.094; B2 pi from cell 0 0.30 vs top cell 0.12; B3 double list DiM_A 0.146, DiM_B 0.298, no-DE/no-liars/no-FC infeasible; B4 1500 cases 0 disagreements.
"""Refuter checks for F5-1 / VAL1 (relabelling: count data cannot detect liars or false confessions).
B1  trait-dependent design effect (DE allowed only among holders): liars change feasibility
B2  control count independent of trait (Imai 2011 / Blair-Imai 2012 ML-type assumption): liars detectable
B3  double-list design with list-specific (ceiling) lying: no-DE + no-liars + no-FC rejected by counts alone
B4  ceiling/floor liar restriction: relabelling survives (feasibility identical)
Population plug-in values, no sampling noise.
"""
import sys, json, itertools
import numpy as np
from scipy.optimize import linprog, minimize_scalar
import os
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds")))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import listlp as L

out = {}
binom = lambda J, p: np.array([__import__('math').comb(J, y) * p**y * (1 - p)**(J - y) for y in range(J + 1)])

# ---------------- B1: DE only among holders (holders may change control answers; non-holders may not)
J = 3
q0c = binom(J, .5); pi = .3
# DGP: holders with y0 >= 1 deflate control count to 0 and LIE (report 0) with prob .5; others truthful, no DE
q0 = q0c.copy()
q1 = np.zeros(J + 2)
for y in range(J + 1):
    q1[y] += (1 - pi) * q0c[y]                      # non-holders, no DE
    if y >= 1:
        q1[0] += pi * q0c[y] * .5                   # holder, y1=0, liar -> reports 0
        q1[y + 1] += pi * q0c[y] * .5               # holder truthful, no DE
    else:
        q1[1] += pi * q0c[y]
d = L.ListData(J, q0, q1, True)

class DEOnlyHolders(L.Assumption):
    def apply(self, m):
        m.zero |= (m.z == 0) & (m.y1 != m.y0)

r_noliar = L.bounds(d, [DEOnlyHolders(), L.NoLiars(), L.NoFalseConfessions()])
r_liar = L.bounds(d, [DEOnlyHolders(), L.NoFalseConfessions()])
r_tvnoliar = L.bounds(d, [L.DesignEffectTV(1.0), L.NoLiars(), L.NoFalseConfessions()])
out['B1_DE_only_holders'] = dict(q1_0_vs_q0_0=[round(q1[0], 4), round(q0[0], 4)],
                                 feasible_no_liars=r_noliar.feasible, feasible_liars_free=r_liar.feasible,
                                 bounds_liars_free=[r_liar.lower, r_liar.upper] if r_liar.feasible else None,
                                 feasible_trait_agnostic_DE_no_liars=r_tvnoliar.feasible,
                                 min_liar_share=L.min_share(d, [DEOnlyHolders(), L.NoFalseConfessions()],
                                                            lambda m: m.liar))

# ---------------- B2: Y0 independent of Z, no DE, ceiling liars
J = 3; c = binom(J, .6); pi = .3; lam = .6     # holders at y0=J lie with prob lam
q0 = c.copy()
q1 = (1 - pi) * np.append(c, 0) + pi * np.insert(c, 0, 0)
q1[J + 1] -= pi * c[J] * lam; q1[J] += pi * c[J] * lam
# fit the no-liar independence model q1 = (1-p) q0 + p shift(q0) by least squares in p (exact identification
# would give zero residual if consistent)
def resid(p):
    return np.sum(((1 - p) * np.append(q0, 0) + p * np.insert(q0, 0, 0) - q1) ** 2)
fit = minimize_scalar(resid, bounds=(0, 1), method='bounded')
# with liars: pi and lam identified from middle and top cells
pi_hat = (q1[1] - q0[1] * 1 + q0[0] * 0)  # placeholder, solved below
A = None
out['B2_indep_ceiling_liars'] = dict(DiM=float(np.arange(J + 2) @ q1 - np.arange(J + 1) @ q0),
                                     noliar_indep_best_p=round(fit.x, 4), noliar_indep_min_sq_resid=float(fit.fun),
                                     pi_from_cell0=float(1 - q1[0] / q0[0]), pi_from_topcell=float(q1[J + 1] / q0[J]),
                                     note='under Y0 indep Z with no liars, q1(0)/q0(0) and q1(J+1)/q0(J) must agree; '
                                          'ceiling liars make them differ, so counts alone reject no liars; the LP '
                                          '(trait-agnostic) model with no liars is still feasible:',
                                     BI_feasible=L.bounds(L.ListData(J, q0, q1, True), L.blair_imai()).feasible)

# ---------------- B3: double list experiment, no DE, list-specific ceiling lying
JA = JB = 3
cA, cB = binom(JA, .8), binom(JB, .2)       # list A often at ceiling, list B rarely
pi = .3; lam = 1.0                           # holders at the treated list's ceiling always lie
# types: (a, b, z, wA, wB); joint of controls independent here (any joint works)
types = [(a, b, z, wA, wB) for a in range(JA + 1) for b in range(JB + 1) for z in (0, 1) for wA in (0, 1) for wB in (0, 1)]
def obs(t, grp):
    a, b, z, wA, wB = t
    return (a + (z ^ wA), b) if grp == 'A' else (a, b + (z ^ wB))
# true distribution
truth = {}
for a in range(JA + 1):
    for b in range(JB + 1):
        for z in (0, 1):
            p = cA[a] * cB[b] * (pi if z else 1 - pi)
            wA = int(z == 1 and a == JA and True); wB = int(z == 1 and b == JB)
            truth[(a, b, z, wA, wB)] = truth.get((a, b, z, wA, wB), 0) + p
def margins(x):
    gA, gB = {}, {}
    for t, p in zip(types, x):
        gA[obs(t, 'A')] = gA.get(obs(t, 'A'), 0) + p
        gB[obs(t, 'B')] = gB.get(obs(t, 'B'), 0) + p
    return gA, gB
xtrue = np.array([truth.get(t, 0.0) for t in types])
gA, gB = margins(xtrue)
cellsA = sorted(set(obs(t, 'A') for t in types)); cellsB = sorted(set(obs(t, 'B') for t in types))
Aeq = [[float(obs(t, 'A') == cc) for t in types] for cc in cellsA] + [[float(obs(t, 'B') == cc) for t in types] for cc in cellsB]
beq = [gA.get(cc, 0) for cc in cellsA] + [gB.get(cc, 0) for cc in cellsB]
def feas(allow):
    bnds = []
    for (a, b, z, wA, wB) in types:
        ok = True
        if z == 1 and (wA or wB) and 'liars' not in allow: ok = False
        if z == 0 and (wA or wB) and 'fc' not in allow: ok = False
        bnds.append((0, None) if ok else (0, 0))
    zvec = np.array([t[2] for t in types], float)
    r = linprog(zvec, A_eq=np.array(Aeq), b_eq=beq, bounds=bnds, method='highs')
    if r.status == 2: return None
    r2 = linprog(-zvec, A_eq=np.array(Aeq), b_eq=beq, bounds=bnds, method='highs')
    return (round(r.fun, 4), round(-r2.fun, 4))
DiMA = sum(k[0] * v for k, v in gA.items()) - sum(a * cA[a] for a in range(JA + 1))
DiMB = sum(k[1] * v for k, v in gB.items()) - sum(b * cB[b] for b in range(JB + 1))
out['B3_double_list'] = dict(DiM_A=round(DiMA, 4), DiM_B=round(DiMB, 4),
                             noDE_noLiars_noFC=feas(()), noDE_liars_noFC=feas(('liars',)),
                             noDE_noLiars_FC=feas(('fc',)), noDE_both=feas(('liars', 'fc')),
                             note='single-list relabelling needs flipping z, which turns a liar in list A into a '
                                  'false confessor in list B; with no FC this is not available')
# each single list alone: BI feasible?
for nm, (cc, J_, g, idx) in {'A': (cA, JA, gA, 0), 'B': (cB, JB, gB, 1)}.items():
    qt = np.zeros(J_ + 2)
    for k, v in g.items(): qt[k[idx]] += v
    out[f'B3_list_{nm}_alone_BI_feasible'] = L.bounds(L.ListData(J_, cc, qt, True), L.blair_imai()).feasible

# ---------------- B4: ceiling/floor liars restriction keeps feasibility identical on random tables
dis = 0; n = 0
rng = np.random.default_rng(3)
for _ in range(500):
    J = int(rng.integers(2, 5)); q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
    d = L.ListData(J, q0, q1, True)
    for base in ([L.NoDesignEffect()], [L.DesignEffectTV(.03)], [L.DesignEffectSign('down')]):
        f1 = L.bounds(d, base + [L.NoLiars(), L.NoFalseConfessions()]).feasible
        f2 = L.bounds(d, base + [L.LiarsOnlyAt({0, J}), L.NoFalseConfessions()]).feasible
        f3 = L.bounds(d, base + [L.NoFalseConfessions()]).feasible
        n += 1; dis += (f1 != f2) + (f1 != f3)
out['B4_ceiling_floor_relabel_disagreements'] = dict(cases=n, disagreements=int(dis))

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r2_results.json'), 'w'), indent=1, default=str)
for k, v in out.items(): print(k, ':', v)
