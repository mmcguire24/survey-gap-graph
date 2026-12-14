"""rerun helpers: paths, runstamp import, results.json upsert."""
import os, sys, json
R5 = "/mnt/project-files/list-idea-agents/round5"
RR = os.path.join(R5, "rerun")
sys.path.insert(0, os.path.join(R5, "sandbox/fields/list_experiments/pipeline"))
from runstamp import Run  # noqa
RESULTS = os.path.join(RR, "results")
DATA = os.path.join(R5, "seed/data")

def upsert(item):
    p = os.path.join(RR, "results.json")
    d = json.load(open(p)) if os.path.exists(p) else {"items": []}
    d["items"] = [x for x in d["items"] if x["n"] != item["n"]] + [item]
    d["items"].sort(key=lambda x: x["n"])
    json.dump(d, open(p, "w"), indent=1)
