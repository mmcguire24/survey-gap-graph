# Run: python3 partition_lp.py. 2026-12-13 printed (z-split NZ control law, p1=0.06): FC 5% DGP: DE-only and liars-only infeasible, FC 0.050; DE up 5% among z=0: DE-only eps 0.0282 and FC-only 0.0469 both fit, DE-only infeasible once DE is independent of z; liars 30%: only liars fit (0.300); DE down 30% among z=1: DE eps 0.0108 and liars 0.2965 both fit; DE up 5% everyone: with DE independent of z, eps 0.030 and no false confessions needed.
"""Individual-level truth (partition validation): observed P(y | control, z) and P(y | treated, z).
What can z-split count tables say about which assumption failed? Population analysis on simulated DGPs.
Types and assumptions as in listlp; extra equalities fix the z-split margins. Optional restriction
'DE independent of z': P(y0, y1, z=1) = p1 * P(y0, y1)."""
import sys, os, numpy as np
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds")))
import listlp as L

def zsplit_model(J, c0, c1, assumptions, de_indep=False):
    """c0[k][y] = P(control count y, z=k); c1[k][y] = P(treated count y, z=k) (each arm's shares sum to 1)."""
    d = L.ListData(J=J, n0=np.sum(c0, 0), n1=np.sum(c1, 0))
    m = L.build(d, assumptions)
    for k in (0, 1):
        for y in range(J + 1):
            m.add_eq(((m.y0 == y) & (m.z == k)).astype(float), c0[k][y])
        for y in range(J + 2):
            m.add_eq(((m.obs1 == y) & (m.z == k)).astype(float), c1[k][y])
    if de_indep:
        p1 = float(np.sum(c0[1]))
        for a in range(J + 1):
            for b in range(J + 1):
                cell = ((m.y0 == a) & (m.y1 == b)).astype(float)
                m.add_eq(cell * (m.z == 1) - p1 * cell, 0.0)
    return m

def minimise(J, c0, c1, assumptions, vec, de_indep=False):
    m = zsplit_model(J, c0, c1, assumptions, de_indep)
    v, _ = m.solve(vec(m))
    return v

def simulate(J, q0, p1, fc=0.0, de_up0=0.0, de_up1=0.0, liar=0.0, de_dn1=0.0, de_dn0=0.0):
    """Population z-split tables from a DGP: y0 ~ q0 independent of z; per-z design effects (shift up/down by one,
    clipped), liars among z=1, false confessions among z=0, all independent of y0."""
    c0 = np.zeros((2, J + 1)); c1 = np.zeros((2, J + 2))
    for k, pk in ((0, 1 - p1), (1, p1)):
        for y in range(J + 1):
            mass = pk * q0[y]
            c0[k, y] += mass
            up = de_up0 if k == 0 else de_up1; dn = de_dn0 if k == 0 else de_dn1
            for y1, w in ((min(y + 1, J), up), (max(y - 1, 0), dn), (y, 1 - up - dn)):
                if k == 1:
                    c1[k, y1 + 1] += mass * w * (1 - liar); c1[k, y1] += mass * w * liar
                else:
                    c1[k, y1 + 1] += mass * w * fc; c1[k, y1] += mass * w * (1 - fc)
    return c0, c1

if __name__ == "__main__":
    J = 4
    q0 = np.array([20, 101, 460, 1030, 105], float); q0 /= q0.sum()   # NZ control distribution (KV Table C.4)
    p1 = 0.06
    dgps = {"FC 5% among z=0": dict(fc=0.05), "DE up 5% among z=0": dict(de_up0=0.05),
            "liars 30% of z=1": dict(liar=0.30), "DE down 30% among z=1": dict(de_dn1=0.30),
            "DE up 5% everyone": dict(de_up0=0.05, de_up1=0.05)}
    nfc, nl, nde = L.NoFalseConfessions(), L.NoLiars(), L.NoDesignEffect()
    print("min violation needed by each pure story, from z-split tables (population); -- = story infeasible")
    print(f"{'DGP':24s} {'eps(DE only)':>13s} {'gamma(FC only)':>15s} {'liar P(z=1,w=1)/p1':>19s} | with DE independent of z: eps gamma")
    for name, kw in dgps.items():
        c0, c1 = simulate(J, q0, p1, **kw)
        e = minimise(J, c0, c1, [nl, nfc], lambda m: m.moved)
        g = minimise(J, c0, c1, [nde, nl], lambda m: m.confessor)
        l = minimise(J, c0, c1, [nde, nfc], lambda m: m.liar)
        e2 = minimise(J, c0, c1, [nl, nfc], lambda m: m.moved, True)
        g2 = minimise(J, c0, c1, [nl], lambda m: m.confessor, True)
        f = lambda v, s=1.0: "   --  " if v is None else f"{v/s:7.4f}"
        print(f"{name:24s} {f(e):>13s} {f(g, 1-p1):>15s} {f(l, p1):>19s} | {f(e2)} {f(g2, 1-p1)}")
