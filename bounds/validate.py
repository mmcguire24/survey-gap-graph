"""Check the LP engine against the joint-bound replication (bounds/data/m15_summary.csv, rounded to 4 places).

    python bounds/validate.py            # all checks except Li's monotone assumption with a design effect
    python bounds/validate.py --slow     # also li_assump_ub_eps0_05 (grid over lambda, about a minute)

Every column of the summary is recomputed from the counts in bounds/data/lists.json with the generic engine, never
with the closed forms it is checked against. A value agrees when it is within 5e-5 (the CSV's rounding).
Prints one line per disagreement and a count per column; exit status 1 if any column has a disagreement that is
not in KNOWN (differences we expect and explain).
"""
import csv, json, os, sys
from collections import defaultdict
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import listlp as L  # noqa: E402

EPS = [0.025, 0.05, 0.1, 0.2]
DELTAS = [0.0, 0.1, 0.25, 0.4]
CS = [0.05, 0.1, 0.2]
TOL = 5e-5 + 1e-9

# Disagreements we expect. Li's own formulas clip negative cells to zero, so they return numbers for lists whose
# counts break the Blair-Imai inequalities; the engine reports those lists as refuted under Li's no-design-effect
# model instead of computing bounds. The engine's Li columns are compared only where eps_min = 0.
KNOWN = {}


def load():
    lists = {d["key"]: d for d in json.load(open(os.path.join(HERE, "data", "lists.json")))["lists"]}
    rows = list(csv.DictReader(open(os.path.join(HERE, "data", "m15_summary.csv"), encoding="utf-8")))
    return lists, rows


def num(s):
    if s in ("", None):
        return None
    return np.inf if s == "inf" else float(s)


def compute(d, slow=False):
    data = L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], d["key"])
    nofc = [L.NoFalseConfessions()]
    out = {"DiM": data.dim}
    e0 = L.min_design_effect(data)
    out["eps_min"] = e0
    lr, lam = L.li2019(data)
    out["li_feasible"] = lr.feasible
    if lr.feasible:
        out.update(li_lb=lr.lower, li_ub=lr.upper, li_lambda=lam)
    grid = {"L_epsmin": e0 + 1e-9, **{f"L_eps{e}": e for e in EPS}}
    for name, e in grid.items():
        r = L.bounds(data, nofc + [L.DesignEffectTV(e)])
        out[name] = r.lower if r.feasible else None
    for dl in DELTAS:
        r = L.bounds(data, nofc + [L.DesignEffectTV(0.05), L.LiarCap(dl)])
        out[f"U_eps0.05_d{dl}"] = r.upper if r.feasible else None
    for c in CS:
        if c < data.dim:
            v = L.breakdown_design_effect(data, nofc, c)
            out[f"bd_{c}"] = np.inf if v is None else v
    defl, infl = ("down", "up") if d["affirmative"] else ("up", "down")
    for name, sg in (("defl", defl), ("infl", infl)):
        em = L.min_design_effect(data, [L.DesignEffectSign(sg)])
        out[f"{name}_epsmin"] = em
        r = L.bounds(data, nofc + [L.DesignEffectSign(sg), L.DesignEffectTV(0.05)])
        out[f"{name}_L05"] = r.lower if r.feasible else None
    for name, e in (("epsmin", e0 + 1e-9), ("eps05", 0.05)):
        if e >= e0:
            out[f"gamma_star_{name}"] = L.min_share(data, [L.DesignEffectTV(e), L.PrevalenceAtMost(0.0)],
                                                    lambda m: m.confessor)
    if slow and 0.05 >= e0:
        out["li_assump_ub_eps0_05"] = L.li_monotone_upper(data, nofc + [L.DesignEffectTV(0.05)])
    return out


def compare(key, col, mine, theirs, e0, bad, counts):
    counts[col][0] += 1
    if theirs is None and mine is None:
        return
    if col.startswith("bd_") and theirs is not None and theirs != np.inf and theirs < e0 - TOL:
        # the closed form reports a value below eps_min when the claim fails at eps_min; the LP reports eps_min
        theirs = e0
    if col.startswith("bd_") and theirs is not None and theirs != np.inf and mine is not None:
        mine = max(mine, e0)
    ok = (theirs is None) == (mine is None) and (
        theirs is None or (theirs == np.inf and mine == np.inf) or
        (theirs != np.inf and mine != np.inf and abs(mine - theirs) <= TOL))
    if not ok:
        counts[col][1] += 1
        bad.append((key, col, mine, theirs))


def main(slow=False):
    lists, rows = load()
    bad, counts = [], defaultdict(lambda: [0, 0])
    li_skipped = []
    for row in rows:
        k = row["key"]
        got = compute(lists[k], slow)
        e0 = got["eps_min"]
        cols = ["DiM", "eps_min"] + ["L_epsmin"] + [f"L_eps{e}" for e in EPS] + \
               [f"U_eps0.05_d{dl}" for dl in DELTAS] + [f"bd_{c}" for c in CS] + \
               ["defl_epsmin", "infl_epsmin", "defl_L05", "infl_L05", "gamma_star_epsmin", "gamma_star_eps05"]
        if slow:
            cols.append("li_assump_ub_eps0_05")
        for col in cols:
            theirs = num(row[col])
            if col.startswith("bd_") and theirs is None:
                continue          # not computed in the replication (c >= DiM)
            mine = got.get(col)
            if col == "li_assump_ub_eps0_05" and theirs is not None and mine is not None:
                theirs = min(theirs, 1.0)
            compare(k, col, mine, theirs, e0, bad, counts)
        if got["li_feasible"]:
            for col in ("li_lb", "li_ub", "li_lambda"):
                theirs = num(row[col])
                mine = got[col]
                counts[col][0] += 1
                t = 5e-4 + 1e-9 if col == "li_lambda" else TOL      # lambda is rounded to 3 places
                if abs(mine - theirs) > t:
                    counts[col][1] += 1
                    bad.append((k, col, mine, theirs))
        else:
            li_skipped.append((k, round(e0, 4)))
    print(f"{len(rows)} lists checked against the joint-bound replication summary")
    for col, (n, nb) in counts.items():
        print(f"  {col:22s} {n - nb:3d}/{n:<3d} agree")
    print(f"  Li 2019 columns not compared, model refuted without a design effect (eps_min > 0): "
          f"{len(li_skipped)} lists: " + ", ".join(f"{k} ({e})" for k, e in li_skipped))
    for k, col, mine, theirs in bad:
        print(f"  DISAGREE {k:12s} {col:22s} engine {mine}  replication {theirs}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main("--slow" in sys.argv))
