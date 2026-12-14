"""r3 known-answer tests (refuter brief): Blair-Imai shares, Li 2019 by hand, RIS16 coding."""
import os, sys, json
import numpy as np
R3 = "/mnt/project-files/list-idea-agents/round3"
PIPE = os.path.join(R3, "sandbox", "fields", "list_experiments", "pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(R3, "sandbox", "bounds"))
import listdata as D
import listlp as L
from runstamp import Run

HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = os.path.join(R3, "sandbox", "bounds", "data", "lists.json")

with Run(__file__, data=[LISTS], seed=0, root=os.path.join(HERE, "results")) as run:
    out = []
    keys = D.datasets()
    # 1. Blair-Imai type ranges = closed form, on 3 lists
    for key in ["RIS16"] + [k for k in keys if min(L.blair_imai_shares(D.load(k, "engine")).values()) >= 0][:3]:
        d = D.load(key, "engine")
        tr = L.type_ranges(d, L.blair_imai())
        bi = L.blair_imai_shares(d)
        if tr is None:
            out.append(dict(name=f"blair_imai {key}", pass_=bool(abs(min(bi.values()) + L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])) < 1e-9), detail="BI refuted on RIS16 (engine returns None; closed-form min share = -eps_min_counts), consistent",
                            bi_min=float(min(bi.values()))))
            continue
        err = max(max(abs(tr[c][0] - bi[c]), abs(tr[c][1] - bi[c])) for c in bi)
        out.append(dict(name=f"blair_imai {key}", pass_=bool(err < 1e-8), detail=f"max abs diff {err:.2e}"))
    # 2. Li 2019 by hand on 2 lists
    def li_hand(d):
        q0, q1, J = d.q0, d.q1, d.J
        F0, F1 = np.cumsum(q0), np.cumsum(q1)
        a = np.array([F0[y] - F1[y] for y in range(J + 1)])   # truthful holders, identified
        lam = 1 - q1[J + 1] / q0[J]
        lo = a.sum()
        hi = sum(a[y] + min(q0[y] - a[y], lam / (1 - lam) * a[y]) for y in range(J + 1))
        return lam, lo, hi
    done = 0
    for key in keys:
        d = D.load(key, "engine")
        bi = L.blair_imai_shares(d)
        if min(bi.values()) < 0:
            continue
        res, lam = L.li2019(d)
        lh, loh, hih = li_hand(d)
        err = max(abs(lam - lh), abs(res.lower - loh), abs(res.upper - hih))
        out.append(dict(name=f"li2019 {key}", pass_=bool(err < 1e-7),
                        detail=f"engine lam={lam:.5f} [{res.lower:.5f},{res.upper:.5f}] hand lam={lh:.5f} [{loh:.5f},{hih:.5f}]"))
        done += 1
        if done == 2:
            break
    # 3. coding
    a, b = D.load("RIS16", "engine"), D.load("RIS16_yes", "engine")
    ra, rb = D.load("RIS16", "raw"), D.load("RIS16_yes", "raw")
    n0, n1 = np.array(ra["n0"]), np.array(ra["n1"])
    J = ra["J"]
    m0 = np.zeros(J + 1); m1 = np.zeros(J + 2)
    for y in range(J + 1): m0[J - y] += n0[y]
    for y in range(J + 2): m1[J + 1 - y] += n1[y]
    mirror_ok = np.allclose(a.q0, m0 / m0.sum()) and np.allclose(a.q1, m1 / m1.sum())
    out.append(dict(name="RIS16 engine = hand-mirrored counts", pass_=bool(mirror_ok), detail=""))
    out.append(dict(name="RIS16 + RIS16_yes DiM sum to 1", pass_=bool(abs(a.dim + b.dim - 1) < 1e-12),
                    detail=f"RIS16 (NO, mirrored) DiM={a.dim:.5f}; RIS16_yes (YES, raw) DiM={b.dim:.5f}; sum={a.dim+b.dim:.12f}"))
    out.append(dict(name="truth coding", pass_=bool(abs(ra["truth"] + rb["truth"] - 1) < 1e-12 and not ra["affirmative"] and rb["affirmative"]),
                    detail=f"RIS16 affirmative={ra['affirmative']} truth={ra['truth']} ({ra['truth_label']}); RIS16_yes affirmative={rb['affirmative']} truth={rb['truth']} ({rb['truth_label']}). Treated item (Chou-Imai-Rosenfeld): 'Voted yes on the personhood initiative', so raw counts count YES; raw DiM {b.dim:.4f} estimates the YES share against 0.347; engine RIS16 targets NO (0.653) with DiM {a.dim:.4f}. Same gap 0.2346 in both."))
    m15 = os.path.exists(os.path.join(R3, "sandbox", "bounds", "data", "m15_summary.csv"))
    out.append(dict(name="m15_summary.csv / validate.py", pass_=None,
                    detail=f"m15_summary.csv present: {m15}; bounds/validate.py present: {os.path.exists(os.path.join(R3,'sandbox','bounds','validate.py'))}. Not run; replaced by the hand Li computation above."))
    run.save("known.json", out)
    print(json.dumps(out, indent=1))
