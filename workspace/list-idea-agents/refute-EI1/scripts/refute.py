"""Refutation checks for EI1 (control count as a monotone IV for the trait).

1. Closed form: under Blair-Imai (BI) r(y) = P(z=1 | y0=y) = (F0(y) - F1(y)) / q0(y) is point identified.
2. Conservative tests of MIV-down (r nonincreasing) maintaining BI:
   (a) Bonferroni over the J adjacent contrasts D_y = r(y+1) - r(y) > 0, one-sided delta-method z tests;
   (b) same, with nonparametric-bootstrap percentile (B = 4000) per contrast (robust to tiny cells);
   (c) Bonferroni over ALL pairs y < y' (MIV is a statement about every pair, not only adjacent ones).
3. The original EI1 projection bootstrap rerun with B = 400 (statistic eps_min under BI + MIV-down), plus:
   (d) the same statistic with a least-favourable DGP for the MIV part (z independent of y0, i.e. r constant);
   (e) the excess statistic eps_min(BI+down) - eps_min(BI) under both DGPs.
4. Size check of the original projection test: data drawn from the LFC (z independent of y0) for a few lists.
5. Artefact check: uniform / top-biased non-strategic response error (Ahlquist 2018; Blair, Chou and Imai 2019)
   with z independent of y0 -> how often MIV-down is rejected.
Run: python3 -I scripts/refute.py  (numpy, scipy only)."""
import json, os, sys, time
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EI = os.path.join(os.path.dirname(ROOT), "econ-imports", "scripts")
sys.path.insert(0, EI)
import common as C        # noqa: E402  (loads engine/listlp.py and lists.json read-only)
import idea1_miv as M     # noqa: E402  (MIV class, null_projection)
L = C.L
rng = np.random.default_rng(7)
BI = [L.NoFalseConfessions(), L.NoLiars()]
KEYS = [k for k in C.LISTS if k != "RIS16_yes"]


def r_of(q0, q1):
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:len(q0)]
    with np.errstate(divide="ignore", invalid="ignore"):
        return (F0 - F1) / q0


def contrasts(q0, q1, pairs):
    r = r_of(q0, q1)
    return np.array([r[b] - r[a] for a, b in pairs])


def delta_se(q0, q1, N0, N1, pairs, h=1e-6):
    """Delta-method SE of each contrast; multinomial covariance in each arm (independent arms)."""
    g0 = np.zeros((len(pairs), len(q0))); g1 = np.zeros((len(pairs), len(q1)))
    base = contrasts(q0, q1, pairs)
    for i in range(len(q0)):
        e = np.zeros(len(q0)); e[i] = h
        g0[:, i] = (contrasts(q0 + e, q1, pairs) - base) / h
    for i in range(len(q1)):
        e = np.zeros(len(q1)); e[i] = h
        g1[:, i] = (contrasts(q0, q1 + e, pairs) - base) / h
    S0 = (np.diag(q0) - np.outer(q0, q0)) / N0
    S1 = (np.diag(q1) - np.outer(q1, q1)) / N1
    return np.sqrt(np.einsum("ij,jk,ik->i", g0, S0, g0) + np.einsum("ij,jk,ik->i", g1, S1, g1))


def bonf_tests(n0, n1, B=4000):
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    N0, N1 = n0.sum(), n1.sum()
    q0, q1 = n0 / N0, n1 / N1
    ys = [y for y in range(len(q0)) if q0[y] > 0]
    adj = list(zip(ys[:-1], ys[1:]))
    allp = [(a, b) for i, a in enumerate(ys) for b in ys[i + 1:]]
    out = {"r": r_of(q0, q1).tolist(), "adjacent": adj}
    for lab, pairs in (("adj", adj), ("all", allp)):
        D = contrasts(q0, q1, pairs)
        se = delta_se(q0, q1, N0, N1, pairs)
        pd = 1 - norm.cdf(D / se)               # one-sided, H0: D <= 0 (down holds for this pair)
        pu = norm.cdf(D / se)                   # H0: D >= 0 (up)
        out[f"{lab}_D"] = D.tolist(); out[f"{lab}_z"] = (D / se).tolist()
        out[f"{lab}_p_down_bonf"] = float(min(1, pd.min() * len(pairs)))
        out[f"{lab}_p_up_bonf"] = float(min(1, pu.min() * len(pairs)))
    # nonparametric bootstrap per adjacent contrast (percentile), Bonferroni
    b0 = rng.multinomial(int(N0), q0, size=B) / N0
    b1 = rng.multinomial(int(N1), q1, size=B) / N1
    Db = np.array([contrasts(b0[i], b1[i], adj) for i in range(B)])
    ok = np.all(np.isfinite(Db), axis=1)
    Db = Db[ok]
    p_boot = np.mean(Db <= 0, axis=0)           # share of draws on the null side: one-sided percentile p
    out["adj_p_down_boot_bonf"] = float(min(1, p_boot.min() * len(adj)))
    out["adj_p_up_boot_bonf"] = float(min(1, np.mean(Db >= 0, axis=0).min() * len(adj)))
    out["driving_pair_down"] = adj[int(np.argmax(out["adj_z"]))]
    return out


def lfc_dgp(d):
    """z independent of y0: q0 as observed, P(z=1) = difference in means clipped to [0, 1]."""
    pi = float(np.clip(d.dim, 0.0, 1.0))
    q1 = np.zeros(d.J + 2)
    q1[:-1] += (1 - pi) * d.q0
    q1[1:] += pi * d.q0
    return d.q0.copy(), q1


def emin(d, A):
    v = L.min_design_effect(d, A)
    return 1.0 if v is None else v


