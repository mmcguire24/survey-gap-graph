"""Refuter checks for DES1 (mirror arm with negated sensitive item).

Populations are built directly over types with separate per-arm outcomes, so each arm's reported item can differ:
  sP = 1 if the respondent counts "I did X" in T+;  cM = 1 if the respondent counts "I did NOT do X" in T-.
  C observes y0; T+ observes yP + sP; T- observes yM + cM.
The DES1 model maps cM = 1 - (z XOR wM) and assumes no false confessions (non-holders: sP = 0, cM = 1).

Checks
 A. Fair comparison: standard design at eps = kappa vs mirror at kappa (same nominal slack).
 B. CE1 careless negation (a share c of everyone misses the "not" on T-): false confessions in T- that the model rules out.
 C. CE2 framing-dependent design effect on controls (negation shifts control counts by a share g, one direction).
 D. CE3 non-complementary attitude item (a 'neither' group counts neither statement).
 E. CE4 acquiescence (a share a counts the sensitive statement as true in both framings).
 F. CE5 floor/ceiling-placed liars (ceiling holders lie in T+, floor holders lie in T-) with the consistent-liar LP.
 G. Width at kappa = 0 is the closed form Es*delta/(1-delta): the 31-list calibration is circular.
"""
import os, sys, json
from itertools import product
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D_DIR = os.path.join(HERE, "..", "designs")
sys.path.insert(0, D_DIR); sys.path.insert(0, os.path.join(HERE, "..", "engine"))
import d1_mirror as D  # noqa
import listlp as L  # noqa

J = 4; P = (0.2, 0.4, 0.6, 0.8); EPS, DELTA = 0.05, 0.1


def ctrl():
    for bits in product((0, 1), repeat=J):
        yield sum(bits), float(np.prod([p if b else 1 - p for p, b in zip(P, bits)]))


def pop(rows):
    """rows: list of (share, y0, yP, yM, sP, cM, z). Returns q0, qP, qM, pi."""
    q0, qP, qM = np.zeros(J + 1), np.zeros(J + 2), np.zeros(J + 2); pi = 0
    for s, y0, yP, yM, sP, cM, z in rows:
        q0[y0] += s; qP[yP + sP] += s; qM[yM + cM] += s; pi += s * z
    return q0, qP, qM, pi


def run(name, rows, out, kappas=(0.0, 0.02)):
    q0, qP, qM, pi = pop(rows)
    mu = lambda q: q @ np.arange(len(q))
    Es_hat = (mu(qP) - mu(qM) + 1) / 2
    r = {"pi": pi, "mirror_estimator": Es_hat, "DiM": mu(qP) - mu(q0),
         "standard": D.standard(J, q0, qP, EPS, DELTA),
         "kappa_min_3arm": D.mirror(J, q0, qP, qM, EPS, DELTA, 0, slack_min=True),
         "kappa_min_2arm": D.mirror(J, None, qP, qM, EPS, DELTA, 0, slack_min=True)}
    for k in kappas:
        for lab, cons in (("cons", True), ("incons", False)):
            r[f"m3_k{k}_{lab}"] = D.mirror(J, q0, qP, qM, EPS, DELTA, k, consistent=cons)
            r[f"m2_k{k}_{lab}"] = D.mirror(J, None, qP, qM, EPS, DELTA, k, consistent=cons)
    print(f"\n{name}: pi={pi:.3f}  mirror est={Es_hat:.3f}  DiM={r['DiM']:.3f}  kappa_min 3arm={r['kappa_min_3arm']}  2arm={r['kappa_min_2arm']}")
    for k, v in r.items():
        if isinstance(v, tuple) or v is None and k not in ("kappa_min_3arm", "kappa_min_2arm"):
            cov = "" if v is None else ("covers pi" if v[0] - 1e-9 <= pi <= v[1] + 1e-9 else "EXCLUDES pi")
            print(f"   {k:22s} {D.fmt(v)}  {cov}")
    out[name] = r
    return r


