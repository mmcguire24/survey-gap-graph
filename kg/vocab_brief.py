"""Print a compact vocabulary list (id | label | short definition) for drafting encodings.

Usage: python kg/vocab_brief.py            # active + provisional terms only
Retired (merged/split) terms are omitted; use vocab.json for aliases and audit history.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(os.path.join(HERE, "vocab.json")))


def short(s, n=110):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def walk(ts, depth=0, kids=None):
    for t in ts:
        if t.get("status") in ("merged", "split"):
            continue
        prov = " [prov]" if t.get("status") == "provisional" else ""
        print(f"{'  ' * depth}{t['id']} | {t['label']}{prov} | {short(t.get('definition'))}")
        walk(t.get("children", []) + (kids or {}).get(t["id"], []), depth + 1, kids)


for name, ts in v["vocabularies"].items():
    print(f"\n## {name}")
    if name == "assumption":  # assumption terms form a tree by `parent`: print children indented under their parent
        kids = {}
        for t in ts:
            if t.get("parent"): kids.setdefault(t["parent"], []).append(t)
        walk([t for t in ts if not t.get("parent")], 0, kids)
    else:
        walk(ts)
print("\n## conventions")
for c in v["encoding_conventions"]:
    print("-", c)
