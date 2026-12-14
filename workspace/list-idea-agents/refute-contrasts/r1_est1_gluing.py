"""Refuter check of EST1 gluing. Joint 3-arm LP vs differenced single-list LPs under single-arm assumptions
(global liar cap, global false-confession cap, stratum caps, TV and mean design effects), on random DGPs and on the
three real pairs; then cross-arm assumptions (pooled liar cap, pooled FC cap) as counterexample attempts; then the
closed form kappa* = Delta/J. Imports ../estimands/mlp.py read-only."""
import sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estimands"))
from mlp import MModel, shares

def single_arm_rows(m, y0, y1, z, w, a):
    eps, eta, dl, gm, sc = a
    if eps is not None: m.le(y1 != y0, eps)
    if eta is not None:
        d = (y1 - y0).astype(float); m.le(d, eta); m.le(-d, eta)
    L = ((z == 1) & (w == 1)).astype(float); C = ((z == 0) & (w == 1)).astype(float)
    if sc == "global":
        m.le(L - dl * z); m.le(C - gm * (1 - z))
    else:
        for y in range(int(y1.max()) + 1):
            m.le((L - dl * z) * (y1 == y)); m.le((C - gm * (1 - z)) * (y1 == y))

def joint(J, q0, qA, qB, a, cross=None):
    R = range(J + 1)
    m = MModel(["y0", "yA", "yB", "zA", "wA", "zB", "wB"], [R, R, R, (0, 1)] * 1 + [(0, 1)] * 3)
    y0, yA, yB, zA, wA, zB, wB = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(yA + (zA ^ wA), qA); m.observe(yB + (zB ^ wB), qB)
    single_arm_rows(m, y0, yA, zA, wA, a); single_arm_rows(m, y0, yB, zB, wB, a)
    if cross == "pooled_liar":     # total liars across both items <= delta * total holders (one budget)
        dl = a[2]; m.le(((zA == 1) & (wA == 1)) + ((zB == 1) & (wB == 1)) - dl * (zA + zB))
    if cross == "pooled_fc":
        gm = a[3]; m.le(((zA == 0) & (wA == 1)) + ((zB == 0) & (wB == 1)) - gm * ((1 - zA) + (1 - zB)))
    if cross == "same_liars":      # a respondent who lies on one item lies on the other if they hold it
        m.kill((zA == 1) & (zB == 1) & (wA != wB))
    return m.range((zA - zB).astype(float))

def single(J, q0, q1, a):
    R = range(J + 1)
    m = MModel(["y0", "y1", "z", "w"], [R, R, (0, 1), (0, 1)])
    y0, y1, z, w = (m[k] for k in m.names)
    m.observe(y0, q0); m.observe(y1 + (z ^ w), q1)
    single_arm_rows(m, y0, y1, z, w, a)
    return m.range(z.astype(float))

def dgp(J, rng):
    N = 200_000
    p = rng.uniform(.2, .8, J); y0 = (rng.random((N, J)) < p).sum(1)
    zA = (rng.random(N) < rng.uniform(.1, .6)).astype(int); zB = (rng.random(N) < rng.uniform(.1, .6)).astype(int)
    mv = rng.random(N) < .04
    yA = np.clip(y0 - mv * zA, 0, J); yB = np.clip(y0 + mv * (1 - zB) * (rng.random(N) < .5), 0, J)
    wA = (zA == 1) & (rng.random(N) < .15); wB = ((zB == 1) & (rng.random(N) < .1)) | ((zB == 0) & (rng.random(N) < .02))
    bc = lambda v, k: np.bincount(v, minlength=k) / N
    return bc(y0, J + 1), bc(yA + (zA ^ wA), J + 2), bc(yB + (zB ^ wB), J + 2)

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    maxgap, n = 0.0, 0
    configs = [(0.05, None, .2, .03, "global"), (0.1, None, .1, 0.0, "global"), (None, 0.1, .25, .05, "global"),
               (0.05, 0.05, .2, .05, "stratum"), (0.08, None, 1.0, .1, "global")]
    cases = [("SIM%d" % i, *(lambda J: (J, *dgp(J, rng)))(int(rng.integers(3, 5)))) for i in range(6)]
    for a, b in [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]:
        J, q0, qA = shares(a); _, _, qB = shares(b); cases.append((a + "-" + b, J, q0, qA, qB))
    for name, J, q0, qA, qB in cases:
        for cfg in configs:
            jt = joint(J, q0, qA, qB, cfg); sA, sB = single(J, q0, qA, cfg), single(J, q0, qB, cfg)
            if jt is None or sA is None or sB is None:
                assert (jt is None) == (sA is None or sB is None), (name, cfg); continue
            g = max(abs(jt[0] - (sA[0] - sB[1])), abs(jt[1] - (sA[1] - sB[0]))); maxgap = max(maxgap, g); n += 1
    print(f"gluing: {n} feasible cells, max |joint - differenced| = {maxgap:.2e}")
    # cross-arm counterexample attempts
    for name, J, q0, qA, qB in cases[-3:] + cases[:2]:
        cfg = (0.05, None, .25, .05, "global")
        base = joint(J, q0, qA, qB, cfg)
        for cr in ("pooled_liar", "pooled_fc", "same_liars"):
            r = joint(J, q0, qA, qB, cfg, cross=cr)
            print(f"{name:18s} {cr:12s} separate {base} -> cross {r}")
    # kappa* closed form at delta = 0, no FC: bound = Delta +- J*kappa (when eps large enough)
    for a, b in [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]:
        J, q0, qA = shares(a); _, _, qB = shares(b)
        D = np.arange(J + 2) @ qA - np.arange(J + 2) @ qB
        print(f"{a}-{b}: Delta {D:.4f}, J {J}, Delta/J {D/J:.4f}")
