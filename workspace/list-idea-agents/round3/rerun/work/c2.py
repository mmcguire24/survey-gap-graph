import sys, json
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/rerun/work")
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round3/sandbox/fields/list_experiments/pipeline")
import listdata as D
from bi_test import bi_test
keys = D.datasets(); print(len(keys))
out = {}
for key in keys:
    raw = D.load(key, "raw")
    row = {}
    for g in ["rpkg", "as", "none"]:
        r = bi_test(raw["n0"], raw["n1"], raw["J"], gms=g, draws=200000, seed=1)
        row[g] = r["p_bonf"]
    out[key] = row
    print(f"{key:12s} rpkg={row['rpkg']:.4f} as={row['as']:.4f} none={row['none']:.4f}")
for g in ["rpkg", "as", "none"]:
    rej = [k for k in keys if out[k][g] < 0.05]
    print(g, len(rej), rej)
json.dump(out, open("../c2_out.json", "w"), indent=1)
