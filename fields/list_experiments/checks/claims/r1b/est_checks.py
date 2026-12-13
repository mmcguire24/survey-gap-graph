# run: python3 est_checks.py   (from this folder; engine at ../../../../../bounds, or set SGG_ROOT)  -- printed on 2026-12-13: see est_checks.out
"""Independent re-checks for the estimand ideas EST1-EST4 (round 1, group r1b), 2026-12-13.

EST1  contrasts between two lists that share a control arm: (a) the differenced separate bounds at eps 0.05 with no
      liars and no false confessions; (b) the sign breakdown in eps of the differenced separate bounds; (c) the
      closed form kappa* = Delta/J (no liars, no false confessions); (d) gluing: a joint two-arm LP that couples the
      two items only through y0 gives exactly the differenced bounds.
EST2  kappa_m* = |DiM_0 - DiM_1| and the ratio DiM_0/DiM_1 under a common liar rate and zero mean design effect.
EST3  quick refuter check (closed form plus a population LP-free calculation): admitter-calibrated sensitivity bias
      when some admitters hide the item on the list.
EST4  second-moment formula for P(both) with a both-items arm, and its error under a common design effect.
Population (plug-in) identification only.
"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("SGG_ROOT") or os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ROOT, "bounds", "data", "lists.json")))["lists"]}


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


PAIRS = [("KCG97_2", "KCG97_1"), ("MPY14_1", "MPY14_2"), ("AALL1", "AALL2")]
base = lambda e: [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(e)]

print("== EST1 (a,b,c): differenced separate bounds, no liars, no false confessions")
for a, b in PAIRS:
    A, B = data(a), data(b)
    assert np.allclose(A.q0, B.q0), "control arms differ"
    ra, rb = L.bounds(A, base(0.05)), L.bounds(B, base(0.05))
    lo, hi = ra.lower - rb.upper, ra.upper - rb.lower
    # sign breakdown: largest eps with lower > 0
    lo_e, hi_e = 0.0, 0.5
    for _ in range(40):
        m = (lo_e + hi_e) / 2
        x, y = L.bounds(A, base(m)), L.bounds(B, base(m))
        ok = x.feasible and y.feasible and x.lower - y.upper > 0
        lo_e, hi_e = (m, hi_e) if ok else (lo_e, m)
    delta = A.dim - B.dim
    print(f"  {a}-{b}: Delta={delta:.4f}  eps0.05 separate [{lo:.3f},{hi:.3f}]  sign breakdown eps={lo_e:.4f}  "
          f"kappa*=Delta/J={delta/A.J:.4f}")


def joint_contrast(A, B, eps):
    """Two-arm LP: types (y0, y1A, zA, y1B, zB), no liars, no false confessions, per-item TV eps.
    Returns min and max of piA - piB."""
    J = A.J
    T = list(itertools.product(range(J + 1), range(J + 1), (0, 1), range(J + 1), (0, 1)))
    T = np.array(T); y0, ya, za, yb, zb = T.T
    Aeq, beq = [], []
    for y in range(J + 1):
        Aeq.append((y0 == y).astype(float)); beq.append(A.q0[y])
    for y in range(J + 2):
        Aeq.append((ya + za == y).astype(float)); beq.append(A.q1[y])
        Aeq.append((yb + zb == y).astype(float)); beq.append(B.q1[y])
    Aub = [(ya != y0).astype(float), (yb != y0).astype(float)]; bub = [eps, eps]
    c = (za - zb).astype(float)
    r1 = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, method="highs")
    r2 = linprog(-c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, method="highs")
    return r1.fun, -r2.fun


print("== EST1 (d): gluing, joint LP vs differenced separate bounds")
for a, b in PAIRS:
    A, B = data(a), data(b)
    for e in (0.025, 0.05, 0.1):
        ra, rb = L.bounds(A, base(e)), L.bounds(B, base(e))
        if not (ra.feasible and rb.feasible):
            print(f"  {a}-{b} eps={e}: separate refuted"); continue
        jl, jh = joint_contrast(A, B, e)
        print(f"  {a}-{b} eps={e}: joint [{jl:.4f},{jh:.4f}] separate [{ra.lower-rb.upper:.4f},{ra.upper-rb.lower:.4f}]"
              f"  max gap {max(abs(jl-(ra.lower-rb.upper)), abs(jh-(ra.upper-rb.lower))):.1e}")

print("== EST2: kappa_m* = |DiM_0 - DiM_1| and DiM ratios for the six illustrative pairs")
for a, b in PAIRS + [("LPS16_1", "LPS16_2"), ("MGJ15_1", "MGJ15_2"), ("FGMR16_1", "FGMR16_2")]:
    A, B = data(a), data(b)
    shared = len(A.q0) == len(B.q0) and np.allclose(A.q0, B.q0)
    print(f"  {a}/{b}: DiM {A.dim:.4f} vs {B.dim:.4f}  |diff|={abs(A.dim-B.dim):.4f}  ratio={A.dim/B.dim:.3f}  "
          f"shared control arm={shared}")

print("== EST3 refuter check: admitters who hide the item on the list")
# Population: P(d=1)=0.2 admitters (all holders), pi=0.4, true S = 0.2, no design effect anywhere,
# a share r of admitters leave the item out of their list answer (contrary to the kill d=1&w=1 assumption),
# no liars among deniers. Admitter-calibrated point (kappa=delta=0): S_hat = P(d=0)[DiM(d=0) - (DiM(d=1)-1)].
pd1, pi = 0.2, 0.4
for r in (0.0, 0.05, 0.1, 0.2):
    dim_d1 = 1 - r                      # admitters' list contrast
    dim_d0 = (pi - pd1) / (1 - pd1)     # deniers: hidden holders count the item truthfully
    s_hat = (1 - pd1) * (dim_d0 - (dim_d1 - 1))
    s_accg = (1 - pd1) * dim_d0         # Aronow et al. combined estimator minus P(d=1)
    print(f"  admitter list-liar rate r={r:.2f}: true S=0.200, admitter-calibrated S_hat={s_hat:.3f} "
          f"(bias {s_hat-0.2:+.3f}), ACCG S={s_accg:.3f}")

print("== EST4: second-moment formula for P(both) (independent items, binomial controls)")
J, p, pa, pb, rho = 4, 0.5, 0.3, 0.4, 0.6
# joint of (zA, zB) with correlation rho
cov = rho * np.sqrt(pa * (1 - pa) * pb * (1 - pb)); p11 = pa * pb + cov
from math import comb
q0 = np.array([comb(J, k) * p**k * (1 - p)**(J - k) for k in range(J + 1)])
E0, E02 = q0 @ np.arange(J + 1), q0 @ np.arange(J + 1)**2


def m2(shift_probs, eps=0.0):
    # E[(y + s)^2] with y ~ q0 possibly deflated by one with prob eps (common design effect)
    tot = 0.0
    for y, w in enumerate(q0):
        for yy, ww in ((y, 1 - eps), (max(y - 1, 0), eps)):
            for s, ps in shift_probs:
                tot += w * ww * ps * (yy + s)**2
    return tot


pAB = [(0, 1 - pa - pb + p11), (1, pa + pb - 2 * p11), (2, p11)]
for eps in (0.0, 0.03):
    EA2 = m2([(0, 1 - pa), (1, pa)], eps); EB2 = m2([(0, 1 - pb), (1, pb)], eps); EAB2 = m2(pAB, eps)
    est = (EAB2 - EA2 - EB2 + E02) / 2
    E12 = m2([(0, 1.0)], eps)
    print(f"  common one-item deflation share {eps:.2f}: moment P(both)={est:.4f} truth={p11:.4f} "
          f"error={est-p11:+.4f}  (E[y0^2]-E[y1^2])/2={(E02-E12)/2:+.4f}")
