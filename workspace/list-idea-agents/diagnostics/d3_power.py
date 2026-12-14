"""D3: how much of a design effect can any test see, and how powerful are eps_min-type tests vs an ict.test-like test?

Fact used (checked against the LP on 930 bootstrap draws in _check_closed.py, and asserted again below):
    eps_min = max_y (F1(y) - F0(y))_+  +  max_{y>=1} (F0(y-1) - F1(y))_+
the sum of two one-sided Kolmogorov-Smirnov dominance gaps (F computed in the engine's sensitive-aligned coding).

Part A (population, no noise): for structured design effects of true size eps_true (share of respondents whose
  control answer moves), the detectable part eps_min(population) and the bias of the difference in means.
Part B (power/size, n per arm): T_bonf = Bonferroni min-z over the 2J Blair-Imai inequalities (approximates
  ict.test, which uses Bonferroni across the two inequality sets); T_eps = eps_min statistic with a generalized
  moment selection (GMS, kappa = sqrt(log n)) bootstrap critical value. Both at 5%.
Part C (field level): under 'no design effect anywhere', how many of the 31 lists would show eps_min > 0, and how
  often would the violated cell be the floor cell pi(0,1) (excess treated zeros)? Observed: 14 lists, 13 at pi(0,1).
"""
import json, sys
import numpy as np
from scipy.stats import norm
from common import L, LISTS, SUMMARY, KEYS31, data

REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
BOOT = 199
rng = np.random.default_rng(99)


def cells(q0, q1):
    J = np.shape(q0)[-1] - 1
    F0, F1 = np.cumsum(q0, -1), np.cumsum(q1, -1)[..., :-1]
    a = F0[..., :J] - F1[..., :J]                    # pi(y,1), y=0..J-1   (y=J is q1[J+1] >= 0)
    b = F1[..., 1:] - F0[..., :J]                    # pi(y,0), y=1..J     (y=0 is q1[0] >= 0)
    return a, b


def eps_min_cf(q0, q1):
    a, b = cells(q0, q1)
    return np.maximum(0, -a.min(-1)) + np.maximum(0, -b.min(-1))


def pop(q0, kind, e, pi=0.3, J=None):
    """joint P(y0, y1, z) for the DGP; trait independent of y0. Returns q0, q1, eps_true, DiM bias."""
    J = len(q0) - 1
    P = np.zeros((J + 1, J + 1, 2))
    for y in range(J + 1):
        P[y, y, 1] = pi * q0[y]; P[y, y, 0] = (1 - pi) * q0[y]

    def move(mask_fn, target_fn, share):
        # move a total share 'share' of respondents, proportionally among eligible (y0, z) cells
        elig = [(y, z) for y in range(J + 1) for z in (0, 1) if mask_fn(y, z) and target_fn(y) != y]
        tot = sum(P[y, y, z] for y, z in elig)
        f = min(1.0, share / tot) if tot > 0 else 0
        for y, z in elig:
            m = f * P[y, y, z]; P[y, y, z] -= m; P[y, target_fn(y), z] += m
    if kind == "floor_seek":
        move(lambda y, z: y >= 1, lambda y: 0, e)
    elif kind == "ceiling_holder_defl":
        move(lambda y, z: y == J and z == 1, lambda y: J - 1, e)
    elif kind == "uniform_defl1":
        move(lambda y, z: y >= 1, lambda y: y - 1, e)
    elif kind == "holder_defl1":
        move(lambda y, z: y >= 1 and z == 1, lambda y: y - 1, e)
    elif kind == "nonholder_infl1":
        move(lambda y, z: y < J and z == 0, lambda y: y + 1, e)
    elif kind == "redraw":
        Q = P.copy(); P[:] = 0
        for y in range(J + 1):
            for z in (0, 1):
                s = Q[y, y, z]
                P[y, y, z] += (1 - e) * s
                for y1 in range(J + 1):
                    P[y, y1, z] += e * s * q0[y1]
    elif kind == "boundary_null":           # holders never at y0 = 0: pi(0,1) = 0 binds
        P[:] = 0
        w = q0.copy(); w[0] = 0; w = w / w.sum()
        piy = pi * w                        # P(y0=y, z=1)
        for y in range(J + 1):
            P[y, y, 1] = min(piy[y], q0[y]); P[y, y, 0] = q0[y] - P[y, y, 1]
    q0p = P.sum((1, 2))
    q1 = np.zeros(J + 2)
    for y0 in range(J + 1):
        for y1 in range(J + 1):
            q1[y1] += P[y0, y1, 0]; q1[y1 + 1] += P[y0, y1, 1]
    eps_true = sum(P[y0, y1, z] for y0 in range(J + 1) for y1 in range(J + 1) for z in (0, 1) if y0 != y1)
    bias = sum(P[y0, y1, z] * (y1 - y0) for y0 in range(J + 1) for y1 in range(J + 1) for z in (0, 1))
    return q0p, q1, eps_true, bias


