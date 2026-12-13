# run: python3 ei_checks.py   (from this folder; engine at ../../../../../bounds, or set SGG_ROOT)  -- printed on 2026-12-13: see ei_checks.out
"""Independent re-checks for the econometric imports EI1 and EI4 (round 1, group r1b), 2026-12-13.
Only design-effect-alone or liars-alone quantities are printed here; joint (eps, delta) numbers are in
ei_holdout_checks.py, which is kept out of the repo until the blind test is scored.

EI1  Under Blair-Imai (no design effect, no liars, no false confessions), r(y) = P(z=1 | y0=y) = (F0(y)-F1(y))/q0(y)
     is point identified (engine coordinates). MIV-down (r nonincreasing) is J adjacent moment inequalities.
     (a) Bonferroni one-sided delta-method test of MIV-down on 31 lists (all pairs, and interior pairs only);
     (b) size of that test, and its rejection rate when the trait is independent of the control count but a
         share p of treated and control respondents give the top count (top-biased error, Blair, Chou and Imai 2019);
     (c) MIV-up narrowing of the design-effect-only bound (no liars, eps = max(0.05, eps_min)).
EI4  Mississippi: least design effect that reaches the official share with no liars (eps*(0)); transport of
     eps*(0) to the other 30 lists with no liars.
"""
import json, os, sys
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("SGG_ROOT") or os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "bounds"))
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ROOT, "bounds", "data", "lists.json")))["lists"]}
rng = np.random.default_rng(20261213)


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


def r_of(q0, q1):
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:-1]
    return (F0 - F1) / q0


def miv_down_test(q0, q1, n0, n1, interior=False, alpha=0.05):
    """Bonferroni over adjacent pairs of one-sided z tests of r(y+1) - r(y) <= 0. Returns (reject, min p, ys)."""
    J = len(q0) - 1
    pairs = [(y, y + 1) for y in range(J)]
    if interior:
        pairs = [(a, b) for a, b in pairs if a != 0 and b != J]
    if not pairs:
        return False, 1.0
    theta = np.concatenate([q0, q1])
    V = np.zeros((len(theta), len(theta)))
    V[:J + 1, :J + 1] = (np.diag(q0) - np.outer(q0, q0)) / n0
    V[J + 1:, J + 1:] = (np.diag(q1) - np.outer(q1, q1)) / n1
    ps = []
    for a, b in pairs:
        f = lambda t: (lambda r: r[b] - r[a])(r_of(t[:J + 1], t[J + 1:]))
        g = np.zeros(len(theta)); h = 1e-6
        for i in range(len(theta)):
            tp, tm = theta.copy(), theta.copy(); tp[i] += h; tm[i] -= h
            g[i] = (f(tp) - f(tm)) / (2 * h)
        se = np.sqrt(max(g @ V @ g, 1e-300))
        ps.append(1 - norm.cdf(f(theta) / se))
    pmin = min(ps)
    return pmin < alpha / len(pairs), pmin


keys31 = [k for k in LISTS if k != "RIS16_yes"]
print("== EI1 (a): MIV-down under Blair-Imai, Bonferroni delta-method, adjacent pairs (engine coordinates)")
rej_all, rej_int, outside = [], [], []
for k in keys31:
    d = data(k); n0, n1 = sum(LISTS[k]["n0"]), sum(LISTS[k]["n1"])
    ra, pa = miv_down_test(d.q0, d.q1, n0, n1)
    ri, pi_ = miv_down_test(d.q0, d.q1, n0, n1, interior=True)
    r = r_of(d.q0, d.q1)
    if ra: rej_all.append(k)
    if ri: rej_int.append(k)
    if (r < -1e-9).any() or (r > 1 + 1e-9).any(): outside.append(k)
    print(f"  {k:12s} r(y)={np.round(r, 3).tolist()}  all-pairs p_min={pa:.4f}{' REJ' if ra else ''}  "
          f"interior p_min={pi_:.4f}{' REJ' if ri else ''}")
print(f"  MIV-down rejected (all pairs) on {len(rej_all)}: {rej_all}")
print(f"  MIV-down rejected (interior pairs only) on {len(rej_int)}: {rej_int}")
print(f"  lists with some identified r(y) outside [0,1]: {len(outside)}")

print("== EI1 (b): size and top-biased-error artefact (J=4, y0~Bin(4,.45), pi=.3, z independent of y0, n=1000/arm)")
J, n = 4, 1000
from math import comb
q0 = np.array([comb(J, k) * .45**k * .55**(J - k) for k in range(J + 1)]); pi = 0.3


