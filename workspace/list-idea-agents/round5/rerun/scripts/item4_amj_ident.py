"""Item 4 (r3 on c4-2 H2): identification in AMJ's one-draw, two-block-order design.
Group 1: lists 1 and 4 treated, 2 and 3 control; group 2 the opposite. Block order 1 = lists (1,2,3,4), order 2 =
(3,4,1,2) under reading R1 (numbered order within block); R2 (reverse within block) also reported.
c4's parameters (13): p1, p2, p3 (p4 = 0, impossible item) and the additive one-directional spillovers sigma_jk of
list j's treatment on list k's control count for every j asked before k in some order (10 under R1).
Moment sets (own code, exact rational row reduction via sympy-free fractions):
 M_dim : the 8 within-order differences in means (c4's set)
 M_lvl : the 16 arm-by-order means, plus one nuisance baseline mu_k per list (order randomized, baseline mean the
         same in both orders: c4's written model c_k = c_k0 + sum_j z_j sigma_jk with c_k0 not indexed by order)
 M_lvl_pos : as M_lvl plus a free position shift eta_k per list for the order in which it is not first in its
         block-order (a pure order effect on control counts that does not depend on arms)
A parameter is identified iff its unit vector is in the row space of the moment matrix (exact rank test)."""
import json, itertools
from fractions import Fraction
from common import Run, RESULTS, upsert

Z = {1: {1: 1, 2: 0, 3: 0, 4: 1}, 2: {1: 0, 2: 1, 3: 1, 4: 0}}

def rank(rows):
    M = [[Fraction(x) for x in r] for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def build(seq, kind):
    spill = sorted({(j, k) for o in seq for k in range(1, 5) for j in seq[o][:seq[o].index(k)]})
    target = ["p1", "p2", "p3"] + [f"s{j}{k}" for j, k in spill]
    nuis = [] if kind == "dim" else [f"mu{k}" for k in range(1, 5)] + ([f"eta{k}" for k in range(1, 5)] if kind == "lvl_pos" else [])
    unk = target + nuis; ix = {u: i for i, u in enumerate(unk)}
    def mean_row(k, o, g):
        r = [0] * len(unk)
        if kind != "dim":
            r[ix[f"mu{k}"]] = 1
        if kind == "lvl_pos":
            # list k is 'not first' in the order where its block comes second
            first_block = seq[o][:2]
            if k not in first_block: r[ix[f"eta{k}"]] = 1
        if k <= 3 and Z[g][k]: r[ix[f"p{k}"]] = 1
        for j in seq[o][:seq[o].index(k)]:
            if Z[g][j]: r[ix[f"s{j}{k}"]] += 1
        return r
    rows = []
    for k in range(1, 5):
        for o in (1, 2):
            gt = 1 if Z[1][k] else 2; gc = 3 - gt
            if kind == "dim":
                a, b = mean_row(k, o, gt), mean_row(k, o, gc); rows.append([x - y for x, y in zip(a, b)])
            else:
                rows.append(mean_row(k, o, 1)); rows.append(mean_row(k, o, 2))
    base = rank(rows); ident = []
    for u in target:
        e = [0] * len(unk); e[ix[u]] = 1
        if rank(rows + [e]) == base: ident.append(u)
    return dict(n_moments=len(rows), n_target=len(target), n_nuisance=len(nuis), rank=base,
                identified=ident, n_identified=len(ident), not_identified=[u for u in target if u not in ident])

if __name__ == "__main__":
    with Run(__file__, root=RESULTS) as run:
        out = {}
        for name, seq in (("R1", {1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}), ("R2", {1: [2, 1, 4, 3], 2: [4, 3, 2, 1]})):
            out[name] = {k: build(seq, k) for k in ("dim", "lvl", "lvl_pos")}
        run.save("item4.json", out); print(json.dumps(out, indent=1)); print(run.stamp)
        r = out["R1"]
        upsert(dict(n=4, idea="c4-2 (H2)", claim="with all 16 arm-by-order means, 11 of 13 parameters are identified in AMJ's one-draw design (p1, p3, 9 spillovers), not 3 of 13 as c4 said from the 8 DiMs",
            refuter_value="11 of 13 (all means, R1); 3 of 13 from the DiMs",
            rerun_value=(f"R1: DiMs {r['dim']['n_identified']} of {r['dim']['n_target']} ({', '.join(r['dim']['identified'])}); all 16 means + 4 baselines {r['lvl']['n_identified']} of {r['lvl']['n_target']} "
                         f"(not identified: {', '.join(r['lvl']['not_identified'])}); with a free arm-independent position shift per list {r['lvl_pos']['n_identified']} of {r['lvl_pos']['n_target']}"),
            verdict="partly", note="", run=f"rerun/results/{run.stamp} (scripts/item4_amj_ident.py)"))