def boot_p(d, N0, N1, p0, p1, B, stat):
    S = stat(d)
    Ss = np.empty(B)
    for b in range(B):
        ds = L.ListData(d.J, rng.multinomial(N0, p0), rng.multinomial(N1, p1), True, "b")
        Ss[b] = stat(ds)
    return S, float(np.mean(Ss >= S - 1e-12))


def joint_stat(ds):
    return emin(ds, BI + [M.MIV("down")])


def excess_stat(ds):
    return emin(ds, BI + [M.MIV("down")]) - emin(ds, BI)


def run_lists(B=400):
    rows = []
    for k in KEYS:
        raw = C.LISTS[k]
        d = C.data(k)
        N0, N1 = int(sum(raw["n0"])), int(sum(raw["n1"]))
        n0 = np.asarray(raw["n0"]); n1 = np.asarray(raw["n1"])
        if not raw["affirmative"]:
            n0, n1 = n0[::-1], n1[::-1]
        row = {"key": k, "J": d.J, "mirrored": not raw["affirmative"], "N0": N0, "N1": N1}
        row.update(bonf_tests(n0, n1))
        # original BI-alone projection test, B = 400
        pp0, pp1 = M.null_projection(d, BI)
        _, row["p_BI_proj"] = boot_p(d, N0, N1, pp0, pp1, B, lambda x: emin(x, BI))
        # original joint projection test, B = 400
        p0, p1 = M.null_projection(d, BI + [M.MIV("down")])
        row["S_joint"], row["p_joint_proj"] = boot_p(d, N0, N1, p0, p1, B, joint_stat)
        row["S_excess"], row["p_excess_proj"] = boot_p(d, N0, N1, p0, p1, B, excess_stat)
        l0, l1 = lfc_dgp(d)
        _, row["p_joint_lfc"] = boot_p(d, N0, N1, l0, l1, B, joint_stat)
        _, row["p_excess_lfc"] = boot_p(d, N0, N1, l0, l1, B, excess_stat)
        rows.append(row)
        print(f"{k:11s} mir={int(row['mirrored'])} BIp={row['p_BI_proj']:.3f} joint proj={row['p_joint_proj']:.3f} "
              f"lfc={row['p_joint_lfc']:.3f} | excess proj={row['p_excess_proj']:.3f} lfc={row['p_excess_lfc']:.3f} | "
              f"bonf adj={row['adj_p_down_bonf']:.3f} boot={row['adj_p_down_boot_bonf']:.3f} all={row['all_p_down_bonf']:.3f}"
              f" | r={np.round(row['r'], 2).tolist()} drive={row['driving_pair_down']}", flush=True)
    return rows


def size_check(keys, reps=150, B=100):
    """Rejection rate at 5% of the ORIGINAL projection test when data come from the LFC (z independent of y0)."""
    out = {}
    for k in keys:
        raw = C.LISTS[k]; d = C.data(k)
        N0, N1 = int(sum(raw["n0"])), int(sum(raw["n1"]))
        l0, l1 = lfc_dgp(d)
        rej = rej_b = 0
        for _ in range(reps):
            ds = L.ListData(d.J, rng.multinomial(N0, l0), rng.multinomial(N1, l1), True, "s")
            p0, p1 = M.null_projection(ds, BI + [M.MIV("down")])
            _, p = boot_p(ds, N0, N1, p0, p1, B, joint_stat)
            rej += p <= 0.05
            t = bonf_tests(ds.q0 * N0, ds.q1 * N1, B=400)
            rej_b += t["adj_p_down_bonf"] <= 0.05
        out[k] = {"proj_test_rej": rej / reps, "bonf_delta_rej": rej_b / reps}
        print("size", k, out[k], flush=True)
    return out


def artefact_sim(reps=300):
    """z independent of y0 (MIV-down true, r constant), J = 4, y0 ~ Bin(4, .5), pi = .2, N = 1000 per arm.
    Non-strategic error share s: uniform (control U{0..J}, treated U{0..J+1}) or top-biased (J / J+1)."""
    from math import comb
    J, pi, N = 4, 0.2, 1000
    q0 = np.array([comb(J, y) * 0.5 ** J for y in range(J + 1)])
    out = {}
    for kind in ("uniform", "top"):
        for s in (0.0, 0.03, 0.06, 0.10):
            c0 = (1 - s) * q0.copy(); c1 = np.zeros(J + 2)
            c1[:-1] += (1 - s) * (1 - pi) * q0; c1[1:] += (1 - s) * pi * q0
            if kind == "uniform":
                c0 += s / (J + 1); c1 += s / (J + 2)
            else:
                c0[J] += s; c1[J + 1] += s
            rej = 0
            for _ in range(reps):
                t = bonf_tests(rng.multinomial(N, c0), rng.multinomial(N, c1), B=400)
                rej += t["adj_p_down_bonf"] <= 0.05
            out[f"{kind}_s{s}"] = {"pop_r": np.round(r_of(c0, c1), 3).tolist(), "rej_rate_bonf": rej / reps}
            print("artefact", kind, s, out[f"{kind}_s{s}"], flush=True)
    return out


if __name__ == "__main__":
    t = time.time()
    rows = run_lists(int(sys.argv[1]) if len(sys.argv) > 1 else 400)
    size = size_check(["GKMON12", "MPY14_2", "ACCG15_1", "LPS16_1"])
    art = artefact_sim()
    json.dump({"lists": rows, "size_check": size, "artefact": art}, open(os.path.join(ROOT, "results", "refute.json"), "w"),
              indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    print("seconds", time.time() - t)
