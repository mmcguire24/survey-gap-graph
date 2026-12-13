# Run: python3 r1a_engine_checks.py   (numpy, scipy; engine at ../../../../../bounds or $LISTLP_DIR)
# Printed on 2026-12-13 (~20 s): PRIV1 MON tighter than Li on 4/17 (max 0.042, MPY14_2 0.552->0.511), refutation same with free liars 31/31;
# PRIV2 14 refuted, 13 down only; AMJ14_1 eps_min 0.0501 [0.038, 0.110]; PRIV4 rho RIS16 0.312, GLYNN13 0.486; PRIV5 Spearman -0.01/0.01;
# DES4 RIS16 eps for truth 0.623..0.683: 0.0511 0.0549 0.0590 0.0640 0.0690; DES5 BI point 0.2615, LiarCap .1 [0.247, 0.274];
# DES3 delta=0: J4 0.362 / 0.213 / 0.250, J3 0.287, J6 0.472, pool r -0.90; random-search frontier J3 < J4 < J5 at every budget.
"""Independent engine checks for round-1 design and privacy ideas, design effect alone or liars alone only
(nothing here relaxes a design effect and liars together).

PRIV1  closed form of the privacy-monotone liar upper bound (no design effect) vs Li (2019) from the engine; disclosure
       order; liars cannot cause or repair a Blair-Imai refutation (no design effect, liars free vs no liars).
PRIV2  Blair-Imai refutations and their direction from the closed-form identified shares; no-liar bounds at eps_min.
PRIV4  smallest forced-response share rho giving every likelihood ratio <= 3 (one- and two-sided), RIS16 and GLYNN13.
PRIV5  Spearman correlations across 31 lists between ceiling exposure f(J) / largest interior LR and eps_min.
DES4   Mississippi (RIS16, NO coding): smallest design-effect share consistent with an official NO share T, no liars,
       for T = 0.653 and +-0.015, +-0.03 (benchmark-truth sensitivity).
DES5   topic-driven deflation that leaves a placebo list unchanged: placebo arm = control arm, so kappa=0 calibration is
       the no-design-effect model; its value vs the truth.
DES3   design-effect-only (delta = 0) widths vs J and dispersion, the 70-subset pool, and a random-pmf search for the
       width-privacy frontier.
"""
import json, os, sys
from itertools import combinations, product
from math import comb
import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds"))
sys.path.insert(0, ENG)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENG, "data", "lists.json")))["lists"]}
MAIN = [k for k in LISTS if k != "RIS16_yes"]
data = lambda k: L.ListData(LISTS[k]["J"], LISTS[k]["n0"], LISTS[k]["n1"], LISTS[k]["affirmative"], k)
out = {}

# ------------------------------------------------------------------ PRIV1
p1 = []
for k in MAIN:
    d = data(k); J = d.J
    if not L.bounds(d, L.blair_imai()).feasible:
        continue
    F0, F1 = np.cumsum(d.q0), np.cumsum(d.q1)[:J + 1]
    T = F0 - F1
    rho = np.where(d.q0 > 0, T / np.where(d.q0 > 0, d.q0, 1), 0)
    lr = np.array([d.q0[y] / d.q0[y + 1] if d.q0[y + 1] > 0 else np.inf for y in range(J)] + [np.inf])
    order = sorted(range(J + 1), key=lambda y: (-lr[y], -y))     # most disclosing first (y = J has LR inf)
    pos = {y: i for i, y in enumerate(order)}
    U_mon = sum(T[y] / max(rho[yp] for yp in range(J + 1) if pos[yp] <= pos[y]) for y in range(J + 1) if T[y] > 1e-15)
    U_li_closed = sum(T[y] / max(rho[y], rho[J]) for y in range(J + 1) if T[y] > 1e-15)
    li, lam = L.li2019(d)
    p1.append(dict(key=k, order=order, ceiling_first=order[0] == J, by_count=order == list(range(J, -1, -1)),
                   U_mon=U_mon, U_li_closed=U_li_closed, U_li_engine=li.upper, lower=li.lower))
