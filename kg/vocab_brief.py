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


def walk(ts, depth=0):
    for t in ts:
        if t.get("status") in ("merged", "split"):
            continue
        prov = " [prov]" if t.get("status") == "provisional" else ""
        print(f"{'  ' * depth}{t['id']} | {t['label']}{prov} | {short(t.get('definition'))}")
        walk(t.get("children", []), depth + 1)


for name, ts in v["vocabularies"].items():
    print(f"\n## {name}")
    walk(ts)
print("\n## conventions")
for c in v["encoding_conventions"]:
    print("-", c)
