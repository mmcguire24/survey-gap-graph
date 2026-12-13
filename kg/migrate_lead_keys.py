"""Rewrite card and parked-lead keys from label keys ("G3|Ignorable selection ...") to id keys
("G3|assumption:A.ignorable") using the current graph.json. Run from kg/ after build.py.

    python migrate_lead_keys.py            # dry run: counts what would change, writes nothing
    python migrate_lead_keys.py --write    # rewrite gapcards/cards.json and gapcards/cards_*.json in place

Not needed for correctness (gapcards.py accepts label, alias and id keys). Run it, with the owning agent's
agreement, before a vocabulary review renames or splits terms, so no lead key depends on a label. Keys that match
no current lead (stale) are left as they are.
"""
import json, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gapcards import key_resolver, HERE

g = json.load(open(os.path.join(HERE, "graph.json")))
canon = key_resolver(g["ranked"])
write = "--write" in sys.argv
for f in [os.path.join(HERE, "gapcards", "cards.json")] + sorted(glob.glob(os.path.join(HERE, "gapcards", "cards_*.json"))):
    data = json.load(open(f)); changed = stale = 0
    for holder in data.get("cards", []) + data.get("rejected_leads", []):
        new = []
        for k in holder.get("leads", []):
            ck = canon(k)
            if ck is None: stale += 1; new.append(k)
            else: changed += ck != k; new.append(ck)
        holder["leads"] = new
    print(f"{os.path.basename(f)}: {changed} keys {'rewritten' if write else 'would change'}, {stale} stale kept")
    if write and changed:
        data["lead_key_format"] = "rule code | id key from graph.json (e.g. G3|assumption:A.ignorable); label keys still accepted"
        json.dump(data, open(f, "w"), indent=1, ensure_ascii=False)
