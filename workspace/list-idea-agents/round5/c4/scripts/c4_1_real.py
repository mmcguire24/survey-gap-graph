"""c4-1 on real data: ACCG 2015 main and replication waves (respondent files in seed/data, loaded with pandas;
not in listdata). Five lists with independent 50/50 draws. List order within the list block is taken to be fixed
1..5 (the paper lists L1-L5 and describes no randomization of list order; the order code 'firstbyone' is not
documented in the seed; robustness by firstbyone is reported).
(1) reproduce the paper's ten standard list estimates (Tables 3 and 6); (2) spillover statistics for every ordered pair
(forward: j before k; backward: j after k, a negative control if the order is fixed); (3) joint prevalence of every pair
by the raw product contrast (M1), the covariance form (M2) and the doubly centred form (M2b), with association."""
import itertools, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c4common as C
from runstamp import Run

PUB = {("A", 1): (0.748, 0.084), ("A", 2): (0.513, 0.072), ("A", 3): (0.035, 0.079), ("A", 4): (0.166, 0.081),
       ("A", 5): (0.338, 0.105), ("B", 1): (0.499, 0.089), ("B", 2): (0.578, 0.073), ("B", 3): (0.144, 0.083),
       ("B", 4): (0.107, 0.083), ("B", 5): (0.645, 0.101)}


def p2(z):
    return math.erfc(abs(z) / math.sqrt(2))


def pair_stats(d, j, k):
    """Effect of list j's treatment on list k's count: main (among z_k = 0, control count of k only) and the
    interaction contrast of Y_k over (z_j, z_k)."""
    zj, zk, yk = d[f"list{j}treat"].values, d[f"list{k}treat"].values, d[f"list{k}N"].values
    g = zk == 0
    m, sm = C.dim(yk[g], zj[g])
    i, si = C.interaction_contrast(yk, zj, zk)
    return dict(main=m, main_se=sm, main_p=p2(m / sm), inter=i, inter_se=si, inter_p=p2(i / si))


def joint(d, j, k, boot=0, rng=None):
    za, zb = d[f"list{j}treat"].values, d[f"list{k}treat"].values
    ya, yb = d[f"list{j}N"].values.astype(float), d[f"list{k}N"].values.astype(float)
    res = {}
    for name, f in (("M1", lambda: C.interaction_contrast(ya * yb, za, zb)), ("M2", lambda: C.cov_form(ya, yb, za, zb)),
                    ("M2b", lambda: C.cov_form2(ya, yb, za, zb))):
        e, s = f(); res[name] = [e, s]
    pa, _ = C.dim(ya, za); pb, _ = C.dim(yb, zb)
    res["pA"], res["pB"] = pa, pb
    res["assoc_M2b"] = res["M2b"][0] - pa * pb
    if boot:
        n = len(d); bs = []
        for _ in range(boot):
            ix = rng.integers(0, n, n)
            e, _ = C.cov_form2(ya[ix], yb[ix], za[ix], zb[ix])
            bs.append(e - C.dim(ya[ix], za[ix])[0] * C.dim(yb[ix], zb[ix])[0])
        bs = np.array(bs)
        res["assoc_M2b_boot_se"] = float(bs.std(ddof=1))
        res["assoc_M2b_ci95_percentile"] = [float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))]
    return res


