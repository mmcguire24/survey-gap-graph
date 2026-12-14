"""c4-2 on real data. (1) AMJ 2013 wave 2 (respondent file, pandas; list 1 counts also checked against listdata
AMJ14_2): one shared draw sets all four lists; block order 1 = lists 1,2 then 3,4; order 2 = lists 3,4 then 1,2.
Within a block the lists are taken in numbered order (reading R1; the reverse reading R2 is reported for list 4).
Under no liars, no false confessions, no within-list design effect and additive one-directional spillover onto control
counts, DiM_k(order) = p_k + sum over earlier lists j of rho_jk * sigma_jk, rho = +1 same arm, -1 opposite arm.
(2) AMJ randomized sensitive-item position (lists 3, 4): treated mean by position, permutation test.
(3) ACCG 2015: direct-question block before vs after the list block: effect on control-arm counts (sensitive item absent)
and on the DiM (read as an order-dependent design effect, holding no liars and no false confessions)."""
import json, math, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C
from runstamp import Run


def p2(z):
    return math.erfc(abs(z) / math.sqrt(2))


def amj_terms():
    """Symbolic decomposition (reading R1) and identification check by row space."""
    seq = {1: [1, 2, 3, 4], 2: [3, 4, 1, 2]}
    arm = {1: 1, 2: -1, 3: -1, 4: 1}            # group 1: lists 1 and 4 treated
    unknowns = ["p1", "p2", "p3"] + [f"s{j}{k}" for j in range(1, 5) for k in range(1, 5) if j != k]
    rows, labels = [], []
    for k in range(1, 5):
        for o in (1, 2):
            r = np.zeros(len(unknowns))
            if k <= 3:
                r[unknowns.index(f"p{k}")] = 1
            for j in seq[o][:seq[o].index(k)]:
                r[unknowns.index(f"s{j}{k}")] = arm[j] * arm[k]
            rows.append(r); labels.append(f"DiM{k}(o{o})")
    A = np.array(rows)
    ident = {}
    for u in unknowns[:3] + ["s34", "s31", "s41", "s13", "s23", "s14", "s24", "s12", "s32", "s42"]:
        e = np.zeros(len(unknowns)); e[unknowns.index(u)] = 1
        x, *_ = np.linalg.lstsq(A.T, e, rcond=None)
        ident[u] = bool(np.allclose(A.T @ x, e, atol=1e-9))
    terms = {lab: " + ".join(f"{int(v):+d}*{unknowns[i]}" for i, v in enumerate(r) if v != 0) for lab, r in zip(labels, rows)}
    return terms, ident


def perm_between(y, g, rng, R=5000):
    y = np.asarray(y, float); g = np.asarray(g)
    levels = np.unique(g)
    def stat(gg):
        return sum((gg == l).sum() * (y[gg == l].mean() - y.mean()) ** 2 for l in levels)
    obs = stat(g); cnt = 0
    for _ in range(R):
        cnt += stat(rng.permutation(g)) >= obs - 1e-12
    return obs, (cnt + 1) / (R + 1)