gain = np.array([r["U_li_engine"] - r["U_mon"] for r in p1])
out["priv1"] = dict(n=len(p1), rows=p1, n_tighter=int((gain > 1e-4).sum()), max_gain=float(gain.max()),
                    median_gain=float(np.median(gain)), max_li_closed_vs_engine=float(max(abs(r["U_li_closed"] - r["U_li_engine"]) for r in p1)),
                    all_ceiling_first=all(r["ceiling_first"] for r in p1), n_by_count=sum(r["by_count"] for r in p1))
same = [k for k in MAIN if L.bounds(data(k), L.blair_imai()).feasible ==
        L.bounds(data(k), [L.NoDesignEffect(), L.NoFalseConfessions()]).feasible]
out["priv1"]["refutation_same_with_free_liars"] = len(same)

# ------------------------------------------------------------------ PRIV2
p2 = []
for k in MAIN:
    d = data(k)
    if L.bounds(d, L.blair_imai()).feasible:
        continue
    sh = L.blair_imai_shares(d)
    down = any(sh[(y, 1)] < -1e-12 for y in range(d.J + 1))
    up = any(sh[(y, 0)] < -1e-12 for y in range(d.J + 1))
    e0 = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    b = L.bounds(d, [L.NoLiars(), L.NoFalseConfessions(), L.DesignEffectTV(e0 + 1e-7)])
    p2.append(dict(key=k, down=down, up=up, eps_min=e0, bounds_at_eps_min=[b.lower, b.upper]))
out["priv2"] = dict(n_refuted=len(p2), n_down=sum(r["down"] for r in p2), n_up=sum(r["up"] for r in p2),
                    n_down_only=sum(r["down"] and not r["up"] for r in p2), rows=p2)

# ------------------------------------------------------------------ PRIV4
def lr_hybrid(f, rho, two_sided):
    J = len(f) - 1; g = np.full(J + 2, 1 / (J + 2))
    h = (1 - rho) * np.r_[0, f] + rho * g; n = (1 - rho) * np.r_[f, 0] + rho * g
    r = h / n
    return max(r.max(), (n / h).max()) if two_sided else r.max()


def rho_needed(f, E, two_sided):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if lr_hybrid(f, mid, two_sided) <= E else (mid, hi)
    return hi


p4 = {}
for k in ("RIS16", "GLYNN13"):
    f = data(k).q0
    p4[k] = dict(one_sided=rho_needed(f, 3, False), two_sided=rho_needed(f, 3, True))
out["priv4"] = p4

# ------------------------------------------------------------------ PRIV5
rows = []
for k in MAIN:
    d = data(k); f = d.q0; J = d.J
    lr = [f[y - 1] / f[y] if f[y] > 0 else np.inf for y in range(1, J + 1)]
    rows.append(dict(key=k, fJ=float(f[J]), max_int_lr=float(min(max(lr), 1e6)), eps_min=L.min_design_effect(d)))
fj = [r["fJ"] for r in rows]; ml = [r["max_int_lr"] for r in rows]; em = [r["eps_min"] for r in rows]
out["priv5"] = dict(rows=rows, rho_fJ_epsmin=spearmanr(fj, em), rho_lr_epsmin=spearmanr(ml, em))
out["priv5"] = {k: (list(map(float, v)) if k.startswith("rho") else v) for k, v in out["priv5"].items()}

# ------------------------------------------------------------------ DES4 (Mississippi, no liars)
ms = data("RIS16")
base = [L.NoLiars(), L.NoFalseConfessions()]
p_d4 = {"eps_min": L.min_design_effect(ms, base)}
for T in (0.623, 0.638, 0.653, 0.668, 0.683):
    p_d4[f"eps_for_truth_{T}"] = L.min_design_effect(ms, base + [L.PrevalenceAtLeast(T)])
out["des4"] = p_d4