def tests(q0, q1, n, reps):
    J = len(q0) - 1
    s0 = rng.multinomial(n, q0, size=reps) / n
    s1 = rng.multinomial(n, q1, size=reps) / n
    a, b = cells(s0, s1)
    F0, F1 = np.cumsum(s0, 1), np.cumsum(s1, 1)[:, :-1]
    va = F0[:, :J] * (1 - F0[:, :J]) / n + F1[:, :J] * (1 - F1[:, :J]) / n
    vb = F1[:, 1:] * (1 - F1[:, 1:]) / n + F0[:, :J] * (1 - F0[:, :J]) / n
    sa, sb = np.sqrt(np.maximum(va, 1e-12)), np.sqrt(np.maximum(vb, 1e-12))
    zmin = np.minimum((a / sa).min(1), (b / sb).min(1))
    rej_bonf = zmin < -norm.ppf(1 - 0.05 / (2 * J))
    eps = np.maximum(0, -a.min(1)) + np.maximum(0, -b.min(1))
    kappa = np.sqrt(np.log(n))
    rej_eps = np.zeros(reps, bool)
    for r in range(reps):
        if eps[r] <= 0:
            continue
        nbA, nbB = a[r] / sa[r] <= kappa, b[r] / sb[r] <= kappa
        b0 = rng.multinomial(n, s0[r], size=BOOT) / n; b1 = rng.multinomial(n, s1[r], size=BOOT) / n
        ab, bb = cells(b0, b1)
        da, db = ab - a[r], bb - b[r]
        ta = np.maximum(0, -np.where(nbA, da, np.inf).min(1)) if nbA.any() else 0
        tb = np.maximum(0, -np.where(nbB, db, np.inf).min(1)) if nbB.any() else 0
        cv = np.quantile(ta + tb, 0.95)
        rej_eps[r] = eps[r] > cv
    return float(rej_bonf.mean()), float(rej_eps.mean())


# sanity: closed form equals LP on the real lists
for k in KEYS31:
    d = data(k)
    assert abs(eps_min_cf(d.q0, d.q1) - L.min_design_effect(d)) < 1e-7, k

out = {"A": [], "B": [], "C": {}}
designs = {"J4_GKMON12": data("GKMON12").q0, "J3_KCG97": data("KCG97_1").q0}
KINDS = ["floor_seek", "ceiling_holder_defl", "uniform_defl1", "holder_defl1", "nonholder_infl1", "redraw"]
print("Part A: population detectability (pi = 0.3, trait independent of control count)")
print(f"{'design':12s} {'kind':20s} {'e':>5s} {'eps_true':>8s} {'eps_min':>8s} {'ratio':>6s} {'DiMbias':>8s}")
for dn, q0 in designs.items():
    for kind in KINDS:
        for e in (0.02, 0.05, 0.10):
            q0p, q1, et, bias = pop(q0, kind, e)
            em = float(eps_min_cf(q0p, q1))
            out["A"].append(dict(design=dn, kind=kind, e=e, eps_true=et, eps_min=em, ratio=em / et if et else None, bias=bias))
            print(f"{dn:12s} {kind:20s} {e:5.2f} {et:8.4f} {em:8.4f} {em/et if et else 0:6.3f} {bias:8.4f}")

