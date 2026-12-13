# Run: python3 r1_error_checks.py. 2026-12-13 printed: A1 max error 4e-16; A2 568 cases 0 violations; A3 treated-arm uniform error rescues KCG97_2 at 0.0125, MPY14_1 0.03; A5 top p=.02 free [DiM-p, DiM], indep (DiM-p)/(1-p); A6 liar cap 10% widening median 0.0349.
"""Refuter checks for FP1 / F5-2 / FP2 (nonstrategic error). Population plug-in values, no sampling noise.
A1  contamination algebra for BI type shares (random tables)
A2  convexity / masking: eps_min(mix) <= (1-a) eps_min(q*) on random tables with design effects
A3  arm-DIFFERENTIAL error (BCI's own uniform model allows p0 != p1): smallest arm gap that rescues each BI-refuted list
A4  arm-symmetric nonstrategic error that is NOT BI-consistent: primacy truncation (reads only the first m items)
A5  closed forms: free vs independent trait; uniform orientation flip when DiM > 1/2
A6  units of the '3% top error ~ 10% liar cap' comparison
"""
import sys, json, itertools
import numpy as np
import os
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds")))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import listlp as L
import xlp

rng = np.random.default_rng(7)
out = {}

def bi_shares(q0, q1):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:J + 1]
    s1 = F0 - F1
    s0 = F1 - np.concatenate([[0.0], F0[:-1]])
    return s0, s1

def eps_min(q0, q1):
    d = L.ListData(len(q0) - 1, q0, q1, True)
    return L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])

def err_vecs(J, kind):
    e0, e1 = np.zeros(J + 1), np.zeros(J + 2)
    if kind == 'top':
        e0[J] = 1; e1[J + 1] = 1
    else:
        e0[:] = 1 / (J + 1); e1[:] = 1 / (J + 2)
    return e0, e1

# ---------------- A1
mx = 0
for _ in range(500):
    J = rng.integers(2, 6)
    # random BI-consistent clean data from types
    t = rng.dirichlet(np.ones(2 * (J + 1)))
    q0 = t[:J + 1] + t[J + 1:]
    q1 = np.concatenate([t[:J + 1], [0]]) + np.concatenate([[0], t[J + 1:]])  # t[:J+1]=z0 shares, t[J+1:]=z1
    p = rng.uniform(0, .2)
    for kind in ('top', 'unif'):
        e0, e1 = err_vecs(J, kind)
        s0, s1 = bi_shares((1 - p) * q0 + p * e0, (1 - p) * q1 + p * e1)
        c0, c1 = bi_shares(q0, q1)
        if kind == 'top':
            pred1 = (1 - p) * c1.copy(); pred1[J] += p
            pred0 = (1 - p) * c0
        else:
            y = np.arange(J + 1)
            pred1 = (1 - p) * c1 + p * (y + 1) / ((J + 1) * (J + 2))
            pred0 = (1 - p) * c0 + p * (J + 1 - y) / ((J + 1) * (J + 2))
        mx = max(mx, np.abs(s0 - pred0).max(), np.abs(s1 - pred1).max())
out['A1_contamination_formula_maxerr'] = mx

# ---------------- A2 convexity on random tables with a design effect
viol = 0; n = 0; ratios = []
for _ in range(300):
    J = int(rng.integers(2, 5))
    q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
    e = eps_min(q0, q1)
    if e is None or e < 1e-6:
        continue
    for kind in ('top', 'unif'):
        a = rng.uniform(0.01, 0.3)
        e0, e1 = err_vecs(J, kind)
        em = eps_min((1 - a) * q0 + a * e0, (1 - a) * q1 + a * e1)
        n += 1
        ratios.append(em / ((1 - a) * e))
        if em > (1 - a) * e + 1e-8:
            viol += 1
out['A2_convexity'] = dict(cases=n, violations=viol, ratio_min=float(np.min(ratios)), ratio_median=float(np.median(ratios)),
                           note='ratio = eps_min(mix)/((1-a) eps_min(q*)); <1 means strict masking')

# ---------------- A3 arm-differential error rescues
lists = [xlp.data(k) for k in xlp.LISTS]
grid = np.round(np.arange(0, 0.2001, 0.0025), 4)
res3 = {}
for d in lists:
    J = d.J
    if L.bounds(d, L.blair_imai()).feasible:
        continue
    r = {'eps_min': round(eps_min(d.q0, d.q1), 4), 'n0': None}
    for kind in ('top', 'unif'):
        e0, e1 = err_vecs(J, kind)
        best = None
        for p0 in grid:
            for p1 in grid:
                c0 = d.q0 - p0 * e0; c1 = d.q1 - p1 * e1
                if c0.min() < -1e-12 or c1.min() < -1e-12:
                    continue
                c0 = c0 / (1 - p0); c1 = c1 / (1 - p1)
                s0, s1 = bi_shares(c0, c1)
                if min(s0.min(), s1.min()) >= -1e-12:
                    gap = abs(p1 - p0)
                    if best is None or gap < best[0] - 1e-12 or (abs(gap - best[0]) < 1e-12 and p0 + p1 < sum(best[1:])):
                        best = (gap, p0, p1)
        r[kind] = None if best is None else dict(gap=round(best[0], 4), p0=float(best[1]), p1=float(best[2]))
    res3[d.key] = r
out['A3_min_arm_gap_to_rescue_BI_refuted'] = res3