def main():
    with Run(__file__, data=list(C.ACCG_FILES.values()) + C.HELPERS, seed=7, root=C.RESULTS) as run:
        rng = np.random.default_rng(7)
        out = {}
        # (1) reproduction
        d = C.load_accg("main")
        rep = {}
        for (study, k), (pe, pse) in PUB.items():
            g = d[d.directsfirst == (1 if study == "A" else 0)]
            e, s = C.dim(g[f"list{k}N"], g[f"list{k}treat"])
            rep[f"{study}{k}"] = dict(ours=[round(e, 3), round(s, 3)], published=[pe, pse], match=(round(e, 3) == pe and round(s, 3) == pse))
        out["reproduction"] = dict(n=len(d), n_A=int((d.directsfirst == 1).sum()), n_B=int((d.directsfirst == 0).sum()),
                                   rows=rep, all_match=all(r["match"] for r in rep.values()))
        print("reproduction all match:", out["reproduction"]["all_match"], out["reproduction"]["n"])
        # cross-check with listdata aggregate counts (main wave, all respondents with the list answered)
        import listdata as D
        ld = {}
        raw = __import__("pandas").read_csv(C.ACCG_FILES["main"])
        for k in range(1, 6):
            r = D.load(f"ACCG15_{k}", "raw")
            g = raw.dropna(subset=[f"list{k}N", f"list{k}treat"])
            n0 = np.bincount(g[g[f"list{k}treat"] == 0][f"list{k}N"].astype(int), minlength=C.ACCG_J[k] + 1).tolist()
            n1 = np.bincount(g[g[f"list{k}treat"] == 1][f"list{k}N"].astype(int), minlength=C.ACCG_J[k] + 2).tolist()
            ld[k] = dict(listdata_n0=r["n0"], ours_n0=n0, listdata_n1=r["n1"], ours_n1=n1, match=(r["n0"] == n0 and r["n1"] == n1))
        out["listdata_crosscheck"] = ld
        print("listdata crosscheck:", {k: v["match"] for k, v in ld.items()})
        # (2) spillover pair statistics
        sp = {}
        for wave in ("main", "replication"):
            d = C.load_accg(wave)
            rows = []
            for j, k in itertools.permutations(range(1, 6), 2):
                s = pair_stats(d, j, k); s.update(wave=wave, j=j, k=k, direction="forward" if j < k else "backward")
                rows.append(s)
            sp[wave] = rows
        allrows = sp["main"] + sp["replication"]
        summary = {}
        for direction in ("forward", "backward"):
            for stat in ("main", "inter"):
                ps = np.array([r[f"{stat}_p"] for r in allrows if r["direction"] == direction])
                adj = C.holm(ps)
                summary[f"{direction}/{stat}"] = dict(n_tests=len(ps), n_p_below_05=int((ps < 0.05).sum()),
                                                      min_p=float(ps.min()), n_holm_below_05=int((adj < 0.05).sum()))
        fw = np.array([r[f"{s}_p"] for r in allrows if r["direction"] == "forward" for s in ("main", "inter")])
        bw = np.array([r[f"{s}_p"] for r in allrows if r["direction"] == "backward" for s in ("main", "inter")])
        summary["forward_all"] = dict(n_tests=len(fw), n_p_below_05=int((fw < 0.05).sum()), n_holm_below_05=int((C.holm(fw) < 0.05).sum()))
        summary["backward_all"] = dict(n_tests=len(bw), n_p_below_05=int((bw < 0.05).sum()), n_holm_below_05=int((C.holm(bw) < 0.05).sum()))
        # Fisher-style combination: mean of z^2 forward vs backward (chi-square with n df under the null)
        def chi(rows, stat):
            z = np.array([r[stat] / r[f"{stat}_se"] for r in rows])
            return float((z ** 2).sum()), len(z)
        for direction in ("forward", "backward"):
            for stat in ("main", "inter"):
                x, df = chi([r for r in allrows if r["direction"] == direction], stat)
                summary[f"{direction}/{stat}"]["sum_z2"] = x; summary[f"{direction}/{stat}"]["df"] = df
        out["spillover"] = dict(rows=sp, summary=summary)
        print(json.dumps(summary, indent=0))
        # the order code: check that firstbyone carries no list-order information
        chk = {}
        for wave in ("main", "replication"):
            d = C.load_accg(wave)
            chk[wave] = bool((d.firstbyone == 2 * d.list1treat + d.directsfirst).all())
        out["firstbyone_equals_2xlist1treat_plus_directsfirst"] = chk
        print("firstbyone = 2*list1treat + directsfirst:", chk)
        # randomization test of the combined statistics: re-draw every list's assignment independently (the design),
        # recompute sum of z^2 over the 20 forward (or backward) pairs x 2 waves
        waves = {w: C.load_accg(w) for w in ("main", "replication")}
        def combined(dd):
            res = {}
            for direction in ("forward", "backward"):
                for stat in ("main", "inter"):
                    tot = 0.0
                    for w, d in dd.items():
                        for j, k in itertools.permutations(range(1, 6), 2):
                            if (j < k) != (direction == "forward"):
                                continue
                            s_ = pair_stats(d, j, k); tot += (s_[stat] / s_[f"{stat}_se"]) ** 2
                    res[f"{direction}/{stat}"] = tot
            return res
        obs = combined(waves)
        R = 500; cnt = {k: 0 for k in obs}
        for _ in range(R):
            dd = {}
            for w, d in waves.items():
                e = d.copy()
                for k in range(1, 6):
                    e[f"list{k}treat"] = rng.permutation(e[f"list{k}treat"].values)
                dd[w] = e
            c_ = combined(dd)
            for k in obs:
                cnt[k] += c_[k] >= obs[k]
        out["randomization_combined"] = {k: dict(sum_z2=obs[k], p=(cnt[k] + 1) / (R + 1), draws=R) for k in obs}
        print("randomization combined:", out["randomization_combined"])
        # (3) joint prevalence for every pair, both waves
        jt = {}
        for wave in ("main", "replication"):
            d = C.load_accg(wave)
            for j, k in itertools.combinations(range(1, 6), 2):
                jt[f"{wave}/{j}{k}"] = joint(d, j, k, boot=1000 if (j, k) == (3, 4) else 0, rng=rng)
        out["joint"] = jt
        se_ratio = [jt[key]["M1"][1] / jt[key]["M2b"][1] for key in jt]
        out["joint_se_ratio_M1_over_M2b"] = dict(min=float(min(se_ratio)), median=float(np.median(se_ratio)), max=float(max(se_ratio)), n=len(se_ratio))
        for key in ("main/34", "replication/34"):
            print(key, {k: (np.round(v, 3).tolist() if isinstance(v, list) else round(v, 3)) for k, v in jt[key].items()})
        print("SE ratio M1/M2b:", out["joint_se_ratio_M1_over_M2b"])
        run.save("c4_1_real.json", out)
        print("stamp", run.stamp)


if __name__ == "__main__":
    main()