# ------------------------------------------------------------------ DES5 (placebo under topic deflation)
J, P, PI, DFL = 4, (0.2, 0.4, 0.6, 0.8), 0.3, 0.04
q0 = np.zeros(J + 1)
for bits in product((0, 1), repeat=J):
    q0[sum(bits)] += np.prod([p if b else 1 - p for p, b in zip(P, bits)])
q1c = q0.copy(); mv = DFL * q0[1:]; q1c[1:] -= mv; q1c[:-1] += mv     # deflated control count on the sensitive list


def treat(qc, pi, liar=0.0):
    t = np.zeros(J + 2); t[:-1] += (1 - pi + pi * liar) * qc; t[1:] += pi * (1 - liar) * qc
    return t


qL = q0.copy()                                     # placebo list: no topic, no deflation -> same as control
d_noliar = L.ListData(J, q0, treat(q1c, PI))
d_liar = L.ListData(J, q0, treat(q1c, PI, 0.05))
out["des5"] = dict(placebo_equals_control=bool(np.allclose(qL, q0)), q0=q0.tolist(),
                   q1_noliar=treat(q1c, PI).tolist(), q1_liar05=treat(q1c, PI, 0.05).tolist(),
                   bi_noliar=[L.bounds(d_noliar, L.blair_imai()).lower, L.bounds(d_noliar, L.blair_imai()).upper],
                   liarcap01_liar05=[L.bounds(d_liar, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarCap(0.1)]).lower,
                                     L.bounds(d_liar, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarCap(0.1)]).upper],
                   eps_min_noliar=L.min_design_effect(d_noliar), truth=PI)

# ------------------------------------------------------------------ DES3 (delta = 0)
EPS = 0.05


def binom(J):
    return np.array([comb(J, k) * 0.5 ** J for k in range(J + 1)])