def sim_rate(p_top, reps=400, uniform=False):
    q1 = np.zeros(J + 2); q1[:-1] += (1 - pi) * q0; q1[1:] += pi * q0
    c0, c1 = (1 - p_top) * q0.copy(), (1 - p_top) * q1.copy()
    if uniform:
        c0 += p_top / (J + 1); c1 += p_top / (J + 2)
    else:
        c0[J] += p_top; c1[J + 1] += p_top
    hits = 0
    for _ in range(reps):
        b0 = rng.multinomial(n, c0) / n; b1 = rng.multinomial(n, c1) / n
        if (b0 == 0).any():
            continue
        hits += miv_down_test(b0, b1, n, n)[0]
    return hits / reps


for p_top in (0.0, 0.03, 0.06):
    print(f"  top-biased share {p_top:.2f}: MIV-down rejection rate {sim_rate(p_top):.3f}")
for p_u in (0.06, 0.10):
    print(f"  uniform error share {p_u:.2f}: MIV-down rejection rate {sim_rate(p_u, uniform=True):.3f}")


class MIV(L.Assumption):
    def __init__(self, direction):
        self.direction = direction

    def apply(self, m):
        q0 = m.data.q0
        ys = [y for y in range(m.J + 1) if q0[y] > 0]
        for a, b in zip(ys[:-1], ys[1:]):
            ra = ((m.y0 == a) & (m.z == 1)) / q0[a]
            rb = ((m.y0 == b) & (m.z == 1)) / q0[b]
            m.add_le(ra - rb if self.direction == "up" else rb - ra, 0.0)


print("== EI1 (c): MIV-up narrowing of the no-liar bound, eps = max(0.05, eps_min), no false confessions")
red = {}
for k in keys31:
    d = data(k)
    e = max(0.05, L.min_design_effect(d, [L.NoFalseConfessions()]) + 1e-6)
    A = [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(e)]
    p, u = L.bounds(d, A), L.bounds(d, A + [MIV("up")])
    if p.feasible and u.feasible:
        red[k] = 1 - (u.upper - u.lower) / (p.upper - p.lower)
v = np.array(list(red.values()))
print(f"  n={len(v)} mean reduction {v.mean():.3f} median {np.median(v):.3f} max {v.max():.3f} "
      f"({max(red, key=red.get)}); MIV-up infeasible on {len(keys31) - len(v)} lists")
ex = [x for k, x in red.items() if k not in ("Coppock17", "FGMR16_1", "GKN15")]
print(f"  without Coppock17, FGMR16_1, GKN15 (MIV-up rejected there): mean {np.mean(ex):.3f} median {np.median(ex):.3f}")

print("== EI4: Mississippi eps*(delta=0) and transport with no liars")
d = data("RIS16")
e_no = L.min_share(d, [L.NoFalseConfessions(), L.NoLiars(), L.PrevalenceAtLeast(0.653), L.PrevalenceAtMost(0.653)],
                   lambda m: m.moved)
d_yes = data("RIS16_yes")
e_yes = L.min_share(d_yes, [L.NoFalseConfessions(), L.NoLiars(), L.PrevalenceAtLeast(0.347), L.PrevalenceAtMost(0.347)],
                    lambda m: m.moved)
e_yes_liars = L.min_share(d_yes, [L.NoFalseConfessions(), L.PrevalenceAtLeast(0.347), L.PrevalenceAtMost(0.347)],
                          lambda m: m.moved)
print(f"  RIS16 NO coding: DiM {d.dim:.4f}, eps_min {L.min_design_effect(d):.4f}, eps*(0) {e_no:.4f}")
print(f"  RIS16 YES coding: DiM {d_yes.dim:.4f}, eps*(no liars) {e_yes:.4f}, eps*(liars unrestricted) {e_yes_liars:.4f}")
cnt = {"at": [0, 0, 0], "cal": [0, 0, 0]}; lost = []
for k in keys31:
    if k.startswith("RIS16"):
        continue
    dk = data(k)
    e0 = L.min_design_effect(dk, [L.NoFalseConfessions()]) + 1e-9
    b0 = L.bounds(dk, [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(e0)])
    b1 = L.bounds(dk, [L.NoFalseConfessions(), L.NoLiars(), L.DesignEffectTV(max(e_no, e0))])
    for tag, b in (("at", b0), ("cal", b1)):
        cnt[tag][0] += b.lower > 1e-6; cnt[tag][1] += b.lower > 0.1; cnt[tag][2] += b.upper >= 0.5
    if b0.lower > 0.1 and b1.lower <= 0.1:
        lost.append(k)
print(f"  30 lists, no liars: lower>0 {cnt['at'][0]} -> {cnt['cal'][0]}; lower>0.1 {cnt['at'][1]} -> {cnt['cal'][1]} "
      f"(lost {lost}); upper>=0.5 {cnt['at'][2]} -> {cnt['cal'][2]}")