def main():
    with Run(__file__, data=[C.AMJ_FILE] + list(C.ACCG_FILES.values()) + C.HELPERS, seed=5, root=C.RESULTS) as run:
        rng = np.random.default_rng(5)
        out = {}
        d = C.load_amj()
        import listdata as D
        r = D.load("AMJ14_2", "raw")
        n0 = np.bincount(d[d.list1treat == 0].list1N.astype(int), minlength=5).tolist()
        n1 = np.bincount(d[d.list1treat == 1].list1N.astype(int), minlength=6).tolist()
        out["listdata_crosscheck_AMJ14_2_vs_list1"] = dict(match=(r["n0"] == n0 and r["n1"] == n1), listdata=[r["n0"], r["n1"]], ours=[n0, n1])
        print("AMJ list 1 vs listdata AMJ14_2:", out["listdata_crosscheck_AMJ14_2_vs_list1"]["match"])
        terms, ident = amj_terms()
        out["amj_decomposition_R1"] = terms; out["amj_identified_R1"] = ident
        print(terms); print(ident)
        res = {}
        for wlab, w in (("unweighted", None), ("weighted", "weight")):
            tab = {}
            for k in range(1, 5):
                for o in (1, 2):
                    g = d[d.order == o]
                    e, s = C.dim(g[f"list{k}N"], g[f"list{k}treat"], None if w is None else g[w])
                    tab[f"DiM{k}(o{o})"] = [e, s]
                e, s = C.dim(d[f"list{k}N"], d[f"list{k}treat"], None if w is None else d[w]); tab[f"DiM{k}(pooled)"] = [e, s]
            tests = {}
            # order contrasts (each identifies a difference of spillovers under R1)
            for k, (a, b), lab in ((1, (2, 1), "s41-s31"), (2, (2, 1), "s32-s42"), (3, (1, 2), "s23-s13"), (4, (1, 2), "s14-s24")):
                e = tab[f"DiM{k}(o{a})"][0] - tab[f"DiM{k}(o{b})"][0]; s = math.hypot(tab[f"DiM{k}(o{a})"][1], tab[f"DiM{k}(o{b})"][1])
                tests[f"list{k}: DiM(o{a})-DiM(o{b}) = {lab}"] = dict(est=e, se=s, p=p2(e / s))
            for o in (1, 2):
                e, s = tab[f"DiM4(o{o})"]
                tests[f"placebo DiM4(o{o}) = {terms[f'DiM4(o{o})']}"] = dict(est=e, se=s, p=p2(e / s))
            ps = np.array([v["p"] for v in tests.values()]); adj = C.holm(ps)
            for (kk, v), a_ in zip(tests.items(), adj):
                v["p_holm"] = float(a_)
            res[wlab] = dict(dims=tab, tests=tests, n_tests=len(ps), n_p_below_05=int((ps < 0.05).sum()), n_holm_below_05=int((adj < 0.05).sum()))
            print(wlab, json.dumps({k: [round(x, 3) for x in v] for k, v in tab.items()}))
            print(json.dumps({k: {a: round(b, 3) for a, b in v.items()} for k, v in tests.items()}, indent=0))
        out["amj"] = res
        # first-position estimates of lists 1 and 3 (identified under R1) vs pooled
        out["amj_first_position"] = {"p1 from order 1": res["unweighted"]["dims"]["DiM1(o1)"], "p3 from order 2": res["unweighted"]["dims"]["DiM3(o2)"]}
        # (2) item position
        pos = {}
        for k in (3, 4):
            t = d[d[f"list{k}treat"] == 1]
            means = t.groupby(f"list{k}sens_pos")[f"list{k}N"].agg(["mean", "count"]).round(3).to_dict()
            st, p = perm_between(t[f"list{k}N"], t[f"list{k}sens_pos"], rng)
            pos[f"list{k}"] = dict(treated_means_by_position=means, between_ss=st, perm_p=p)
        adjp = C.holm([pos["list3"]["perm_p"], pos["list4"]["perm_p"]])
        pos["list3"]["p_holm"], pos["list4"]["p_holm"] = float(adjp[0]), float(adjp[1])
        out["amj_item_position"] = pos
        print(pos)
        # (3) ACCG direct-block order
        acc = {}
        rows = []
        for wave in ("main", "replication"):
            a = C.load_accg(wave)
            for k in range(1, 6):
                c0 = a[a[f"list{k}treat"] == 0]
                e, s = C.dim(c0[f"list{k}N"], c0.directsfirst)
                g1 = a[a.directsfirst == 1]; g0 = a[a.directsfirst == 0]
                d1, s1 = C.dim(g1[f"list{k}N"], g1[f"list{k}treat"]); d0, s0 = C.dim(g0[f"list{k}N"], g0[f"list{k}treat"])
                rows.append(dict(wave=wave, list=k, control_shift=e, control_se=s, control_p=p2(e / s),
                                 dim_directs_first=d1, dim_lists_first=d0, dim_diff=d1 - d0, dim_diff_se=math.hypot(s1, s0),
                                 dim_diff_p=p2((d1 - d0) / math.hypot(s1, s0))))
        for key in ("control_p", "dim_diff_p"):
            adj = C.holm([r_[key] for r_ in rows])
            for r_, a_ in zip(rows, adj):
                r_[key + "_holm"] = float(a_)
        acc["rows"] = rows
        acc["summary"] = {key: dict(n_tests=len(rows), n_p_below_05=sum(r_[key] < 0.05 for r_ in rows),
                                    n_holm_below_05=sum(r_[key + "_holm"] < 0.05 for r_ in rows)) for key in ("control_p", "dim_diff_p")}
        out["accg_direct_order"] = acc
        for r_ in rows:
            print(r_["wave"], r_["list"], round(r_["control_shift"], 3), round(r_["control_p"], 3), round(r_["dim_diff"], 3), round(r_["dim_diff_p"], 4), round(r_["dim_diff_p_holm"], 3))
        print(acc["summary"])
        run.save("c4_2_real.json", out)
        print("stamp", run.stamp)


if __name__ == "__main__":
    main()