# ---------------- A4 primacy truncation: error respondents count only the first m items shown
def primacy_example(J=4, k=2, m=3, pc=(.6, .5, .4, .3), pi=.3, err=.1):
    """Control list items 1..J with independent yes-probs pc. Treatment list: sensitive item inserted at position k
    (1-based) so treated list = c1..c_{k-1}, S, c_k..c_J. Error respondents (share err, same in both arms,
    independent of everything) report the count among the first m items they are shown. Others truthful."""
    pc = np.array(pc)
    q0 = np.zeros(J + 1); q1 = np.zeros(J + 2)
    for c in itertools.product((0, 1), repeat=J):
        pr = np.prod(np.where(np.array(c) == 1, pc, 1 - pc))
        for z in (0, 1):
            pz = pi if z else 1 - pi
            y0 = sum(c)
            q0[y0] += pr * pz * (1 - err); q1[y0 + z] += pr * pz * (1 - err)
            ctrl_list = list(c); trt_list = list(c[:k - 1]) + [z] + list(c[k - 1:])
            q0[sum(ctrl_list[:m])] += pr * pz * err
            q1[sum(trt_list[:m])] += pr * pz * err
    return q0, q1
q0, q1 = primacy_example()
s0, s1 = bi_shares(q0, q1)
out['A4_primacy'] = dict(setup='J=4, sensitive item at position 2, 10% of BOTH arms read only first 3 items, pi=.3',
                         min_BI_share=float(min(s0.min(), s1.min())), eps_min=eps_min(q0, q1),
                         DiM=float(np.arange(6) @ q1 - np.arange(5) @ q0))
q0b, q1b = primacy_example(k=5)   # sensitive item last: consistent
s0b, s1b = bi_shares(q0b, q1b)
out['A4_primacy_item_last'] = dict(min_BI_share=float(min(s0b.min(), s1b.min())), eps_min=eps_min(q0b, q1b))
# sample-size needed: one-sided z for the most negative cell at n per arm
def zcell(q0, q1, n):
    J = len(q0) - 1
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:J + 1]
    s0, s1 = bi_shares(q0, q1)
    v1 = F0 * (1 - F0) / n + F1 * (1 - F1) / n
    F0m = np.concatenate([[0.0], F0[:-1]])
    v0 = F1 * (1 - F1) / n + F0m * (1 - F0m) / n
    z = np.concatenate([s0 / np.sqrt(v0 + 1e-15), s1 / np.sqrt(v1 + 1e-15)])
    return float(z.min())
out['A4_primacy_min_z_n1000_per_arm'] = zcell(q0, q1, 1000)
for err in (.2, .3):
    qa, qb = primacy_example(err=err)
    out[f'A4_primacy_err{err}'] = dict(eps_min=eps_min(qa, qb), min_z_n1000=zcell(qa, qb, 1000))

# ---------------- A5 closed forms vs LP (BI on truthful respondents, top error share exactly p)
res5 = {}
for d in lists:
    if not L.bounds(d, L.blair_imai()).feasible:
        continue
    p = 0.02
    if d.q1[-1] < p:   # data cap (affirmative coding raw top cell)
        continue
    if not d.affirmative:
        continue
    free = xlp.bounds(d, eps=None, liar=None, top=('=', p))
    ind = xlp.bounds(d, eps=None, liar=None, top=('=', p), indep=True)
    D = d.dim
    res5[d.key] = dict(DiM=round(D, 4), free_LP=[round(x, 4) for x in free], free_formula=[round(D - p, 4), round(D, 4)],
                       indep_LP=[round(x, 4) for x in ind], indep_formula=round((D - p) / (1 - p), 4))
out['A5_top_exact_p02_free_vs_indep'] = res5
# uniform orientation: synthetic list with DiM > 1/2
J = 3; pi = .7
q0 = np.array([.1, .3, .4, .2]); q1 = (1 - pi) * np.append(q0, 0) + pi * np.insert(q0, 0, 0)
D = float(np.arange(5) @ q1 - np.arange(4) @ q0)
pgrid = np.linspace(0, .1, 11)
vals = [(D - p / 2) / (1 - p) for p in pgrid]
out['A5_uniform_DiM_gt_half'] = dict(DiM=D, pi_of_p=[round(v, 4) for v in vals],
                                     note='pi(p) increases in p, so the set is [DiM, pi(pbar)], not [pi(pbar), DiM]')
# how many engine lists have DiM > .5 (after mirroring)?
out['A5_lists_DiM_gt_half'] = [d.key for d in lists if d.dim > .5]

# ---------------- A6 units: top error (share of everyone) vs liar cap (share of holders)
res6 = []
for d in lists:
    if not L.bounds(d, L.blair_imai()).feasible:
        continue
    b0 = L.bounds(d, L.blair_imai())
    bl = L.bounds(d, [L.NoDesignEffect(), L.LiarCap(.10), L.NoFalseConfessions()])
    res6.append(dict(key=d.key, DiM=round(d.dim, 4), liar10_widening=round(bl.upper - b0.upper, 4),
                     formula_DiM_d_over_1md=round(d.dim * .1 / .9, 4), liar10_as_share_of_everyone=round(bl.upper * .1, 4)))
out['A6_liarcap_units'] = res6
out['A6_median_liar10_widening'] = float(np.median([r['liar10_widening'] for r in res6]))
out['A6_median_liar_share_of_everyone_at_upper'] = float(np.median([r['liar10_as_share_of_everyone'] for r in res6]))

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r1_results.json'), 'w'), indent=1)
for k, v in out.items():
    print(k, ':', json.dumps(v)[:1500])
