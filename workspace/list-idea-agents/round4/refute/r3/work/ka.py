"""Refuter r3, known-answer tests (brief: 'test yourself' first).
All bounds keep NoDesignEffect; liars/false confessions are relaxed one at a time only (Li 2019: liars, with
NoDesignEffect and NoFalseConfessions kept)."""
import json, os, sys
import numpy as np
from scipy.optimize import linprog

R4 = "/mnt/project-files/list-idea-agents/round4"
PIPE = os.path.join(R4, "sandbox/fields/list_experiments/pipeline")
sys.path.insert(0, PIPE); sys.path.insert(0, os.path.join(R4, "sandbox/bounds"))
import listdata as D, listlp as L, runstamp  # noqa


def hand_li(q0, q1):
    """Own LP in stratum variables (n_y non-holders, t_y truthful holders, l_y liars) under NoDE, NoFC.
    control q0[y] = n_y + t_y + l_y ; treated q1[y] = n_y + l_y + t_{y-1}.
    lambda = max l_J/(l_J+t_J) with t_J = q1[J+1] fixed  => maximise l_J.  Then cap l_y <= lam/(1-lam) t_y."""
    J = len(q0) - 1; nv = 3 * (J + 1)
    N = lambda y: y; T = lambda y: J + 1 + y; Lq = lambda y: 2 * (J + 1) + y
    A, b = [], []
    for y in range(J + 1):
        r = np.zeros(nv); r[N(y)] = r[T(y)] = r[Lq(y)] = 1; A.append(r); b.append(q0[y])
    for y in range(J + 2):
        r = np.zeros(nv)
        if y <= J: r[N(y)] += 1; r[Lq(y)] += 1
        if y >= 1: r[T(y - 1)] += 1
        A.append(r); b.append(q1[y])
    A, b = np.array(A), np.array(b)
    c = np.zeros(nv); c[Lq(J)] = -1
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * nv, method="highs")
    if r.status != 0:
        return None
    lJ = -r.fun; tJ = q1[J + 1]
    lam = lJ / (lJ + tJ) if lJ + tJ > 0 else 0.0
    Aub, bub = [], []
    for y in range(J + 1):
        rr = np.zeros(nv); rr[Lq(y)] = 1 - lam; rr[T(y)] = -lam; Aub.append(rr); bub.append(0)
    pic = np.zeros(nv)
    for y in range(J + 1): pic[T(y)] = pic[Lq(y)] = 1
    out = []
    for s in (1, -1):
        r = linprog(s * pic, A_ub=np.array(Aub), b_ub=bub, A_eq=A, b_eq=b, bounds=[(0, None)] * nv, method="highs")
        out.append(s * r.fun if r.status == 0 else None)
    return lam, out, 1 - q1[J + 1] / q0[J]


with runstamp.Run(__file__, data=[D.LISTS_PATH, D.META_PATH], seed=0,
                  root=os.path.join(R4, "refute/r3/work/results")) as run:
    res = {}
    # 1. Blair-Imai shares on 3 lists
    bi = {}
    for key in ["HM09", "BIL14", "RTF10"]:
        d = D.load(key, "engine")
        tr = L.type_ranges(d, L.blair_imai()); cf = L.blair_imai_shares(d)
        if tr is None:
            bi[key] = "refuted under Blair-Imai (negative closed-form share)"; continue
        err = max(max(abs(tr[k][0] - cf[k]), abs(tr[k][1] - cf[k])) for k in cf)
        bi[key] = dict(max_abs_err=err, pass_=err < 1e-7)
    res["blair_imai_shares"] = bi
    # 2. Li 2019 vs own stratum LP
    li = {}
    for key in ["HM09", "MPY14_2", "AALL1"]:
        d = D.load(key, "engine")
        r, lam = L.li2019(d)
        h = hand_li(np.asarray(d.q0), np.asarray(d.q1))
        li[key] = dict(engine=(None if not r.feasible else [r.lower, r.upper]), engine_lambda=lam,
                       hand=None if h is None else dict(lam=h[0], bounds=h[1], lam_closed=h[2]),
                       dim=d.dim)
        if h is not None and r.feasible:
            li[key]["pass_"] = bool(abs(h[0] - lam) < 1e-7 and abs(h[1][0] - r.lower) < 1e-7 and abs(h[1][1] - r.upper) < 1e-7)
    res["li2019_vs_hand"] = li
    # 3. RIS16 / RIS16_yes coding: differences in means sum to 1
    a = D.load("RIS16", "engine").dim; b_ = D.load("RIS16_yes", "engine").dim
    ra, rb = D.load("RIS16", "raw"), D.load("RIS16_yes", "raw")
    def rawdim(r):
        n0, n1 = np.asarray(r["n0"], float), np.asarray(r["n1"], float)
        return float(np.arange(len(n1)) @ n1 / n1.sum() - np.arange(len(n0)) @ n0 / n0.sum())
    res["RIS16_coding"] = dict(engine_dim_RIS16=a, engine_dim_RIS16_yes=b_, sum_engine=a + b_,
                               raw_dim_RIS16=rawdim(ra), raw_dim_RIS16_yes=rawdim(rb),
                               sum_raw=rawdim(ra) + rawdim(rb), affirmative=(ra.get("affirmative"), rb.get("affirmative")))
    # mirrored check for a 'no' list
    hm = D.load("HM09", "raw"); de = D.load("HM09", "engine")
    n0, n1 = np.asarray(hm["n0"], float), np.asarray(hm["n1"], float)
    res["HM09_mirror"] = dict(affirmative=hm.get("affirmative"),
                              match=bool(np.allclose(de.q0, n0[::-1] / n0.sum()) and np.allclose(de.q1, n1[::-1] / n1.sum())))
    res["m15_summary_csv_present"] = os.path.exists(os.path.join(R4, "sandbox/bounds/data/m15_summary.csv"))
    res["validate_py_present"] = os.path.exists(os.path.join(R4, "sandbox/bounds/validate.py"))
    run.save("known_answer.json", res)
    print(json.dumps(res, indent=1, default=str))
