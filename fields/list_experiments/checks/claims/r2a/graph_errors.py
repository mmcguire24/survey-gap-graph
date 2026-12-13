# Run: python3 graph_errors.py   (engine at ../../../../../bounds, or set LISTLP_DIR). 2026-12-13 printed: E1 "0 disagreements on 32 lists", L4 table BI min share -0.0022, eps_min 0.0022, no DE infeasible with or without liars; E2 logit(E[Y0|X]/J) = -0.689 0.174 1.110, 2nd difference 0.075; E3 RIS16 TV(0.05) [0.3939, 0.6184] vs mean(0.05) [0.3684, 0.4684]; E4 RIS16 NoLiars+TV(0.05) [0.3939, 0.6184], profile-as-written no liars (=no DE) refuted; liar-free DGP has P(R(t)!=Y(0)+Z) = 0.0469; E5 BI fits, Y0-indep-Z with ceiling/floor liars infeasible for every pi (implied pi -1.23 vs -0.50), R9 set (indep + no liars + down-by-one DE) infeasible on the pi grid.
"""Counterexamples for five errors in fields/list_experiments/profile.json and records (round-2 list, re-checked on
the 52-record graph). Population values, no sampling noise. Every check uses a single relaxation (design effect alone
or liars alone); nothing here relaxes both together."""
import json, math, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds")))
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(os.path.dirname(L.__file__), "data", "lists.json")))["lists"]}
EXTRA = {d["key"]: d for d in json.load(open(os.path.join(HERE, "data", "validation_counts.json")))["lists"]}
dat = lambda d: L.ListData(d["J"], d["n0"], d["n1"], d.get("affirmative", True), d["key"])
NDE, NL, NFC = L.NoDesignEffect(), L.NoLiars(), L.NoFalseConfessions()
expit = lambda x: 1 / (1 + math.exp(-x))
binom = lambda J, p: np.array([math.comb(J, y) * p ** y * (1 - p) ** (J - y) for y in range(J + 1)])

# ---- E1: the design-effect test and the ceiling/floor check cannot reject no liars
dis = 0
for x in LISTS.values():
    d = dat(x)
    a, b = L.bounds(d, [NDE]).feasible, L.bounds(d, L.blair_imai()).feasible
    dis += a != b
print(f"E1 feasibility(no DE) vs feasibility(no DE, no liars, no FC): {dis} disagreements on {len(LISTS)} lists")
l4 = dat(EXTRA["LBI13_L4_record"])
sh = L.blair_imai_shares(l4)
print("E1 le-W2946312248 L4 table: DiM %.4f, BI min share %.4f, eps_min %.4f, feasible under no DE alone: %s, "
      "under no DE with ceiling/floor liars: %s" % (
          l4.dim, min(sh.values()), L.min_design_effect(l4, [NL, NFC]), L.bounds(l4, [NDE]).feasible,
          L.bounds(l4, [NDE, L.LiarsOnlyAt([0, l4.J]), NFC]).feasible))

# ---- E2: beta-binomial control model given (X, Z) does not imply a binomial-logit mean given X
J, X = 4, [0, 1, 2]
psi0, psi1 = -1.0, 1.5
m = []
for x in X:
    p = expit(-2 + 2 * x)                       # P(Z=1 | X=x)
    m.append(((1 - p) * expit(psi0) + p * expit(psi1)))   # E[Y0 | X] / J under Y0 | X, Z ~ BB(J, expit(psi_Z), rho)
lg = [math.log(v / (1 - v)) for v in m]
print("E2 E[Y0|X]/J =", np.round(m, 4), "logit =", np.round(lg, 3), "second difference = %.4f (0 needed)" % (lg[2] - 2 * lg[1] + lg[0]))

# ---- E3: a share (TV) bound and a mean bound at the same delta give non-nested identified sets
for key in ("RIS16", "KCG97_1", "HM09"):
    d = dat(LISTS[key])
    for dl in (0.05, 0.1):
        tv = L.bounds(d, [L.DesignEffectTV(dl), NL, NFC]); mn = L.bounds(d, [L.DesignEffectMean(dl), NL, NFC])
        f = lambda r: "refuted" if not r.feasible else "[%.4f, %.4f]" % (r.lower, r.upper)
        print(f"E3 {key} delta {dl}: TV {f(tv)}  mean {f(mn)}")