def base(pi=0.3, liar=0.0, c=0.0, g=0.0, gdir=+1, a=0.0, neither=0.0, dfl=0.0, ceilfloor_liars=False):
    rows = []
    for y0, py in ctrl():
        # trait groups: holder (z=1), non-holder (z=0), 'neither' (counts neither statement; z=0 for target)
        groups = [(1, pi), (0, 1 - pi - neither)] + ([("u", neither)] if neither else [])
        for z, pz in groups:
            for d, pd in ((0, 1 - dfl), (1, dfl)):  # shared topic deflation (both framings)
                for gg, pg in ((0, 1 - g), (1, g)):  # framing-specific shift in T- only
                    for cc, pc in ((0, 1 - c), (1, c)):  # careless: misses 'not' on T-
                        for aa, pa in ((0, 1 - a), (1, a)):  # acquiescence: counts sensitive statement as true
                            for ww, pw in ((0, 1 - liar), (1, liar)):
                                s = py * pz * pd * pg * pc * pa * pw
                                if s == 0: continue
                                yP = max(y0 - d, 0); yM = min(max(y0 - d + gdir * gg, 0), J)
                                zz = 1 if z == 1 else 0
                                if z == "u":
                                    sP, cM = 0, 0  # neither angry nor 'not angry': counts neither
                                else:
                                    truthP = zz; truthM = 1 - zz
                                    lieP = ww if zz else 0; lieM = ww if zz else 0
                                    if ceilfloor_liars and zz:  # Blair-Imai style: lie only where count reveals
                                        lieP = 1 if (y0 == J and ww) else 0
                                        lieM = 1 if (y0 == 0 and ww) else 0
                                    sP = truthP ^ lieP; cM = truthM ^ lieM
                                    if cc: cM = zz  # reads 'I did X': holder says true, non-holder false
                                    if aa: sP, cM = 1, 1
                                rows.append((s, y0, yP, yM, sP, cM, zz))
    return rows


if __name__ == "__main__":
    out = {}
    # A. fair comparison
    print("== A. same nominal slack: standard eps=k vs mirror kappa=k (J=4, pi=.3, 5% liars, no DE) ==")
    q0, qP, qM, qL, pi = D.population(4, D.synthetic(dfl=0.0))
    A = {}
    for k in (0.0, 0.01, 0.02, 0.05):
        st = D.standard(4, q0, qP, k, DELTA); mi = D.mirror(4, q0, qP, qM, max(k, 1e-9) if k else 0.0, DELTA, k)
        mi2 = D.mirror(4, None, qP, qM, 1, DELTA, k)
        A[k] = {"standard_eps": st, "mirror3": mi, "mirror2": mi2}
        print(f"  k={k:.2f}: standard(eps=k) {D.fmt(st)}   mirror3(eps=k,kappa=k) {D.fmt(mi)}   mirror2(kappa=k) {D.fmt(mi2)}")
    out["A_fair"] = A
    print("== Counterexamples (J=4, p=.2/.4/.6/.8, pi=.3, eps=.05, delta=.1) ==")
    run("CE0 control: 5% consistent liars", base(liar=0.05), out)
    run("CE1 careless negation c=0.10, no liars", base(c=0.10), out)
    run("CE1b careless negation c=0.10, 5% liars", base(c=0.10, liar=0.05), out)
    run("CE2 negation adds +1 control for 6% (T- only), no liars", base(g=0.06, gdir=+1), out)
    run("CE2b negation removes 1 control for 6% (T- only), 5% liars", base(g=0.06, gdir=-1, liar=0.05), out)
    run("CE2c shared deflation 4% + T- extra +1 for 4%", base(dfl=0.04, g=0.04, gdir=+1), out)
    run("CE3 attitude: 30% yes, 20% neither, 50% no", base(neither=0.2), out)
    run("CE4 acquiescence a=0.10, no liars", base(a=0.10), out)
    run("CE5 ceiling/floor liars (50% of holders at the revealing cell)", base(liar=0.5, ceilfloor_liars=True), out)
    # G: closed form
    q0, qP, qM, qL, pi = D.population(4, D.synthetic(dfl=0.0))
    Es = (qP @ np.arange(6) - qM @ np.arange(6) + 1) / 2
    print(f"\n== G. closed form at kappa=0: Es={Es:.4f}, width Es*d/(1-d)={Es*DELTA/(1-DELTA):.4f} (LP 0.032);"
          f" for 31 lists, width/Es should be {DELTA/(1-DELTA):.4f}")
    res = json.load(open(os.path.join(D_DIR, "d1_results.json")))
    ratios = [(r["mirror_k0"][1] - r["mirror_k0"][0]) / r["mirror_k0"][0] for r in res["real_calibrated"]]
    print(f"   31 lists: width/lower ranges {min(ratios):.4f} to {max(ratios):.4f}")
    out["G_ratio_range"] = [min(ratios), max(ratios)]

    def clean(o):
        if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [clean(v) for v in o]
        if isinstance(o, (np.floating, np.integer)): return float(o)
        return o
    json.dump(clean(out), open(os.path.join(HERE, "r1_results.json"), "w"), indent=1)