print("\nPart B: rejection rates at 5%% (reps=%d, GMS bootstrap %d)" % (REPS, BOOT))
print(f"{'design':12s} {'kind':20s} {'e':>5s} {'n/arm':>6s} {'T_bonf':>7s} {'T_eps':>7s}")
for dn, q0 in designs.items():
    for kind, es in [("none", [0.0]), ("boundary_null", [0.0]), ("floor_seek", [0.02, 0.05]),
                     ("ceiling_holder_defl", [0.02, 0.05]), ("uniform_defl1", [0.05, 0.10]),
                     ("holder_defl1", [0.05, 0.10]), ("redraw", [0.10])]:
        for e in es:
            for n in (500, 1000, 2000):
                q0p, q1, et, bias = pop(q0, "redraw" if kind == "none" else kind, e)
                pb, pe = tests(q0p, q1, n, REPS)
                out["B"].append(dict(design=dn, kind=kind, e=e, n=n, eps_true=et, eps_min=float(eps_min_cf(q0p, q1)),
                                     bias=bias, T_bonf=pb, T_eps=pe))
                print(f"{dn:12s} {kind:20s} {e:5.2f} {n:6d} {pb:7.3f} {pe:7.3f}")

print("\nPart C: field-level null (no design effect anywhere; trait independent of control count, pi = DiM clipped)")
expected_pos, expected_floor, P = 0.0, 0.0, {}
R = 4000
for k in KEYS31:
    d = data(k); J = d.J
    pi = float(np.clip(d.dim, 0.02, 0.98))
    q1 = np.zeros(J + 2); q1[:-1] += (1 - pi) * d.q0; q1[1:] += pi * d.q0
    n0, n1 = int(np.sum(LISTS[k]["n0"])), int(np.sum(LISTS[k]["n1"]))
    s0 = rng.multinomial(n0, d.q0, size=R) / n0; s1 = rng.multinomial(n1, q1, size=R) / n1
    a, b = cells(s0, s1)
    pos = (a.min(1) < -1e-12) | (b.min(1) < -1e-12)
    floor = a[:, 0] < -1e-12
    P[k] = (float(pos.mean()), float(floor.mean()))
    expected_pos += pos.mean(); expected_floor += floor.mean()
# Poisson-binomial tail P(count >= 14)
probs = np.array([P[k][0] for k in KEYS31])
dist = np.zeros(len(probs) + 1); dist[0] = 1
for p in probs:
    dist[1:] = dist[1:] * (1 - p) + dist[:-1] * p; dist[0] *= (1 - p)
obs_pos = sum(L.min_design_effect(data(k)) > 1e-9 for k in KEYS31)
obs_floor = sum(L.blair_imai_shares(data(k))[(0, 1)] < -1e-12 for k in KEYS31)
pf = np.array([P[k][1] for k in KEYS31]); distf = np.zeros(len(pf) + 1); distf[0] = 1
for p in pf:
    distf[1:] = distf[1:] * (1 - p) + distf[:-1] * p; distf[0] *= (1 - p)
out["C"] = {"per_list": P, "expected_pos": float(expected_pos), "observed_pos": int(obs_pos),
            "p_tail_pos": float(dist[obs_pos:].sum()), "expected_floor": float(expected_floor),
            "observed_floor": int(obs_floor), "p_tail_floor": float(distf[obs_floor:].sum())}
print(json.dumps({k: v for k, v in out["C"].items() if k != "per_list"}, indent=1))
for k in KEYS31:
    print(f"  {k:12s} P(eps_min>0) {P[k][0]:.3f}  P(floor cell<0) {P[k][1]:.3f}")
json.dump(out, open("d3_results.json", "w"), indent=1)
