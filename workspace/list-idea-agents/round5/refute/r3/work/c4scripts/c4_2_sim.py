"""c4-2 simulation (ADEMP in ../ademp_plan.md): K = 4 lists with AMJ-like prevalences, J = 4, n = 3000, block order
1234 / 3412 at random. Spillover: earlier list's treatment shifts a later list's CONTROL count (additive, heterogeneous,
one-directional). No liars, no false confessions, no within-list design effect. Assignment designs: one shared draw
(AMJ: lists 1,4 in one arm, 2,3 in the other), correlated draws (pairwise rho = 0.25), independent draws."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C
from runstamp import Run

P = np.array([0.05, 0.10, 0.20, 0.0]); J = 4; N = 3000
ORDERS = {1: [0, 1, 2, 3], 2: [2, 3, 0, 1]}
SIGN = np.array([1, -1, -1, 1])           # AMJ: z_k = z if SIGN_k = 1 else 1 - z
# mean additive spillover of list j's treatment on list k's control count (row j, column k); heterogeneous in sample
SIG = np.array([[0, -0.08, 0.06, 0.05], [0.04, 0, -0.07, 0.06], [0.05, 0.06, 0, -0.10], [0.03, -0.04, 0.05, 0]])


def assign(n, rng, design):
    if design == "one_draw":
        z = rng.integers(0, 2, n)
        return np.stack([z if s == 1 else 1 - z for s in SIGN], 1)
    if design == "independent":
        return rng.integers(0, 2, (n, 4))
    if design == "rho_0.25":   # each list copies the shared draw (AMJ signs) w.p. 0.5, else its own draw: pairwise rho = 0.25
        z = rng.integers(0, 2, n); out = []
        for s in SIGN:
            own = rng.integers(0, 2, n); use = rng.random(n) < 0.5
            zz = np.where(use, z if s == 1 else 1 - z, own); out.append(zz)
        return np.stack(out, 1)


def rho_matrix(design):
    base = {"one_draw": 1.0, "independent": 0.0, "rho_0.25": 0.25}[design]
    R = np.outer(SIGN, SIGN) * base
    np.fill_diagonal(R, 0)
    return R


def simulate(n, rng, design, spill=True):
    s = (rng.random((n, 4)) < P).astype(int)
    c = 1 + rng.binomial(2, 0.4, (n, 4))   # control counts 1..3 so +-1 spillover moves never hit the 0 / J+1 bounds
    z = assign(n, rng, design)
    o = rng.integers(1, 3, n)
    y = c + z * s
    if spill:
        for k in range(4):
            for j in range(4):
                if j == k:
                    continue
                pos = {1: ORDERS[1].index, 2: ORDERS[2].index}
                before = np.where(o == 1, ORDERS[1].index(j) < ORDERS[1].index(k), ORDERS[2].index(j) < ORDERS[2].index(k))
                # heterogeneous: a share |SIG|/0.5 of respondents move by sign(SIG) * 0.5 ... realised as +-1 moves
                mv = rng.random(n) < abs(SIG[j, k])
                y[:, k] = y[:, k] + (before & (z[:, j] == 1) & mv) * int(np.sign(SIG[j, k]))
    return y, z, o, s


def predicted_bias(design, k, order):
    R = rho_matrix(design); seq = ORDERS[order]
    return sum(R[j, k] * SIG[j, k] for j in seq[:seq.index(k)])


def main():
    reps = 2000
    with Run(__file__, data=C.HELPERS, seed=99, root=C.RESULTS) as run:
        rng = np.random.default_rng(99)
        out = {}
        for design in ("one_draw", "rho_0.25", "independent"):
            for spill in (True, False):
                est = {(k, o): [] for k in range(4) for o in (1, 2)}; pooled = {k: [] for k in range(4)}
                rej = {k: 0 for k in range(4)}
                for _ in range(reps):
                    y, z, o, s = simulate(N, rng, design, spill)
                    for k in range(4):
                        e, se = C.dim(y[:, k], z[:, k]); pooled[k].append(e)
                        es = []
                        for oo in (1, 2):
                            g = o == oo
                            e2, s2 = C.dim(y[g, k], z[g, k]); est[(k, oo)].append(e2); es.append((e2, s2))
                        dz = (es[0][0] - es[1][0]) / math.hypot(es[0][1], es[1][1])
                        rej[k] += math.erfc(abs(dz) / math.sqrt(2)) < 0.05
                res = {}
                for k in range(4):
                    for oo in (1, 2):
                        e = np.array(est[(k, oo)])
                        res[f"list{k+1}/order{oo}"] = dict(bias=float(e.mean() - P[k]), mcse=float(e.std(ddof=1) / math.sqrt(reps)),
                                                           predicted=float(predicted_bias(design, k, oo)) if spill else 0.0,
                                                           emp_se=float(e.std(ddof=1)))
                    e = np.array(pooled[k])
                    res[f"list{k+1}/pooled"] = dict(bias=float(e.mean() - P[k]), emp_se=float(e.std(ddof=1)),
                                                    predicted=float(np.mean([predicted_bias(design, k, oo) for oo in (1, 2)])) if spill else 0.0)
                    res[f"list{k+1}/order_contrast_rejection"] = rej[k] / reps
                out[f"{design}/{'spill' if spill else 'null'}"] = res
                print(design, spill, {k: (round(v["bias"], 4), round(v.get("predicted", 0), 4)) for k, v in res.items() if "order1" in k or "pooled" in k},
                      {k: v for k, v in res.items() if "rejection" in k})
        # variance: first-position estimator (one draw, list first in half the sample) vs independent-draw pooled DiM
        vr = {}
        for k, first_order in ((0, 1), (2, 2)):
            a = out["one_draw/null"][f"list{k+1}/order{first_order}"]["emp_se"]; b = out["independent/null"][f"list{k+1}/pooled"]["emp_se"]
            vr[f"list{k+1}"] = dict(se_first_position_one_draw=a, se_pooled_independent=b, variance_ratio=(a / b) ** 2)
        out["variance_ratio"] = vr
        print(vr)
        run.save("c4_2_sim.json", dict(reps=reps, n=N, P=P.tolist(), SIG=SIG.tolist(), results=out))
        print("stamp", run.stamp)


if __name__ == "__main__":
    main()
