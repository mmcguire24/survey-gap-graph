"""Idea EI3: non-differential misreporting across covariate cells (the Hausman-Abrevaya-Scott-Morton / Kreider-Pepper
'error rates independent of covariates' restriction) applied to ceiling liars.

Model per cell x (randomisation identifies the cell margins): no false confessions, liars only at the ceiling
(y1 = J, analysis coordinates; Blair-Imai 2012 ceiling effect, the case Li 2019's lambda is built on), a global
design-effect budget eps. Ceiling liar rate in cell x: r(x) = P(w=1 | z=1, y1=J, x).
  differential (pooled-equivalent for the upper bound): r(x) free in each cell.
  non-differential: r(x) = r for all x, r unknown.  Linear for fixed r: liar_x(y1=J) = r * holders_x(y1=J).
The identified set of r is [0, r_max] with r_max <= min_x r_max(x) (each cell caps r), against r_max(pooled) for the
pooled data. The upper prevalence bound is the max over feasible r. Pooled = one cell.
Real data: race (KCG97_1), affirm (KCG97_2), mexico, mis with cells as in idea 2. Simulation: two cells whose
control counts differ, common true r.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import idea2_cells as I2
L = C.L
rng = np.random.default_rng(11)
RGRID = np.round(np.arange(0, 0.951, 0.025), 3)


def model(J, cells, key, eps, r=None, common=True):
    ds = [I2.to_data(J, *c, key) for c in cells]
    cl = C.CellLP(ds, I2.weights(cells), [L.NoFalseConfessions(), L.LiarsOnlyAt([J])])
    C.pop_tv(cl, eps)
    if r is not None:
        for k in range(cl.K):
            top = lambda m: ((m.liar > 0) & (m.y1 == m.J)).astype(float) - r * ((m.z == 1) & (m.y1 == m.J))
            cl.eq(cl.cell(k, top), 0.0)
    return cl


def scan(J, cells, key, eps):
    """Return r_max (largest feasible common r on the grid), and upper/lower bounds over feasible r."""
    feas, los, his = [], [], []
    for r in RGRID:
        b = model(J, cells, key, eps, r).bounds()
        if b:
            feas.append(r); los.append(b[0]); his.append(b[1])
    if not feas:
        return None
    return {"r_max": float(max(feas)), "lower": float(min(los)), "upper": float(max(his))}


def eps_needed(J, cells, key):
    ds = [I2.to_data(J, *c, key) for c in cells]
    cl = C.CellLP(ds, I2.weights(cells), [L.NoFalseConfessions(), L.NoLiars()])
    v, _ = cl.solve(cl.pop(lambda m: m.moved))
    return v


def analyse(J, cells, key, eps=None):
    pooled = [(sum(c[0] for c in cells), sum(c[1] for c in cells))]
    if eps is None:
        eps = max(0.05, eps_needed(J, cells, key) + 1e-6)
    out = {"eps": eps}
    out["pooled"] = scan(J, pooled, key, eps)
    out["cells_nondiff"] = scan(J, cells, key, eps)
    free = model(J, cells, key, eps).bounds()      # differential: liars at ceiling, rates free per cell
    out["cells_differential"] = {"lower": free[0], "upper": free[1]}
    out["r_max_by_cell"] = [scan(J, [c], key, eps)["r_max"] if scan(J, [c], key, eps) else None for c in cells]
    return out


def run_real(name, reps=40):
    key, J, cells = I2.cell_counts(name)
    res = analyse(J, cells, key)
    res["key"] = key
    # noise baseline: covariates irrelevant, cells drawn from the pooled distribution
    pooled = I2.pooled_data(J, cells, key)
    p0, p1 = I2.pooled_raw(pooled, key)
    rr, ur = [], []
    for _ in range(reps):
        bc = [(rng.multinomial(n0.sum(), p0), rng.multinomial(n1.sum(), p1)) for n0, n1 in cells]
        a = analyse(J, bc, key, max(res["eps"], eps_needed(J, bc, key) + 1e-6))
        if a["pooled"] and a["cells_nondiff"]:
            rr.append(a["cells_nondiff"]["r_max"] - a["pooled"]["r_max"])
            ur.append(a["cells_nondiff"]["upper"] - a["pooled"]["upper"])
    res["null_mean_drop_r_max"] = float(np.mean(rr)); res["null_mean_drop_upper"] = float(np.mean(ur))
    res["null_q05_drop_upper"] = float(np.quantile(ur, 0.05))
    return res


def simulate(n=4000, reps=60):
    """Two equal cells, J = 4, y0 ~ Bin(4, .5) in both. Cell A: pi = .1; cell B: pi = .5 (independent of y0).
    Ceiling liars only, common rate r = .3; no design effect. True pi = .3."""
    from math import comb
    J, r = 4, 0.3
    C.LISTS.setdefault("sim", {"affirmative": True})

    def cell(pi, p=0.5):
        q = np.array([comb(J, y) * p**y * (1 - p)**(J - y) for y in range(J + 1)])
        q1 = np.zeros(J + 2)
        for y in range(J + 1):
            h = pi * q[y]
            lie = r * h if y == J else 0.0
            q1[y] += q[y] - h + lie; q1[y + 1] += h - lie
        return q, q1
    cs = [cell(0.1), cell(0.5)]
    pop = analyse(J, [(a * 1e4, b * 1e4) for a, b in cs], "sim", eps=0.0)
    samp = []
    for _ in range(reps):
        bc = [(rng.multinomial(n // 4, a), rng.multinomial(n // 4, b)) for a, b in cs]
        e = max(0.02, eps_needed(J, bc, "sim") + 1e-6)
        a = analyse(J, bc, "sim", e)
        if a["pooled"] and a["cells_nondiff"]:
            samp.append([a["pooled"]["r_max"], a["cells_nondiff"]["r_max"], a["pooled"]["upper"], a["cells_nondiff"]["upper"],
                         a["cells_nondiff"]["r_max"] >= r - 1e-9])
    samp = np.array(samp, float)
    return {"pi_true": 0.3, "r_true": r, "population": pop,
            f"sample_mean_n{n}": {"r_max_pooled": samp[:, 0].mean(), "r_max_cells": samp[:, 1].mean(),
                                  "upper_pooled": samp[:, 2].mean(), "upper_cells": samp[:, 3].mean(),
                                  "share_true_r_inside_cells_set": samp[:, 4].mean()}}


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sim":
        print(json.dumps(simulate(), indent=1)); sys.exit()
    real = [run_real(nm) for nm in I2.SETS]
    sim = simulate()
    json.dump({"real": real, "simulation": sim}, open(os.path.join(C.ROOT, "results", "idea3_nondiff.json"), "w"), indent=1)
    for r in real:
        print(json.dumps(r))
    print(json.dumps(sim, indent=1))