def family(J, t):
    b = binom(J)
    if t <= 0:
        mid = np.zeros(J + 1)
        if J % 2 == 0: mid[J // 2] = 1
        else: mid[J // 2] = mid[J // 2 + 1] = 0.5
        return (1 + t) * b - t * mid
    ext = np.zeros(J + 1); ext[0] = ext[J] = 0.5
    return (1 - t) * b + t * ext


def treated(q, pi=PI):
    t = np.zeros(len(q) + 1); t[:-1] += (1 - pi) * q; t[1:] += pi * q
    return t


def mi(q, pi=PI):
    t = treated(q, pi); I = 0.0
    for y in range(len(t)):
        for z, pz in ((0, 1 - pi), (1, pi)):
            pyz = pz * (q[y - z] if 0 <= y - z < len(q) else 0.0)
            if pyz > 0: I += pyz * np.log2(pyz / (pz * t[y]))
    return I


def width0(q):
    r = L.bounds(L.ListData(len(q) - 1, q, treated(q)), [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(EPS)])
    return r.upper - r.lower


fam = {f"J{J}_t{t:+.1f}": dict(width=width0(family(J, t)), mi=mi(family(J, t)))
       for J in (3, 4, 5, 6) for t in (-0.8, -0.4, 0.0, 0.4, 0.8)}
rng = np.random.default_rng(7); n = 200000
X = np.zeros((n, 8), int)
u = rng.random(n); X[:, 0] = u < 0.45; X[:, 1] = (u >= 0.45) & (u < 0.85)
v = rng.random(n); X[:, 2] = v < 0.5; X[:, 3] = v >= 0.5
fl = rng.random(n) < 0.5
for k in (4, 5, 6): X[:, k] = rng.random(n) < np.where(fl, 0.85, 0.15)
X[:, 7] = rng.random(n) < 0.3
pool = []
for sub in combinations(range(8), 4):
    q = np.bincount(X[:, list(sub)].sum(1), minlength=5) / n
    pool.append((width0(q), mi(q)))
pw, pm = np.array(pool).T
# random-pmf search: smallest width at an MI budget, per J (counterexample attempt to 'shortest feasible list wins')
rs = np.random.default_rng(11); search = {}
for J in (3, 4, 5):
    pts = []
    for _ in range(1500):
        q = rs.dirichlet(np.full(J + 1, rs.choice([0.3, 1.0, 3.0])))
        pts.append((width0(q), mi(q)))
    for t in np.linspace(-0.95, 0.95, 39):
        q = family(J, t); pts.append((width0(q), mi(q)))
    search[J] = pts
frontier = {b: {J: min([w for w, m in search[J] if m <= b], default=None) for J in search} for b in (0.15, 0.20, 0.25, 0.30)}
out["des3"] = dict(family=fam, pool_corr=float(np.corrcoef(pw, pm)[0, 1]), pool_best_width=float(pw.min()),
                   pool_best_mi=float(pm[pw.argmin()]), frontier_random_search=frontier)

json.dump(out, open(os.path.join(HERE, "r1a_engine_checks_results.json"), "w"), indent=1, default=float)

# ------------------------------------------------------------------ summary
P1 = out["priv1"]
print(f"PRIV1: {P1['n']} lists fit no design effect; MON tighter than Li on {P1['n_tighter']} (max {P1['max_gain']:.3f}, "
      f"median {P1['median_gain']:.3f}); Li closed form vs engine max diff {P1['max_li_closed_vs_engine']:.1e}; ceiling first on "
      f"all: {P1['all_ceiling_first']}; order = by count on {P1['n_by_count']}; refutation unchanged with free liars on "
      f"{P1['refutation_same_with_free_liars']}/31")
for r in P1["rows"]:
    if r["U_li_engine"] - r["U_mon"] > 1e-4:
        print(f"   {r['key']}: Li {r['U_li_engine']:.3f} -> MON {r['U_mon']:.3f}")
P2 = out["priv2"]
print(f"PRIV2: {P2['n_refuted']} lists refute Blair-Imai; down {P2['n_down']}, up {P2['n_up']}, down only {P2['n_down_only']}")
for r in P2["rows"]:
    if r["key"] in ("AMJ14_1", "RIS16"):
        print(f"   {r['key']} eps_min {r['eps_min']:.4f} no-liar bounds at eps_min [{r['bounds_at_eps_min'][0]:.3f}, {r['bounds_at_eps_min'][1]:.3f}]")
print("PRIV4: rho for LR<=3:", {k: {a: round(b, 3) for a, b in v.items()} for k, v in p4.items()})
print(f"PRIV5: Spearman f(J) vs eps_min {out['priv5']['rho_fJ_epsmin']}, max interior LR vs eps_min {out['priv5']['rho_lr_epsmin']}")
print("DES4 Mississippi (no liars):", {k: round(v, 4) for k, v in p_d4.items()})
D5 = out["des5"]
print(f"DES5: placebo = control {D5['placebo_equals_control']}; no liars, kappa=0 -> BI point {D5['bi_noliar'][0]:.4f} "
      f"(truth 0.30, eps_min {D5['eps_min_noliar']:.4f}); 5% liars, LiarCap 0.1: [{D5['liarcap01_liar05'][0]:.3f}, {D5['liarcap01_liar05'][1]:.3f}]")
D3 = out["des3"]
print("DES3 (delta=0): J=4 t=0 {:.3f}, t=-0.8 {:.3f}, t=+0.8 {:.3f}; J=3 {:.3f} vs J=6 {:.3f}".format(
    fam["J4_t+0.0"]["width"], fam["J4_t-0.8"]["width"], fam["J4_t+0.8"]["width"], fam["J3_t+0.0"]["width"], fam["J6_t+0.0"]["width"]))
print(f"   pool corr(width, MI) {D3['pool_corr']:.2f}; best width {D3['pool_best_width']:.3f} at MI {D3['pool_best_mi']:.3f}")
print("   random-pmf frontier (min width at MI <= budget):", {b: {J: (None if w is None else round(w, 3)) for J, w in r.items()} for b, r in frontier.items()})
