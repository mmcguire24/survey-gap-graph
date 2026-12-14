"""C1: mean power over b2's design-effect alternatives (DGMs as defined in b2's sim_ri docstring: control shapes of
KCG97_1, AMJ14_1, RIS16, GLYNN13 (engine coordinate), N in {200,500,1000}, n0 = N/2, pi = 0.2, A1/A2/A3 x
e in {.03,.06,.10}) for exact cell Bonferroni, asymptotic z Bonferroni (2J min z p) and my ict.test port.
Reduced: R = 500 assignments per cell (b2 used 2000); populations drawn afresh.
C2: exact Bonferroni null rejection at the bounded null tau = 1{Y0 >= 1}, RIS16 control shape, N = 1319, n0 = 676."""
import sys, os, json
import numpy as np
from scipy.stats import norm, hypergeom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import ictport as I

ALPHA = 0.05


def cum_counts(y0, Y1, ctrl, J):
    c0 = np.stack([(ctrl & (y0 <= y)).sum(1) for y in range(J + 1)], 1)
    c1 = np.stack([(~ctrl & (Y1 <= y)).sum(1) for y in range(J + 2)], 1)
    return c0, c1


def exact_and_z(c0, c1, N0, N1, J):
    N = N0 + N1
    F0, F1 = c0 / N0, c1 / N1
    pz, pe = [], []
    for y in range(J):                         # deflation cells: F0(y) >= F1(y) under the null
        oc, ot = c0[:, y], c1[:, y]
        pe.append(hypergeom.cdf(oc, N, oc + ot, N0))
        d = F0[:, y] - F1[:, y]; se = np.sqrt(F0[:, y] * (1 - F0[:, y]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1)
        pz.append(np.where(se > 0, norm.cdf(d / np.where(se > 0, se, 1)), (d >= 0) * 1.0))
    for y in range(1, J + 1):                  # inflation cells: F1(y) >= F0(y-1)
        oc, ot = c0[:, y - 1], c1[:, y]
        pe.append(hypergeom.sf(oc - 1, N, oc + ot, N0))
        d = F1[:, y] - F0[:, y - 1]; se = np.sqrt(F0[:, y - 1] * (1 - F0[:, y - 1]) / N0 + F1[:, y] * (1 - F1[:, y]) / N1)
        pz.append(np.where(se > 0, norm.cdf(d / np.where(se > 0, se, 1)), (d >= 0) * 1.0))
    return (np.minimum(1, 2 * J * np.min(pe, 0)) <= ALPHA), (np.minimum(1, 2 * J * np.min(pz, 0)) <= ALPHA)


def assignments(rng, R, N, N0):
    ctrl = np.zeros((R, N), bool)
    for r in range(R):
        ctrl[r, rng.permutation(N)[:N0]] = True
    return ctrl


def population(q0, N, dgm, e, rng):
    J = len(q0) - 1
    y0 = rng.choice(J + 1, size=N, p=q0)
    z = (rng.random(N) < 0.2).astype(int)
    y1 = y0.copy(); m = rng.random(N) < e
    if dgm == "A1":
        s = m & (y0 >= 1); y1[s] -= 1
    elif dgm == "A2":
        y1[m] = 0
    else:
        s = m & (y0 < J); y1[s] += 1
    return y0, y1 + z


def quota(q, N):
    raw = q * N; base = np.floor(raw).astype(int)
    base[np.argsort(-(raw - base))[:N - base.sum()]] += 1
    return base


R1 = 500
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 41
with C.Run(__file__, data=[C.LISTS], seed=SEED, root=C.RESULTS) as run:
    rng = np.random.default_rng(SEED)
    rows = []
    for key in ["KCG97_1", "AMJ14_1", "RIS16", "GLYNN13"]:
        n0, n1, J = C.engine_counts(key); q0 = n0 / n0.sum()
        for N in (200, 500, 1000):
            N0 = N // 2; N1 = N - N0
            for dgm in ("A1", "A2", "A3"):
                for e in (0.03, 0.06, 0.10):
                    y0, Y1 = population(q0, N, dgm, e, rng)
                    ctrl = assignments(rng, R1, N, N0)
                    c0, c1 = cum_counts(y0[None], Y1[None], ctrl, J)
                    ex, zb = exact_and_z(c0, c1, N0, N1, J)
                    a0 = np.diff(np.concatenate([np.zeros((R1, 1), int), c0], 1), axis=1)
                    a1 = np.diff(np.concatenate([np.zeros((R1, 1), int), c1], 1), axis=1)
                    ps = np.array([I.ict_test(a0[r], a1[r]) for r in range(R1)])
                    ic = np.nan_to_num(ps, nan=1.0) <= ALPHA
                    rows.append(dict(key=key, N=N, dgm=dgm, e=e, exact_bonf=float(ex.mean()), z_bonf=float(zb.mean()),
                                     ict=float(ic.mean()), ict_nan=int(np.isnan(ps).sum())))
                    print(rows[-1], flush=True)
    mp = {m: float(np.mean([r[m] for r in rows])) for m in ("exact_bonf", "z_bonf", "ict")}
    se = {m: float(np.sqrt(np.sum([r[m] * (1 - r[m]) / R1 for r in rows])) / len(rows)) for m in mp}
    c1 = dict(n_alternatives=len(rows), R=R1, mean_power=mp, mcse_assignment_only=se,
              gap_ict_minus_exact=mp["ict"] - mp["exact_bonf"], exactness_part=mp["z_bonf"] - mp["exact_bonf"])
    # C2
    c2 = {}
    for coord in ("engine", "raw"):
        if coord == "engine":
            n0, n1, J = C.engine_counts("RIS16")
        else:
            r = C.D.load("RIS16", "raw"); n0, J = np.asarray(r["n0"]), r["J"]
        q0 = n0 / n0.sum(); N, N0 = 1319, 676; N1 = N - N0
        for popkind in ("quota", "random"):
            cnt = quota(q0, N) if popkind == "quota" else np.bincount(rng.choice(J + 1, N, p=q0), minlength=J + 1)
            y0 = np.repeat(np.arange(J + 1), cnt); Y1 = y0 + (y0 >= 1)
            R2 = 20000; rej = 0
            for b in range(0, R2, 2000):
                ctrl = assignments(rng, 2000, N, N0)
                c0, c1_ = cum_counts(y0[None], Y1[None], ctrl, J)
                ex, _ = exact_and_z(c0, c1_, N0, N1, J)
                rej += ex.sum()
            rate = rej / R2
            c2[f"{coord}_{popkind}"] = dict(rate=float(rate), mcse=float(np.sqrt(rate * (1 - rate) / R2)), R=R2,
                                           y0_counts=cnt.tolist())
            print("C2", coord, popkind, c2[f"{coord}_{popkind}"], flush=True)
    run.save("c1_c2.json", dict(c1=c1, c1_rows=rows, c2=c2))
    print(json.dumps(c1, indent=1))
