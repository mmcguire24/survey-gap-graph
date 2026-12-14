"""Numerical checks of the identification results in the 2x2 (factorial) list-experiment paper draft.

Checks (all population-level, no sampling):
  1. CDF inclusion-exclusion identity and the moment identity on random latent tables.
  2. The four "tetrad" perturbations: each is invisible in three cells, visible in the fourth, moves P11 by eps
     and leaves pi_A, pi_B unchanged. So any design that omits a cell does not point-identify P11 (full support).
  3. Shared-control design M (CC, TC, CT): sharp bounds = conditional Frechet bounds given (Y_A, Y_B),
     compared with an independent LP over latent types, on random tables and on a1's 675 DGPs.
  4. Cross-list spillover: product DiD = P11 + E[dY_A dY_B] on random potential-outcome tables; with one-way
     spillover (A -> B only) the DiD equals P11 and the layer P(Y_A=a, Z_A=1, Z_B=1) is still identified.

Run: python3 identification_checks.py  (numpy, scipy). Writes identification_checks_results.json next to it.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(20261213)
CELLS = {"CC": (0, 0), "TC": (1, 0), "CT": (0, 1), "TT": (1, 1)}
SIGN = {"CC": 1, "TC": -1, "CT": -1, "TT": 1}


def observe(P, cell):
    """P[yA, zA, yB, zB] -> table of (R_A, R_B) in cell."""
    tA, tB = CELLS[cell]
    JA, JB = P.shape[0] - 1, P.shape[2] - 1
    Q = np.zeros((JA + 2, JB + 2))
    for ya, za, yb, zb in itertools.product(range(JA + 1), (0, 1), range(JB + 1), (0, 1)):
        Q[ya + tA * za, yb + tB * zb] += P[ya, za, yb, zb]
    return Q


def closed_form_layers(obs):
    F = {c: np.cumsum(np.cumsum(obs[c], 0), 1) for c in obs}
    return (F["CC"] - F["TC"] - F["CT"] + F["TT"])[:-1, :-1]


def moment_p11(obs):
    tot = 0.0
    for c, Q in obs.items():
        a, b = np.arange(Q.shape[0]), np.arange(Q.shape[1])
        tot += SIGN[c] * float(a @ Q @ b)
    return tot


def rand_table(JA, JB, alpha=1.0):
    return RNG.dirichlet(np.full((JA + 1) * 2 * (JB + 1) * 2, alpha)).reshape(JA + 1, 2, JB + 1, 2)


# ---------------------------------------------------------------- 1
def check_identity(n=500):
    worst = 0.0
    for _ in range(n):
        JA, JB = RNG.integers(1, 6, size=2)
        P = rand_table(JA, JB, alpha=RNG.choice([0.2, 1.0, 5.0]))
        obs = {c: observe(P, c) for c in CELLS}
        worst = max(worst, np.abs(closed_form_layers(obs) - P[:, 1, :, 1]).max(),
                    abs(moment_p11(obs) - P[:, 1, :, 1].sum()))
        # centred moment: any constants k, m give the same contrast
        k, m = RNG.uniform(-3, 3, 2)
        tot = 0.0
        for c, Q in obs.items():
            a, b = np.arange(Q.shape[0]) - k, np.arange(Q.shape[1]) - m
            tot += SIGN[c] * float(a @ Q @ b)
        worst = max(worst, abs(tot - P[:, 1, :, 1].sum()))
    return dict(n=n, max_abs_error=float(worst))


# ---------------------------------------------------------------- 2
def tetrad(omit, a, b, JA, JB):
    """Signed perturbation (dict type -> +-1) invisible in every cell but `omit`."""
    d = {
        "TT": {(a, 1, b, 1): 1, (a, 0, b, 0): 1, (a, 1, b, 0): -1, (a, 0, b, 1): -1},
        "TC": {(a, 1, b, 1): 1, (a, 0, b + 1, 0): 1, (a, 1, b + 1, 0): -1, (a, 0, b, 1): -1},
        "CT": {(a, 1, b, 1): 1, (a + 1, 0, b, 0): 1, (a, 1, b, 0): -1, (a + 1, 0, b, 1): -1},
        "CC": {(a, 1, b, 1): 1, (a + 1, 0, b + 1, 0): 1, (a, 1, b + 1, 0): -1, (a + 1, 0, b, 1): -1},
    }[omit]
    D = np.zeros((JA + 1, 2, JB + 1, 2))
    for k, v in d.items():
        D[k] += v
    return D


def check_tetrads():
    JA, JB = 3, 3
    out = {}
    for omit in CELLS:
        ok = True
        for a, b in itertools.product(range(JA), range(JB)):
            D = tetrad(omit, a, b, JA, JB)
            for c in CELLS:
                vis = np.abs(observe(D, c)).max() > 0
                ok &= (vis == (c == omit))
            ok &= D[:, 1, :, 1].sum() == 1 and D[:, 1].sum() == 0 and D[:, :, :, 1].sum() == 0 and D.sum() == 0
        out[omit] = bool(ok)
    return out


# ---------------------------------------------------------------- 3
def lp_bounds(obs, cells, JA, JB):
    types = list(itertools.product(range(JA + 1), (0, 1), range(JB + 1), (0, 1)))
    T = np.array(types)
    Aeq, beq = [], []
    for c in cells:
        tA, tB = CELLS[c]
        ra, rb = T[:, 0] + tA * T[:, 1], T[:, 2] + tB * T[:, 3]
        for x in range(JA + 2):
            for y in range(JB + 2):
                Aeq.append(((ra == x) & (rb == y)).astype(float)); beq.append(obs[c][x, y])
    obj = ((T[:, 1] == 1) & (T[:, 3] == 1)).astype(float)
    kw = dict(A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, None)] * len(T), method="highs")
    lo, hi = linprog(obj, **kw), linprog(-obj, **kw)
    return float(lo.fun), float(-hi.fun)


def m_closed_form(obs):
    """Conditional Frechet bounds given (Y_A, Y_B) from cells CC, TC, CT."""
    F = {c: np.cumsum(np.cumsum(obs[c], 0), 1) for c in ("CC", "TC", "CT")}
    # n(a,b) = P(Y_A=a, Y_B=b): CC table restricted; r(a,b) = P(Y_A=a, Z_A=1, Y_B=b); c(a,b) similarly
    n = obs["CC"][:-1, :-1]
    rc = (F["CC"] - F["TC"])[:-1, :]          # P(Y_A=a, Z_A=1, Y_B<=b)
    r = np.diff(np.concatenate([np.zeros((rc.shape[0], 1)), rc], 1), axis=1)[:, :-1]
    cc = (F["CC"] - F["CT"])[:, :-1]          # P(Y_A<=a, Y_B=b, Z_B=1)
    c = np.diff(np.concatenate([np.zeros((1, cc.shape[1])), cc], 0), axis=0)[:-1, :]
    lo = np.maximum(0, r + c - n).sum()
    hi = np.minimum(r, c).sum()
    return float(lo), float(hi)


def check_M_random(n=200):
    worst = 0.0
    for _ in range(n):
        JA, JB = RNG.integers(1, 4, size=2)
        P = rand_table(JA, JB, alpha=RNG.choice([0.3, 1.0, 3.0]))
        obs = {c: observe(P, c) for c in CELLS}
        lp = lp_bounds(obs, ["CC", "TC", "CT"], JA, JB)
        cf = m_closed_form(obs)
        worst = max(worst, abs(lp[0] - cf[0]), abs(lp[1] - cf[1]))
    return dict(n=n, max_abs_diff_lp_vs_closed_form=float(worst))


def check_M_a1():
    """Closed form against a1's stored LP bounds on its 675 DGPs (rebuilt with a1's own code)."""
    a1dir = os.path.join(HERE, "..", "list-idea-agents", "round3", "a1")
    sys.path.insert(0, a1dir)
    try:
        import factorial_id as A  # noqa: E402
    except Exception as e:  # sandbox missing
        return dict(skipped=str(e))
    res = json.load(open(os.path.join(a1dir, "results", "20261213T175003155791Z-618b8203", "factorial_results.json")))
    cache, worst, n, widths = {}, 0.0, 0, []
    for row in res["rows"]:
        for k in (row["A"], row["B"]):
            if k not in cache:
                cache[k] = A.marginal(k)
        P = A.joint(cache[row["A"]], cache[row["B"]], row["r"])
        obs = {c: observe(P, c) for c in CELLS}
        cf = m_closed_form(obs)
        worst = max(worst, abs(cf[0] - row["M"][0]), abs(cf[1] - row["M"][1]))
        widths.append(cf[1] - cf[0]); n += 1
    return dict(n=n, max_abs_diff_vs_a1_lp=float(worst), median_width=float(np.median(widths)))


# ---------------------------------------------------------------- 4
def check_spillover(n=300):
    """Potential outcomes: Y_A(tB), Y_B(tA). Table over (yA0, yA1, zA, yB0, yB1, zB)."""
    worst_two, worst_one, worst_layer = 0.0, 0.0, 0.0
    for _ in range(n):
        JA, JB = RNG.integers(1, 4, size=2)
        shape = (JA + 1, JA + 1, 2, JB + 1, JB + 1, 2)
        P = RNG.dirichlet(np.full(int(np.prod(shape)), 0.5)).reshape(shape)
        for oneway in (False, True):
            Q = P.copy()
            if oneway:  # A asked first: Y_A cannot react to B's arm -> yA0 == yA1
                mask = np.zeros(shape, bool)
                for ya in range(JA + 1):
                    mask[ya, ya] = True
                Q = np.where(mask, Q, 0); Q /= Q.sum()
            obs = {c: np.zeros((JA + 2, JB + 2)) for c in CELLS}
            dd = 0.0
            for idx in itertools.product(*[range(s) for s in shape]):
                p = Q[idx]
                if p == 0:
                    continue
                ya0, ya1, za, yb0, yb1, zb = idx
                for c, (tA, tB) in CELLS.items():
                    ya = ya1 if tB else ya0
                    yb = yb1 if tA else yb0
                    obs[c][ya + tA * za, yb + tB * zb] += p
                dd += p * (ya1 - ya0) * (yb1 - yb0)
            p11 = Q[:, :, 1, :, :, 1].sum()
            err = abs(moment_p11(obs) - (p11 + dd))
            if oneway:
                worst_one = max(worst_one, err, abs(moment_p11(obs) - p11))
                # layer P(Y_A=a, Z_A=1, Z_B=1): CDF identity summed over b
                F = {c: np.cumsum(obs[c], 0) for c in CELLS}
                # P(R_A <= a, R_B = b) differences in b recover Z_B, sum over b
                G = {}
                for c in CELLS:
                    Fb = np.cumsum(F[c], 1)
                    G[c] = Fb
                lay = (G["CC"] - G["TC"] - G["CT"] + G["TT"])[:-1, :-1].sum(1)  # sum over b<=J_B
                true = np.array([Q[a, a, 1, :, :, 1].sum() for a in range(JA + 1)])
                worst_layer = max(worst_layer, np.abs(lay - true).max())
            else:
                worst_two = max(worst_two, err)
    return dict(n=n, two_way_identity_max_err=float(worst_two), one_way_p11_max_err=float(worst_one),
                one_way_layer_max_err=float(worst_layer))


if __name__ == "__main__":
    res = dict(identity=check_identity(), tetrads=check_tetrads(), M_random=check_M_random(),
               M_a1=check_M_a1(), spillover=check_spillover())
    json.dump(res, open(os.path.join(HERE, "identification_checks_results.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
