"""Two list experiments on the same respondents: what each assignment design identifies about the JOINT
distribution of the two sensitive traits (estimand LQ.joint_prevalence; association of two sensitive traits).

Setting. Lists A (J_A control items, trait Z_A) and B (J_B, Z_B) are both asked of every respondent. Arm on list A
t_A in {C, T} and arm on list B t_B in {C, T}. Reports R_A = Y_A + t_A Z_A, R_B = Y_B + t_B Z_B (no design effect,
no liars, no false confessions, as in Blair and Imai 2012, applied list by list). Designs (which (t_A, t_B) cells
are fielded, each with the joint table of (R_A, R_B)):
    F  factorial, independent randomisation: CC, TC, CT, TT
    S  same arm (respondent is control or treated on both lists): CC, TT
    O  opposite arms (each respondent sees exactly one sensitive item, two-list analogue of the double list): TC, CT
    M  one sensitive item at most, shared pure control: CC, TC, CT
Closed form (proved in NOTES.md): with bivariate CDFs F_c(a, b) of (R_A, R_B) in cell c,
    P(Y_A = a, Z_A = 1, Y_B = b, Z_B = 1) = F_CC(a,b) - F_TC(a,b) - F_CT(a,b) + F_TT(a,b),
so F identifies the whole joint table of (Y_A, Z_A, Y_B, Z_B) and the joint prevalence
P(Z_A = Z_B = 1) = E[R_A R_B | TT] - E[R_A R_B | TC] - E[R_A R_B | CT] + E[R_A R_B | CC].
S, O and M do not: sharp bounds by LP over the latent types (y_A, y_B, z_A, z_B).

Spillover (a design effect across lists, own-list design effect still excluded, no liars kept): the arm on list A
may change list B's control-item count and vice versa. Types (yA|tB=C, yA|tB=T, yB|tA=C, yB|tA=T, zA, zB); TV budget
eps on P(any control count moves with the other list's arm). Under F we compute the smallest eps at which the sign
of the association (P11 - pi_A pi_B) is no longer identified.

DGPs: marginal (Y, Z) tables taken from real lists whose Blair-Imai shares are all non-negative (the engine's
closed form on the observed counts, read as a population), coupled by r in {-1, -0.5, 0, 0.5, 1}: r > 0 mixes the
independent coupling with the comonotone (north-west corner on (z desc, y asc)) coupling, r < 0 with the
antitone one. These DGPs build in no design effect, no liars and no spillover; they are identification
illustrations, not evidence about those assumptions.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE)
import listdata as D  # noqa: E402
from runstamp import Run  # noqa: E402
sys.path.insert(0, os.path.join(D.ROOT, "bounds"))
import listlp as L  # noqa: E402

CELLS = {"CC": (0, 0), "TC": (1, 0), "CT": (0, 1), "TT": (1, 1)}
DESIGNS = {"F": ["CC", "TC", "CT", "TT"], "S": ["CC", "TT"], "O": ["TC", "CT"], "M": ["CC", "TC", "CT"]}


# ------------------------------------------------------------------ DGPs

def marginal(key):
    d = D.load(key, coordinate="engine")
    s = L.blair_imai_shares(d)
    m = np.zeros((d.J + 1, 2))
    for (y, z), v in s.items():
        m[y, z] = v
    return m


def nw_coupling(a, b):
    """North-west-corner (comonotone) coupling of two pmfs given as 1-d arrays in their sort order."""
    a, b = a.copy(), b.copy()
    out = np.zeros((len(a), len(b)))
    i = j = 0
    while i < len(a) and j < len(b):
        m = min(a[i], b[j])
        out[i, j] += m
        a[i] -= m; b[j] -= m
        if a[i] <= 1e-15:
            i += 1
        if b[j] <= 1e-15:
            j += 1
    return out


def joint(mA, mB, r):
    """P[yA, zA, yB, zB] with marginals mA (J_A+1 x 2) and mB, coupling parameter r in [-1, 1]."""
    order = lambda m: [(y, z) for z in (1, 0) for y in range(m.shape[0])]
    oA, oB = order(mA), order(mB)
    a = np.array([mA[y, z] for y, z in oA]); b = np.array([mB[y, z] for y, z in oB])
    if r < 0:
        oB = oB[::-1]; b = b[::-1]
    ext = nw_coupling(a, b)
    ind = np.outer(a, b)
    c = (1 - abs(r)) * ind + abs(r) * ext
    P = np.zeros((mA.shape[0], 2, mB.shape[0], 2))
    for i, (ya, za) in enumerate(oA):
        for j, (yb, zb) in enumerate(oB):
            P[ya, za, yb, zb] += c[i, j]
    return P


def observe(P, cell):
    tA, tB = CELLS[cell]
    JA, JB = P.shape[0] - 1, P.shape[2] - 1
    Q = np.zeros((JA + 2, JB + 2))
    for ya, za, yb, zb in itertools.product(range(JA + 1), (0, 1), range(JB + 1), (0, 1)):
        Q[ya + tA * za, yb + tB * zb] += P[ya, za, yb, zb]
    return Q


# ------------------------------------------------------------------ closed form

def closed_form_p11(obs):
    F = {c: np.cumsum(np.cumsum(obs[c], 0), 1) for c in obs}
    T = F["CC"] - F["TC"] - F["CT"] + F["TT"]          # P(Y_A=a, Z_A=1, Y_B=b, Z_B=1) for a <= J_A, b <= J_B
    return T[:-1, :-1]


def moment_p11(obs):
    e = {}
    for c, Q in obs.items():
        a, b = np.arange(Q.shape[0]), np.arange(Q.shape[1])
        e[c] = float(a @ Q @ b)
    return e["TT"] - e["TC"] - e["CT"] + e["CC"]


# ------------------------------------------------------------------ LPs

def lp_bounds(obs, design, JA, JB, spill_eps=None, target="p11", extra=None):
    """Sharp [min, max] of P(Z_A=Z_B=1) over latent types consistent with the design's cell tables.
    spill_eps None: no spillover. Else types carry yA under tB=C/T and yB under tA=C/T, with
    P(any control count moves) <= spill_eps."""
    if spill_eps is None:
        types = [(ya, ya, yb, yb, za, zb) for ya in range(JA + 1) for yb in range(JB + 1)
                 for za in (0, 1) for zb in (0, 1)]
    else:
        types = [(ya0, ya1, yb0, yb1, za, zb) for ya0 in range(JA + 1) for ya1 in range(JA + 1)
                 for yb0 in range(JB + 1) for yb1 in range(JB + 1) for za in (0, 1) for zb in (0, 1)]
    T = np.array(types)
    nT = len(T)
    Aeq, beq = [np.ones(nT)], [1.0]
    for c in DESIGNS[design]:
        tA, tB = CELLS[c]
        ra = np.where(tB == 0, T[:, 0], T[:, 1]) + tA * T[:, 4]
        rb = np.where(tA == 0, T[:, 2], T[:, 3]) + tB * T[:, 5]
        Q = obs[c]
        for a in range(JA + 2):
            for b in range(JB + 2):
                if a == JA + 1 and b == JB + 1 and c == DESIGNS[design][-1]:
                    pass
                Aeq.append(((ra == a) & (rb == b)).astype(float)); beq.append(Q[a, b])
    Aub, bub = [], []
    if spill_eps is not None:
        moved = ((T[:, 0] != T[:, 1]) | (T[:, 2] != T[:, 3])).astype(float)
        Aub.append(moved); bub.append(spill_eps)
    if extra:
        for row_fn, rhs in extra:
            Aub.append(row_fn(T)); bub.append(rhs)
    p11 = ((T[:, 4] == 1) & (T[:, 5] == 1)).astype(float)
    kw = dict(A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)] * nT, method="highs")
    if Aub:
        kw.update(A_ub=np.array(Aub), b_ub=np.array(bub))
    lo = linprog(p11, **kw)
    hi = linprog(-p11, **kw)
    if lo.status != 0 or hi.status != 0:
        return None
    return float(lo.fun), float(-hi.fun)


def min_spill_to_flip(obs, JA, JB, piA, piB, sign):
    """Smallest spillover share at which some consistent model has P11 - piA piB of the opposite sign (or 0)."""
    types = [(ya0, ya1, yb0, yb1, za, zb) for ya0 in range(JA + 1) for ya1 in range(JA + 1)
             for yb0 in range(JB + 1) for yb1 in range(JB + 1) for za in (0, 1) for zb in (0, 1)]
    T = np.array(types)
    nT = len(T)
    Aeq, beq = [np.ones(nT)], [1.0]
    for c in DESIGNS["F"]:
        tA, tB = CELLS[c]
        ra = np.where(tB == 0, T[:, 0], T[:, 1]) + tA * T[:, 4]
        rb = np.where(tA == 0, T[:, 2], T[:, 3]) + tB * T[:, 5]
        for a in range(JA + 2):
            for b in range(JB + 2):
                Aeq.append(((ra == a) & (rb == b)).astype(float)); beq.append(obs[c][a, b])
    p11 = ((T[:, 4] == 1) & (T[:, 5] == 1)).astype(float)
    moved = ((T[:, 0] != T[:, 1]) | (T[:, 2] != T[:, 3])).astype(float)
    # pi_A and pi_B stay identified under spillover (own-arm contrasts within the other list's arm)
    row = sign * p11
    r = linprog(moved, A_ub=row[None], b_ub=[sign * piA * piB], A_eq=np.array(Aeq), b_eq=np.array(beq),
                bounds=[(0, None)] * nT, method="highs")
    return float(r.fun) if r.status == 0 else None


# ------------------------------------------------------------------ main

def main():
    keys = [k for k in D.datasets() if min(L.blair_imai_shares(D.load(k, "engine")).values()) >= 0]
    pairs = []
    for a, b in itertools.combinations(keys, 2):
        try:
            D.independent([a, b])
            pairs.append((a, b))
        except D.DependenceError:
            pass
    rs = (-1.0, -0.5, 0.0, 0.5, 1.0)
    rows = []
    cf_ok = n_cf = 0
    for a, b in pairs:
        mA, mB = marginal(a), marginal(b)
        JA, JB = mA.shape[0] - 1, mB.shape[0] - 1
        piA, piB = mA[:, 1].sum(), mB[:, 1].sum()
        frechet = (max(0.0, piA + piB - 1), min(piA, piB))
        for r in rs:
            P = joint(mA, mB, r)
            obs = {c: observe(P, c) for c in CELLS}
            truth = P[:, 1, :, 1].sum()
            cf = closed_form_p11(obs)
            n_cf += 1
            cf_ok += bool(np.allclose(cf, P[:, 1, :, 1], atol=1e-12) and abs(moment_p11(obs) - truth) < 1e-12)
            row = dict(A=a, B=b, r=r, piA=piA, piB=piB, p11=truth, cov=truth - piA * piB, frechet=frechet)
            for dsg in DESIGNS:
                bd = lp_bounds(obs, dsg, JA, JB)
                row[dsg] = bd
            rows.append(row)
    out = dict(keys=keys, n_lists=len(keys), n_pairs=len(pairs), closed_form_check=dict(ok=cf_ok, n=n_cf))
    summ = {}
    for dsg in DESIGNS:
        w = np.array([(rw[dsg][1] - rw[dsg][0]) for rw in rows])
        fw = np.array([rw["frechet"][1] - rw["frechet"][0] for rw in rows])
        rel = w / np.where(fw > 0, fw, np.nan)
        sign_id = np.array([(rw[dsg][0] > rw["piA"] * rw["piB"] + 1e-9) or (rw[dsg][1] < rw["piA"] * rw["piB"] - 1e-9)
                            for rw in rows])
        nonzero = np.array([abs(rw["cov"]) > 1e-6 for rw in rows])
        contains = all(rw[dsg][0] - 1e-7 <= rw["p11"] <= rw[dsg][1] + 1e-7 for rw in rows)
        summ[dsg] = dict(width_median=float(np.median(w)), width_max=float(w.max()), width_min=float(w.min()),
                         width_over_frechet_median=float(np.nanmedian(rel)),
                         sign_identified=int(sign_id[nonzero].sum()), n_nonzero_cov=int(nonzero.sum()),
                         truth_inside_all=bool(contains))
    out["design_summary"] = summ
    out["frechet_width_median"] = float(np.median([rw["frechet"][1] - rw["frechet"][0] for rw in rows]))
    out["rows"] = rows

    # spillover breakdown under F, J = 3 pairs only (type count (J+1)^4 * 4), r = +0.5 and -0.5
    spill = []
    for a, b in pairs:
        mA, mB = marginal(a), marginal(b)
        if mA.shape[0] != 4 or mB.shape[0] != 4:
            continue
        piA, piB = mA[:, 1].sum(), mB[:, 1].sum()
        for r in (0.5, -0.5):
            P = joint(mA, mB, r)
            obs = {c: observe(P, c) for c in CELLS}
            cov = P[:, 1, :, 1].sum() - piA * piB
            sign = 1 if cov > 0 else -1
            e = min_spill_to_flip(obs, 3, 3, piA, piB, sign)
            spill.append(dict(A=a, B=b, r=r, cov=cov, eps_star=e, eps_over_abscov=(e / abs(cov) if e else None)))
    es = np.array([s["eps_star"] for s in spill if s["eps_star"] is not None])
    out["spillover"] = dict(n=len(spill), n_solved=int(len(es)), eps_star_median=float(np.median(es)),
                            eps_star_min=float(es.min()), eps_star_max=float(es.max()),
                            ratio_median=float(np.median([s["eps_over_abscov"] for s in spill if s["eps_over_abscov"]])),
                            rows=spill)
    return out


if __name__ == "__main__":
    with Run(__file__, data=[os.path.join(D.ROOT, "bounds", "data", "lists.json")], seed=0,
             root=os.path.join(HERE, "results")) as run:
        res = main()
        run.save("factorial_results.json", res)
        print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1, default=float)[:5000])
        print("stamp", run.stamp)
