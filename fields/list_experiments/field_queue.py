"""Reading queue for the list-experiment field (corpus.json), without hand-editing it.

Usage (from the repo root):
  python fields/list_experiments/field_queue.py next [N] [--tier core|methods|applied]   # first N open papers in reading order
  python fields/list_experiments/field_queue.py claim A <ids>      # open -> claimed by agent A (commit and push before reading)
  python fields/list_experiments/field_queue.py done <ids> [--depth full|light]
  python fields/list_experiments/field_queue.py skip <id> --note "no legal full text: ..."
  python fields/list_experiments/field_queue.py out <id> --note "not a list experiment: ..."   # screened out of the field
  python fields/list_experiments/field_queue.py tier <id> methods|applied|core               # override the harvested tier
  python fields/list_experiments/field_queue.py release <ids>
  python fields/list_experiments/field_queue.py stats
Reading order is the `order` field: core, then methods, then applied, each oldest first (harvest.py sets it).
Depth: core and methods papers are read in full; applied papers get a light record (lists, design, estimator, data).
"""
import argparse, datetime, json, os, sys
from collections import Counter

CORPUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus.json")
DEPTH = {"core": "full", "methods": "full", "applied": "light"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["next", "claim", "done", "skip", "out", "tier", "release", "stats"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--note", default="")
    ap.add_argument("--depth", choices=["full", "light"])
    ap.add_argument("--tier", choices=["core", "methods", "applied"])
    a = ap.parse_args()
    d = json.load(open(CORPUS, encoding="utf-8"))
    by = {p["paper_id"]: p for p in d["papers"]}
    today = datetime.date.today().isoformat()
    if a.action == "stats":
        print("status:", dict(Counter(p["status"] for p in d["papers"])))
        print("open by tier:", dict(Counter(p["tier"] for p in d["papers"] if p["status"] == "open")))
        print("done by depth:", dict(Counter(p.get("depth") for p in d["papers"] if p["status"] == "done")))
        return 0
    if a.action == "next":
        n = int(a.args[0]) if a.args else 10
        rows = sorted((p for p in d["papers"] if p["status"] == "open" and (not a.tier or p["tier"] == a.tier)), key=lambda p: p["order"])
        for p in rows[:n]:
            print(f'{p["paper_id"]}\t{p["tier"]}\t{p["year"]}\t{p.get("main_id", "")}\t{p["title"][:80]}')
        return 0
    ids = a.args[1:] if a.action in ("claim", "tier") else a.args
    if a.action == "tier":
        if len(a.args) != 2: sys.exit("usage: tier <id> core|methods|applied")
        ids = [a.args[0]]
    bad = [i for i in ids if i not in by]
    if bad: sys.exit(f"not in corpus: {bad}")
    for i in ids:
        p = by[i]
        if a.action == "claim":
            if p["status"] not in ("open", "skipped"): sys.exit(f"{i} is {p['status']}")
            p.update(status="claimed", agent=a.args[0], claimed=today)
        elif a.action == "done":
            p.update(status="done", depth=a.depth or DEPTH.get(p["tier"], "light"), done=today)
        elif a.action == "skip":
            if not a.note: sys.exit("skip needs --note")
            p.update(status="skipped", note=a.note)
        elif a.action == "out":
            if not a.note: sys.exit("out needs --note")
            p.update(status="out", note=a.note)
        elif a.action == "tier":
            p["tier"] = p["tier_override"] = a.args[1]
        elif a.action == "release":
            p.update(status="open"); p.pop("agent", None); p.pop("claimed", None)
    json.dump(d, open(CORPUS, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{a.action}: {len(ids)} paper(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
