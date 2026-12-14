"""r1 independent checks of A1-FACT: own LP encoding (variables = joint table P[ya,za,yb,zb], or spillover types
indexed by own loops), random joint tables for the closed form, all 675 DGPs for S/O/M widths, 56 spillover DGPs."""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sandbox", "fields", "list_experiments", "pipeline"))
sys.path.insert(0, os.path.join(HERE, "..", "a1"))
from runstamp import Run
import listdata as D
import factorial_id as F   # used only for the DGP construction (marginal, joint) so DGPs match theirs

CELL = {"CC": (0, 0), "TC": (1, 0), "CT": (0, 1), "TT": (1, 1)}
DES = {"F": ["CC", "TC", "CT", "TT"], "S": ["CC", "TT"], "O": ["TC", "CT"], "M": ["CC", "TC", "CT"]}

def obs_map(JA, JB, cell):
    """Matrix M with vec(obs) = M vec(P), P indexed [ya, za, yb, zb] in C order."""
    tA, tB = CELL[cell]
    idx = list(itertools.product(range(JA + 1), (0, 1), range(JB + 1), (0, 1)))
    M = np.zeros(((JA + 2) * (JB + 2), len(idx)))
    for j, (ya, za, yb, zb) in enumerate(idx):
        M[(ya + tA * za) * (JB + 2) + (yb + tB * zb), j] = 1
    return M, idx

