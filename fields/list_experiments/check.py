"""Check the profile and field records (no LLM). Exit code 1 on any error.

Usage: python fields/list_experiments/check.py [records/<id>.json ...]   # default: all records
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fieldlib as F


def main(argv):
    p = F.load_profile()
    err = F.check_profile(p, F.broad_ids())
    ids = {x["paper_id"] for x in F.load_corpus()["papers"]}
    if argv:
        recs = []
        for f in argv:
            r = json.load(open(f)); r["_file"] = os.path.basename(f); recs.append(r)
    else:
        recs = F.load_records()
    warn = []
    for r in recs:
        e, w = F.check_record(r, p, ids); err += e; warn += w
    for w in warn: print("WARN ", w)
    for e in err: print("ERROR", e)
    print(f"{len(recs)} record(s): {len(err)} error(s), {len(warn)} warning(s)")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
