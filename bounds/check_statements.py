"""Re-run the engine for claims-graph statements that carry a "check" block, so a computed statement stays true.

    python bounds/check_statements.py                 # kg/statements/ (recursive)
    python bounds/check_statements.py path/to/dir_or_file.json ...

A statement opts in with (see bounds/examples/mississippi_eps_min.json):
  "check": {"engine": "listlp",
            "list": "RIS16"  or  {"J": 4, "n0": [...], "n1": [...], "affirmative": false},
            "assumptions": [["NoFalseConfessions"], ["DesignEffectTV", 0.05], ["LiarCap", 0.1]],
            "expect": {"lower": 0.3939, "upper": 0.6871}   or {"refuted": true}   or {"eps_min": 0.0306},
            "tol": 1e-4}
"list" names a key in bounds/data/lists.json or gives the counts inline. Statements without a check are ignored.
Kept apart from kg/statements.py because that pipeline uses the standard library only and this needs scipy.
Exit status 1 if any check fails.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(HERE, "data", "lists.json")))["lists"]}


def statements(paths):
    for p in paths:
        files = sorted(glob.glob(os.path.join(p, "**", "*.json"), recursive=True)) if os.path.isdir(p) else [p]
        for f in files:
            d = json.load(open(f))
            for s in (d.get("statements", [d]) if isinstance(d, dict) else d):
                yield f, s


def run_check(chk):
    if chk.get("engine") != "listlp":
        raise ValueError(f"unknown engine {chk.get('engine')}")
    d = LISTS[chk["list"]] if isinstance(chk["list"], str) else chk["list"]
    data = L.ListData(d["J"], d["n0"], d["n1"], d.get("affirmative", True), d.get("key", ""))
    ass = [L.from_spec(a) for a in chk.get("assumptions", [])]
    exp, tol = chk["expect"], chk.get("tol", 1e-4)
    got, ok = {}, True
    if "eps_min" in exp:
        got["eps_min"] = L.min_design_effect(data, ass)
        ok &= got["eps_min"] is not None and abs(got["eps_min"] - exp["eps_min"]) <= tol
    if "refuted" in exp or "lower" in exp or "upper" in exp:
        r = L.bounds(data, ass)
        got["refuted"] = not r.feasible
        if "refuted" in exp:
            ok &= got["refuted"] == exp["refuted"]
        for side in ("lower", "upper"):
            if side in exp:
                got[side] = getattr(r, side)
                ok &= r.feasible and abs(got[side] - exp[side]) <= tol
    return ok, got


def main(paths):
    n = bad = 0
    for f, s in statements(paths):
        if "check" not in s:
            continue
        n += 1
        ok, got = run_check(s["check"])
        if not ok:
            bad += 1
        print(f"{'ok  ' if ok else 'FAIL'} {s.get('id', '?'):24s} {os.path.relpath(f)}  "
              + ", ".join(f"{k}={v:.4f}" if isinstance(v, float) else f"{k}={v}" for k, v in got.items()))
    print(f"{n} statements with checks, {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    args = sys.argv[1:] or [os.path.join(os.path.dirname(HERE), "kg", "statements")]
    sys.exit(main(args))