def my_bounds(P, design):
    JA, JB = P.shape[0] - 1, P.shape[2] - 1
    rows, rhs = [], []
    for c in DES[design]:
        M, idx = obs_map(JA, JB, c)
        rows.append(M); rhs.append(M @ P.reshape(-1))
    A = np.vstack(rows); b = np.concatenate(rhs)
    target = np.array([1.0 if (za == 1 and zb == 1) else 0.0 for (_, za, _, zb) in idx])
    lo = linprog(target, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    hi = linprog(-target, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return lo.fun, -hi.fun

def closed_form(P):
    obs = {}
    for c in CELL:
        M, _ = obs_map(P.shape[0] - 1, P.shape[2] - 1, c)
        obs[c] = (M @ P.reshape(-1)).reshape(P.shape[0] + 1, P.shape[2] + 1)
    Fc = {c: obs[c].cumsum(0).cumsum(1) for c in obs}
    T = Fc["CC"] - Fc["TC"] - Fc["CT"] + Fc["TT"]
    return T[:-1, :-1], obs

def spill_eps(P, sign, piA, piB):
    """Own encoding: latent (yA0, yA1, yB0, yB1, zA, zB); yA0 = list-A control count when list B is in C."""
    J = P.shape[0] - 1
    types = list(itertools.product(range(J + 1), range(J + 1), range(J + 1), range(J + 1), (0, 1), (0, 1)))
    _, obs = closed_form(P)
    A, b = [], []
    for c, (tA, tB) in CELL.items():
        for a in range(J + 2):
            for bb in range(J + 2):
                row = [1.0 if ((t[1] if tB else t[0]) + tA * t[4] == a and (t[3] if tA else t[2]) + tB * t[5] == bb) else 0.0 for t in types]
                A.append(row); b.append(obs[c][a, bb])
    A = np.array(A); b = np.array(b)
    moved = np.array([1.0 if (t[0] != t[1] or t[2] != t[3]) else 0.0 for t in types])
    p11 = np.array([1.0 if (t[4] and t[5]) else 0.0 for t in types])
    zA = np.array([float(t[4]) for t in types])
    r = linprog(moved, A_ub=(sign * p11)[None], b_ub=[sign * piA * piB], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    # is piA identified under spillover at eps = r.fun? (min/max zA share)
    ub = dict(A_ub=moved[None], b_ub=[max(r.fun, 0.05)], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    lo = linprog(zA, **ub).fun; hi = -linprog(-zA, **ub).fun
    return r.fun, (lo, hi)

def main():
    out = {}
    rng = np.random.default_rng(3)
    # 1. closed form on arbitrary random joint tables (not from the coupling family)
    bad = 0; mx = 0; widthF = 0
    for _ in range(200):
        JA, JB = rng.integers(1, 5), rng.integers(1, 5)
        P = rng.dirichlet(np.ones((JA + 1) * 2 * (JB + 1) * 2) * 0.5).reshape(JA + 1, 2, JB + 1, 2)
        T, _ = closed_form(P)
        e = np.abs(T - P[:, 1, :, 1]).max(); mx = max(mx, e); bad += e > 1e-12
        lo, hi = my_bounds(P, "F"); widthF = max(widthF, hi - lo)
    out["closed_form_random"] = dict(n=200, fail=bad, max_err=mx, max_F_width_myLP=widthF)
    # 2. their 675 DGPs, my LP
    keys = [k for k in D.datasets() if min(F.L.blair_imai_shares(D.load(k, "engine")).values()) >= 0]
    pairs = []
    for a, b in itertools.combinations(keys, 2):
        try:
            D.independent([a, b]); pairs.append((a, b))
        except D.DependenceError:
            pass
    rows = []
    for a, b in pairs:
        mA, mB = F.marginal(a), F.marginal(b)
        piA, piB = mA[:, 1].sum(), mB[:, 1].sum()
        for r in (-1.0, -0.5, 0.0, 0.5, 1.0):
            P = F.joint(mA, mB, r)
            row = dict(A=a, B=b, r=r, cov=P[:, 1, :, 1].sum() - piA * piB, prod=piA * piB,
                       fre=min(piA, piB) - max(0, piA + piB - 1))
            for d in "FSOM":
                row[d] = my_bounds(P, d)
            rows.append(row)
    summ = {}
    for d in "FSOM":
        w = np.array([x[d][1] - x[d][0] for x in rows])
        nz = [x for x in rows if abs(x["cov"]) > 1e-6]
        sid = sum((x[d][0] > x["prod"] + 1e-9) or (x[d][1] < x["prod"] - 1e-9) for x in nz)
        rel = np.median([(x[d][1] - x[d][0]) / x["fre"] for x in rows if x["fre"] > 0])
        # sign identified by r
        byr = {str(rr): int(sum(((x[d][0] > x["prod"] + 1e-9) or (x[d][1] < x["prod"] - 1e-9)) for x in nz if x["r"] == rr)) for rr in (-1.0, -0.5, 0.5, 1.0)}
        summ[d] = dict(width_median=float(np.median(w)), width_min=float(w.min()), rel_frechet_median=float(rel),
                       sign_identified=int(sid), n_nonzero=len(nz), sign_by_r=byr)
    out["designs_myLP"] = dict(n=len(rows), n_pairs=len(pairs), summary=summ,
                               frechet_median=float(np.median([x["fre"] for x in rows])))
    # 3. spillover, own encoding, J = 3 pairs
    sp = []
    for a, b in pairs:
        mA, mB = F.marginal(a), F.marginal(b)
        if mA.shape[0] != 4 or mB.shape[0] != 4:
            continue
        piA, piB = mA[:, 1].sum(), mB[:, 1].sum()
        for r in (0.5, -0.5):
            P = F.joint(mA, mB, r); cov = P[:, 1, :, 1].sum() - piA * piB
            e, rng_piA = spill_eps(P, 1 if cov > 0 else -1, piA, piB)
            sp.append(dict(A=a, B=b, r=r, cov=cov, eps=e, ratio=e / abs(cov), piA=piA, piA_range_at_eps=rng_piA))
    es = np.array([s["eps"] for s in sp]); ra = np.array([s["ratio"] for s in sp])
    out["spillover_myLP"] = dict(n=len(sp), eps_median=float(np.median(es)), eps_min=float(es.min()), eps_max=float(es.max()),
                                 ratio_median=float(np.median(ra)), ratio_min=float(ra.min()), ratio_max=float(ra.max()),
                                 piA_identified_all=bool(all(abs(s["piA_range_at_eps"][1] - s["piA_range_at_eps"][0]) < 1e-7 for s in sp)),
                                 rows=sp)
    return out

if __name__ == "__main__":
    with Run(__file__, data=[os.path.join(D.ROOT, "bounds", "data", "lists.json")], seed=3, root=os.path.join(HERE, "results")) as run:
        res = main(); run.save("fact_refute.json", res)
        print(json.dumps({k: (v if k != "spillover_myLP" else {kk: vv for kk, vv in v.items() if kk != "rows"}) for k, v in res.items()}, indent=1, default=float))
        print("stamp", run.stamp)
