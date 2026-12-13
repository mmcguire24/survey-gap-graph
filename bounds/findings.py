"""Two things the engine shows that the joint-bound work did not compute (computed 2026-12-13, not checked by hand).

    python bounds/findings.py

1. Mississippi 2011 (NO coding, official NO share 0.653): smallest design-effect share at which each liar model can
   reach the official share. Blair and Imai's (2012) ceiling-and-floor liar model is read here as bounds only:
   liars allowed only among holders whose control count is 0 or J, in the coding where the target is the NO vote,
   with no cap on how many and none of their likelihood model.
2. Across the 31 lists, at each list's smallest design effect: upper bound with liars only at the floor and
   ceiling, set against Li (2019)'s upper bound on the 17 lists where Li's model is not refuted.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(HERE, "data", "lists.json")))["lists"]}


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


def mississippi():
    dt, J = data("RIS16"), 4
    nofc = [L.NoFalseConfessions()]
    print(f"Mississippi, NO coding: eps_min = {L.min_design_effect(dt):.4f}")
    models = [("no liars", [L.NoLiars()]), ("liars only at the ceiling", [L.LiarsOnlyAt([J])]),
              ("liars only at the floor", [L.LiarsOnlyAt([0])]),
              ("liars only at floor and ceiling", [L.LiarsOnlyAt([0, J])]), ("liars anywhere", [])]
    for name, extra in models:
        need = L.min_share(dt, nofc + extra + [L.PrevalenceAtLeast(0.653)], lambda m: m.moved)
        up = L.bounds(dt, nofc + extra + [L.DesignEffectTV(L.min_design_effect(dt) + 1e-9)]).upper
        print(f"  {name:32s} upper bound at eps_min {up:.4f}; reaches 0.653 once eps >= {need:.4f}")


def ceiling_floor_vs_li():
    print("\nUpper bound at eps_min: liars only at floor and ceiling (CF) vs Li 2019 (where Li's model fits)")
    tighter = looser = 0
    for k in LISTS:
        if k == "RIS16_yes":
            continue
        dt = data(k)
        e = L.min_design_effect(dt) + 1e-9
        cf = L.bounds(dt, [L.NoFalseConfessions(), L.DesignEffectTV(e), L.LiarsOnlyAt([0, dt.J])])
        li, _ = L.li2019(dt)
        if li.feasible:
            tag = "CF tighter" if cf.upper < li.upper - 1e-6 else "CF looser"
            tighter += cf.upper < li.upper - 1e-6
            looser += cf.upper > li.upper + 1e-6
            print(f"  {k:12s} lower {cf.lower:.3f}  CF upper {cf.upper:.3f}  Li upper {li.upper:.3f}  {tag}")
        else:
            print(f"  {k:12s} lower {cf.lower:.3f}  CF upper {cf.upper:.3f}  Li model refuted (eps_min {e:.4f})")
    print(f"  CF tighter than Li on {tighter} lists, looser on {looser}")


if __name__ == "__main__":
    mississippi()
    ceiling_floor_vs_li()