# ---- E4: liar levels written relative to Y(0) restrict the design effect
d = dat(LISTS["RIS16"])
eng = L.bounds(d, [NL, L.DesignEffectTV(0.05), NFC])
prof = L.bounds(d, [NDE, NL, NFC])     # profile LA.no_liars as written, R(t) = Y(0) + Z, leaves no room for movers
print("E4 RIS16 engine no liars (relative to y1) + TV 0.05: [%.4f, %.4f]; profile-as-written no liars + any design effect: %s"
      % (eng.lower, eng.upper, "refuted" if not prof.feasible else "feasible"))
# a liar-free population with a 5% one-item deflation among everyone: profile's bounded_liars quantity
q = binom(4, 0.5); pi, e = 0.3, 0.05
mass_off = sum(q[y] * e for y in range(1, 5))   # movers: y1 = y0 - 1 (y0 >= 1), report y1 + z != y0 + z
print("E4 liar-free DGP, 5%% deflation: P(R(t) != Y(0) + Z) = %.4f, liars = 0" % mass_off)

# ---- E5: 'control count independent of trait' is an extra assumption (R7, R9 of le-W2092564267; R2 of le-W7241984361)
J, pi = 4, 0.3
c0 = (1 - pi) * binom(J, 0.3); c1 = pi * binom(J, 0.7)          # Y0 | Z differs: Imai (2011) ML control model
q0 = c0 + c1
q1 = np.zeros(J + 2); q1[:J + 1] += c0; q1[1:] += c1                # no design effect, no liars
dd = L.ListData(J, q0, q1, True, "E5")
print("E5 constructed table: BI (no DE, no liars, no FC, no independence) feasible:", L.bounds(dd, L.blair_imai()).feasible,
      "DiM %.4f" % dd.dim)
# R7: no DE, liars only at ceiling/floor, Y0 independent of Z. Cells 2..J-1 are untouched by such liars:
imp = [(q1[y] - q0[y]) / (q0[y - 1] - q0[y]) for y in range(2, J)]
print("E5 implied pi from cells 2..J-1 under independence:", np.round(imp, 4), "(must be equal)")


def indep_feasible(J, q0, q1, p, allow_ceil_floor_liars=False, down_one=False):
    """Types (y0, y1, z, w) as in listlp with P(y0, z) fixed to q0(y0) * (p if z else 1 - p)."""
    T = [(a, b, z, w) for a in range(J + 1) for b in range(J + 1) for z in (0, 1) for w in (0, 1)]
    ok = []
    for (a, b, z, w) in T:
        good = w == 0 or (allow_ceil_floor_liars and z == 1 and b in (0, J))
        good &= (b == a) or (down_one and b == a - 1)
        ok.append(good)
    A, rhs = [], []
    for a in range(J + 1):
        for z in (0, 1):
            A.append([1.0 if (t[0] == a and t[2] == z) else 0.0 for t in T]); rhs.append(q0[a] * (p if z else 1 - p))
    for y in range(J + 2):
        A.append([1.0 if t[1] + (t[2] ^ t[3]) == y else 0.0 for t in T]); rhs.append(q1[y])
    r = linprog(np.zeros(len(T)), A_eq=np.array(A), b_eq=rhs, bounds=[(0, None) if g else (0, 0) for g in ok], method="highs")
    return r.status == 0


grid = np.linspace(0, 1, 2001)
print("E5 R7 set (no DE, ceiling/floor liars, Y0 indep Z) feasible for some pi on a 0.0005 grid:",
      any(indep_feasible(J, q0, q1, p, allow_ceil_floor_liars=True) for p in grid))
print("E5 R9 set (no liars, design effect down by at most one item, Y0 indep Z) feasible for some pi:",
      any(indep_feasible(J, q0, q1, p, down_one=True) for p in grid))
print("E5 R9 set without independence (engine: no liars, no FC, deflation only) feasible:",
      L.bounds(dd, [NL, NFC, L.DesignEffectSign("down")]).feasible)
