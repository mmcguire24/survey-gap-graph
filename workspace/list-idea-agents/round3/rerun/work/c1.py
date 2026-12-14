import sys, json
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/rerun/work")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/fields/list_experiments/pipeline")
import listdata as D
from bi_test import bi_test
res = {}
for key in ["KCG97_1", "RIS16", "KCG97_2"]:
    raw = D.load(key, "raw")
    for coord in ["raw", "engine"]:
        if coord == "raw":
            n0, n1 = raw["n0"], raw["n1"]
        else:
            d = D.load(key, "engine"); n0, n1 = (raw["n0"][::-1], raw["n1"][::-1]) if not raw.get("affirmative", True) else (raw["n0"], raw["n1"])
        for g in ["none", "as", "rpkg"]:
            r = bi_test(n0, n1, raw["J"], gms=g)
            print(key, coord, g, "pmin=%.4f pbonf=%.4f" % (r["p_min"] or -1, r["p_bonf"]),
                  {f: (r[f]["keep"], round(r[f]["lam"], 3), None if r[f]["p"] is None else round(r[f]["p"], 4)) for f in ("y1", "y0")})
            res[f"{key}|{coord}|{g}"] = r
json.dump(res, open("../c1_out.json", "w"), indent=1)
