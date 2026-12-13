# Run: python3 val_checks.py   (engine at ../../../../../bounds, or set LISTLP_DIR). 2026-12-13 printed: "relabel 32 lists: 0 disagreements (15 BI-refuted)", "random tables 2000: 0 disagreements (1910 BI-refuted)", eps_min 32 lists q50 0 q90 0.0241 max 0.0501, RIS16 eps_data 0.0306 eps_truth_DEonly 0.059 liars_only_feasible False, KV NZ sample eps 0.0126 gamma 0.0405 pop delta 0.505 pop eps 0.0329, KV LON sample eps 0.0026 gamma 0.0127 pop delta 0.3574 pop eps 0.0268, AMJ14_1 gamma_any_DE 0.0238 eps_with_free_FC 0.0501, AMJ14_2 0.0259 / 0.0201, WL14 eps_data 0.0391 0.0104 0.0148.
"""Independent re-check of round-2 VAL1-VAL3 numbers. Single relaxations only (design effect alone, liars alone,
false confessions alone or with a design effect); nothing here relaxes the design effect and liars together.

Population (plug-in) values, no sampling noise. Lists: bounds/data/lists.json plus checks/data/validation_counts.json.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("LISTLP_DIR", os.path.join(HERE, "..", "..", "..", "..", "..", "bounds")))
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(L.__file__.rsplit(os.sep, 1)[0], "data", "lists.json")))["lists"]}
EXTRA = {d["key"]: d for d in json.load(open(os.path.join(HERE, "data", "validation_counts.json")))["lists"]}


def data(d):
    return L.ListData(d["J"], d["n0"], d["n1"], d.get("affirmative", True), d["key"])


def feas(d, A):
    return L.bounds(d, A).feasible


def eps_min(d, A):
    v = L.min_design_effect(d, A)
    return None if v is None else max(v, 0.0)


def bisect(d, base, make, tol=1e-5):
    if not feas(d, base + [make(1.0)]):
        return None
    lo, hi = 0.0, 1.0
    if feas(d, base + [make(0.0)]):
        return 0.0
    while hi - lo > tol:
        m = (lo + hi) / 2
        lo, hi = (lo, m) if feas(d, base + [make(m)]) else (m, hi)
    return hi


def truth(lo, hi):
    out = []
    if lo > 0: out.append(L.PrevalenceAtLeast(lo))
    if hi < 1: out.append(L.PrevalenceAtMost(hi))
    return out


NFC, NL, NDE = L.NoFalseConfessions(), L.NoLiars(), L.NoDesignEffect()


def relabel_check(d):
    """VAL1 / F5-1: feasibility of the count margins under no design effect is the same whatever is assumed about
    liars and false confessions; eps_min is the same with and without liars."""
    a = feas(d, [NDE]); b = feas(d, L.blair_imai()); c = feas(d, [NDE, NFC])
    e1 = eps_min(d, [NL, NFC]); e2 = eps_min(d, [NFC]); e3 = eps_min(d, [])
    s1 = feas(d, [L.DesignEffectSign("down"), NL, NFC]); s2 = feas(d, [L.DesignEffectSign("down")])
    same = (a == b == c) and abs(e1 - e2) < 1e-7 and abs(e1 - e3) < 1e-7 and s1 == s2
    return same, b, e1


if __name__ == "__main__":
    out = {}
    # ---- VAL1 / F5-1 relabelling on the 32 engine lists and on random tables
    dis, nref, eps = 0, 0, []
    for k, x in LISTS.items():
        same, bi, e = relabel_check(data(x))
        dis += not same; nref += not bi; eps.append(e)
    print(f"relabel 32 lists: {dis} disagreements ({nref} BI-refuted)")
    out["relabel_lists"] = dict(disagreements=dis, bi_refuted=nref)
    rng = np.random.default_rng(20261213)
    dis_r, ref_r, N = 0, 0, 2000
    for i in range(N):
        J = int(rng.integers(2, 6))
        q0 = rng.dirichlet(np.ones(J + 1)); q1 = rng.dirichlet(np.ones(J + 2))
        same, bi, _ = relabel_check(L.ListData(J, q0, q1, True, f"r{i}"))
        dis_r += not same; ref_r += not bi
    print(f"random tables {N}: {dis_r} disagreements ({ref_r} BI-refuted)")
    out["relabel_random"] = dict(n=N, disagreements=dis_r, bi_refuted=ref_r)
    # ---- VAL3: data-alone eps_min distribution over the 32 lists (design effect alone)
    ev = np.array(eps)
    print("eps_min 32 lists q50 q90 max:", round(float(np.median(ev)), 4), round(float(np.quantile(ev, .9)), 4), round(float(ev.max()), 4))
    out["eps_min_32"] = dict(q50=float(np.median(ev)), q90=float(np.quantile(ev, .9)), max=float(ev.max()))
    # ---- VAL2 single-relaxation demands of the truth
    ris = data(LISTS["RIS16"]); T = truth(.653, .653)
    r = dict(dim=ris.dim, eps_data=eps_min(ris, [NL, NFC]), eps_truth_DEonly=eps_min(ris, [NL, NFC] + T),
             liars_only_feasible=feas(ris, [NDE, NFC] + T), fc_only_feasible=feas(ris, [NDE, NL] + T),
             DEup_feasible=feas(ris, [NL, NFC, L.DesignEffectSign("up")] + T),
             DEdown_eps=eps_min(ris, [NL, NFC, L.DesignEffectSign("down")] + T))
    print("RIS16", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    out["RIS16"] = r
    for key in ("KV17_NZ", "KV17_LON"):
        x = EXTRA[key]; d = data(x); lo, hi = x["truth_sample"]; pt = d.dim + x["pop_gap"]
        Ts, Tp = truth(lo, hi), truth(pt, pt)
        r = dict(dim=d.dim, bi=feas(d, L.blair_imai()),
                 sample_liars_only=feas(d, [NDE, NFC] + Ts), sample_eps_DEonly=eps_min(d, [NL, NFC] + Ts),
                 sample_gamma_FConly=bisect(d, [NDE, NL] + Ts, lambda g: L.FalseConfessionCap(g)),
                 pop_truth=pt, pop_delta_liarsonly=bisect(d, [NDE, NFC] + Tp, lambda g: L.LiarCap(g)),
                 pop_eps_DEonly=eps_min(d, [NL, NFC] + Tp), pop_fc_only=feas(d, [NDE, NL] + Tp))
        print(key, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
        out[key] = r
    for key in ("AMJ14_1", "AMJ14_2"):
        d = data(LISTS[key]); T = truth(0.0, 0.001)
        r = dict(dim=d.dim, q1_top=float(d.q1[-1]), DE_only=feas(d, [NL, NFC] + T), liars_DE_noFC=feas(d, [NFC] + T),
                 gamma_any_DE=bisect(d, [NL] + T, lambda g: L.FalseConfessionCap(g)),
                 gamma_noDE=bisect(d, [NDE, NL] + T, lambda g: L.FalseConfessionCap(g)))
        # smallest design effect once false confessions are free (no liars)
        r["eps_with_free_FC"] = eps_min(d, [NL] + T)
        print(key, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
        out[key] = r
    for key in ("WL14_fare", "WL14_licence", "WL14_dui"):
        d = data(EXTRA[key])
        out[key] = dict(dim=d.dim, eps_data=eps_min(d, [NL, NFC]), truth_lower=EXTRA[key]["truth_lower"])
        print(key, {k: round(v, 4) for k, v in out[key].items()})
    json.dump(out, open(os.path.join(HERE, "val_checks_results.json"), "w"), indent=1, default=float)
