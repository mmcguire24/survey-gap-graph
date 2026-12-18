import json, os, sys
B = "/mnt/project-files/list-idea-agents/round6/rerun/B"
PIPE = "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline"
sys.path.insert(0, PIPE)
def save(entry):
    p = os.path.join(B, "results.json")
    r = json.load(open(p)) if os.path.exists(p) else {"claims": []}
    r["claims"] = [c for c in r["claims"] if c["id"] != entry["id"]] + [entry]
    r["claims"].sort(key=lambda c: int(c["id"][1:]))
    json.dump(r, open(p, "w"), indent=1)
