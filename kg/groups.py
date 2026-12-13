"""Medium and wide gap groups: check the registry and compute derived numbers. Run from anywhere, after
build.py, gapcards.py and (optionally) statements.py.

Input : gapcards/groups.json (hand-curated, permanent ids), gapcards_ranked.json, graph.json,
        card_progress.json (from statements.py; optional)
Output: groups_built.json (generated, not committed): per group papers reached, best and mean card value, tiers,
        kinds, evidence sizes, and a status roll-up from the cards' progress.

Replaces hierarchy_test.py. Ids are permanent: find(id_or_alias) resolves an alias such as M15 to M6.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REG = os.path.join(HERE, "gapcards", "groups.json")
STATUSES = {"active", "retired", "merged"}


def load(path=REG):
    reg = json.load(open(path))
    gs = reg["groups"]
    ids = [g["id"] for g in gs]
    alias = [a for g in gs for a in g.get("aliases", [])]
    errs = []
    if len(set(ids)) != len(ids): errs.append("duplicate group ids")
    if set(alias) & set(ids) or len(set(alias)) != len(alias): errs.append("alias reused or equal to an id")
    for g in gs:
        if g.get("status", "active") not in STATUSES: errs.append(f"{g['id']}: bad status {g.get('status')}")
        if g.get("status") == "merged" and g.get("merged_into") not in ids: errs.append(f"{g['id']}: merged_into missing")
        if g["level"] == "wide":
            bad = [m for m in g.get("members", []) if m not in ids]
            if bad: errs.append(f"{g['id']}: unknown members {bad}")
    for lvl, pre in (("medium", "M"), ("wide", "W")):
        nxt = int(reg["next_ids"][lvl][1:])
        used = [int(i[1:]) for i in ids + alias if i.startswith(pre) and i[1:].isdigit()]
        if used and max(used) >= nxt: errs.append(f"next_ids.{lvl} must be above every used {pre} number")
    return reg, errs


def find(reg, gid):
    for g in reg["groups"]:
        if g["id"] == gid or gid in g.get("aliases", []):
            while g.get("status") == "merged":
                g = next(x for x in reg["groups"] if x["id"] == g["merged_into"])
            return g
    return None


def rollup(statuses):
    """Group status from its cards' (or members') status; superseded cards were folded into another and are skipped."""
    statuses = [s for s in statuses if s != "superseded"]
    if not statuses: return "open"
    if all(s == "closed" for s in statuses): return "closed"
    if any(s in ("closed", "partly_answered") for s in statuses): return "partly_answered"
    if any(s == "in_progress" for s in statuses): return "in_progress"
    return "open"


def main(kg=HERE):
    reg, errs = load(os.path.join(kg, "gapcards", "groups.json"))
    R = {r["id"]: r for r in json.load(open(os.path.join(kg, "gapcards_ranked.json")))}
    G = json.load(open(os.path.join(kg, "graph.json")))
    size = {}
    for x in G["gaps"]:
        for k in [x.get("key"), x.get("label_key"), x["subject"]]:
            if k: size.setdefault(k, len(set(x["papers"])))
    pp = os.path.join(kg, "card_progress.json")
    prog = {c["id"]: c["status"] for c in json.load(open(pp))["cards"]} if os.path.exists(pp) else {}
    for g in reg["groups"]:
        if g["level"] == "medium":
            errs += [f"{g['id']}: unknown card {c}" for c in g["cards"] if c not in R]
    if errs:
        print("GROUP ERRORS:\n  " + "\n  ".join(errs)); sys.exit(1)
    out, med = [], {}
    for g in reg["groups"]:
        if g["level"] != "medium": continue
        rs = [R[c] for c in g["cards"]]
        st = [prog.get(c, "open") for c in g["cards"]]
        d = dict(g, papers=len(set().union(*[set(r["papers"]) for r in rs])), best_value=max(r["value"] for r in rs),
                 mean_value=round(sum(r["value"] for r in rs) / len(rs), 1), tiers="".join(sorted(r["tier"] for r in rs)),
                 kinds=sorted({r["kinds"][0] for r in rs if r["kinds"]}),
                 card_status={c: s for c, s in zip(g["cards"], st)}, progress=rollup(st))
        med[g["id"]] = d; out.append(d)
    for g in reg["groups"]:
        if g["level"] != "wide": continue
        cards = sorted({c for m in g["members"] for c in med[m]["cards"]})
        papers = set().union(*[set(R[c]["papers"]) for c in cards])
        out.append(dict(g, cards=cards, papers=len(papers), progress=rollup([med[m]["progress"] for m in g["members"]]),
                        evidence=[dict(lead=e, papers=size.get(e)) for e in g["evidence"]]))
    json.dump(dict(built_from="gapcards/groups.json", groups=out), open(os.path.join(kg, "groups_built.json"), "w"), indent=1, ensure_ascii=False)
    for d in out:
        print(d["id"], d["level"], d["papers"], d.get("best_value", ""), d.get("tiers", ""), d["progress"], d["title"])


if __name__ == "__main__":
    main()
