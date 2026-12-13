# Run: python3 core_census.py (from fields/list_experiments/checks/claims/core/; standard library only; <1 s). Result 2026-12-13: see RESULTS block (861 corpus works, 822 from the query, 20 core + 82 methods; profile 10 designs, 17 estimators, 9 estimands, 24 assumptions in 11 dimensions; 276 assumption pairs, 258 across dimensions, 55 dimension pairs; 52 records, 239 results, 100 lists, 25 flagged public (one with form none); leads F1 30, F2 161, F3 0, F4 3, F5 35; 6 F2 leads match a record question that asks for that transfer).
"""Counts behind the big-ideas statements, read from the field graph files (corpus, profile, records, build)."""
import collections, glob, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIELD = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
if not os.path.exists(os.path.join(FIELD, "profile.json")):
    FIELD = sys.argv[1]


def main():
    print("RESULTS")
    c = json.load(open(os.path.join(FIELD, "corpus.json")))
    w = c["papers"]
    print("corpus works", len(w), "counts", c["counts"])
    q = [x for x in w if "query" in x["sources"]]
    print("from the query", len(q), "articles among them", sum(x["type"] == "article" for x in q))
    print("status", dict(collections.Counter(x["status"] for x in w)))
    tiers = collections.Counter((x["tier"], x["status"]) for x in w if x["tier"] in ("core", "methods"))
    print("core/methods by status", dict(tiers))
    p = json.load(open(os.path.join(FIELD, "profile.json")))
    n = {k: len(p[k]) for k in ("designs", "estimators", "estimands", "assumptions", "diagnostics", "dimensions")}
    print("profile", n)
    dims = collections.Counter(a["dimension"] for a in p["assumptions"])
    A, D = len(p["assumptions"]), len(dims)
    within = sum(math.comb(k, 2) for k in dims.values())
    print(f"assumption pairs C({A},2) = {math.comb(A, 2)}, within a dimension {within}, across dimensions "
          f"{math.comb(A, 2) - within}; dimension pairs C({D},2) = {math.comb(D, 2)}; Doc: C(30,2) = {math.comb(30, 2)}, "
          f"C(30,3) = {math.comb(30, 3)}")
    recs = [json.load(open(f)) for f in glob.glob(os.path.join(FIELD, "records", "*.json"))]
    nres = sum(len(r.get("results", [])) for r in recs)
    lists = [l for r in recs for l in r.get("lists", [])]
    pub = sum(bool((l.get("data") or {}).get("public")) for l in lists)
    print("records", len(recs), "results", nres, "lists", len(lists), "public data", pub)
    dtest = collections.Counter((l.get("diagnostics") or {}).get("LT.design_effect_test") for l in lists)
    print("design-effect test outcomes over lists", dict(dtest))
    leads = json.load(open(os.path.join(FIELD, "build", "leads.json")))
    print("leads", len(leads), dict(collections.Counter(x["key"].split("|")[0] for x in leads)))
    f1 = sorted((x for x in leads if x["key"].startswith("F1|")), key=lambda x: -x["score"])
    print("F1 dimension pairs proposed (any estimand):", len({x["key"].split("|")[2] for x in f1}))
    cards = json.load(open(os.path.join(FIELD, "gapcards", "cards.json")))
    rej = cards["rejected_leads"]
    print("cards", [x["id"] for x in cards["cards"]], "rejected groups", len(rej),
          "rejected lead keys", sum(len(r["leads"]) for r in rej))
    covered = {k for r in rej for k in r["leads"]} | {k for cd in cards["cards"] for k in cd.get("leads", [])}
    print("leads not covered by a card or rejection:", sorted({x["key"] for x in leads} - covered))
    print("rejected keys not in build/leads.json:", sorted({k for r in rej for k in r["leads"]} - {x["key"] for x in leads}))

    # F2 transfers that a record question asks for: same target design, estimand, and a relaxed dimension in common
    dim = {a["id"]: a["dimension"] for a in p["assumptions"]}
    qs = [(r["paper_id"], q) for r in recs for q in r.get("questions", [])]
    hits = {}
    for l in leads:
        if not l["key"].startswith("F2|"):
            continue
        _, kind, des, est, cell = l["key"].split("|")
        dims = {c.split("=")[0] for c in cell.split("+")}
        for pid, q in qs:
            qdims = {dim.get(a if isinstance(a, str) else a.get("drop"), "?") for a in q.get("relaxes", [])}
            if des in q.get("designs", []) and est in q.get("estimands", []) and dims & qdims:
                hits.setdefault(l["key"], []).append(f"{pid} {q['id']}")
    print(f"F2 leads matching a record question: {len(hits)}")
    for k, v in sorted(hits.items()):
        print("  ", k, v)


if __name__ == "__main__":
    main()
