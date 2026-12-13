"""Build the list-experiment field graph from the profile, the corpus and the field records (no LLM).

Usage: python fields/list_experiments/build.py [outdir] [--base DIR]
       default outdir fields/list_experiments/build/; --base reads profile, corpus, records and decisions from DIR
       (the tests use it on synthetic records)

Inputs : profile.json, corpus.json, records/*.json, decisions.json (optional: what was done with each lead)
Outputs (generated, gitignored):
  graph.json     nodes (papers, results, lists, terms) and edges; each record's projection onto the broad vocabulary
  coverage.json  one row per result: design, estimator, estimand, the level it takes in every assumption dimension,
                 and the relaxation moves it makes (the field model's results table)
  catalog.json   one row per list with design, J, arm sizes, estimate, diagnostics and data availability
  leads.json     field leads, ranked (rules below)
  seeds.json     one entry per open lead for idea agents: the gap in words, anchors, related read records, unread
                 corpus papers to read next, usable data, and how much of the field has been read
  report.md      reading coverage, leads by rule, data yield, practice, and the broad-vocabulary grain check

Levels and moves. Every result takes one level per assumption dimension (profile `dimensions`): the assumption it
assumes there; the dimension's standard level if it says nothing (randomization, no design effect, no liars, no
response error, iid sampling, no order effects); or none for model dimensions it does not use. A relaxation
{drop, to} sets the level to `to` (None = dropped). A move is (dimension, level) weaker than the standard, or any
explicit relaxation of a model dimension. A result covers a cell (set of moves) for an estimand if it targets that
estimand or one that extends it, and its level in each moved dimension is at least as weak as the cell's.

Rules
  F1 untried relaxation pair   for an estimand, two moves in different dimensions each made by some result, with no
                               result covering both (the lattice version of G9; one lead per dimension pair)
  F2 design transfer           a result that relaxes something (estimand, moves) exists for design A, and a design B
                               that generalizes A and is fielded in some catalog list has no result covering it; also
                               estimand transfer (none for the next estimand up that extends it, same design)
  F3 test without a bound      a diagnostic for assumption a (not randomization) rejected in some list or proposed
                               by a result is used with design d, and no result for d or a base design moves
                               a's dimension below a (nothing says what is learned when the test rejects)
  F4 rejected but assumed      a diagnostic rejected assumption a in 2+ catalog lists while lists keep using
                               estimators that assume a
  F5 checkable claim           an identification, bound or estimator result that is only asserted or simulated:
                               a target for the LP identification engine or the simulation benchmark
"""
import itertools, json, os, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fieldlib as F

HERE = F.HERE
W = {"F1": 1.0, "F2": 0.8, "F3": 0.9, "F4": 1.0, "F5": 0.5}


def lvl_name(x): return x if x else "none"


def main(base=HERE, OUT=None, quiet=False):
    OUT = OUT or os.path.join(base, "build")
    p = F.load_profile(os.path.join(base, "profile.json")); corpus = F.load_corpus(os.path.join(base, "corpus.json"))
    recs = F.load_records(os.path.join(base, "records"))
    cid = {c["paper_id"]: c for c in corpus["papers"]}
    err, warn = F.check_profile(p, F.broad_ids()), []
    for r in recs:
        e, w = F.check_record(r, p, set(cid)); err += e; warn += w
    if err:
        print("FIELD BUILD ERRORS:\n  " + "\n  ".join(err)); return 1
    os.makedirs(OUT, exist_ok=True)
    dims = [d["id"] for d in p["dimensions"]]
    std = {d["id"]: d["standard"] for d in p["dimensions"]}
    label = lambda k: p["_by"][k]["label"] if k in p["_by"] else lvl_name(k)
    short = {r["paper_id"]: r["short"] for r in recs}
    cite = lambda pid: f"{cid[pid].get('authors', '')} {cid[pid].get('year', '')}".strip() or pid

    # ---------- results table ----------
    rows = []
    for r in recs:
        for R in r.get("results", []):
            designs = R.get("designs") or sorted({d for x in R.get("estimators", []) for d in p["_by"][x]["designs"]}) or ["LD.standard"]
            level = {d: std[d] for d in dims}
            for a in R.get("assumes", []): level[p["_dim_of"][a]] = a
            explicit = set()
            for x in R.get("relaxes", []):
                d = p["_dim_of"][x["drop"]]; level[d] = x.get("to"); explicit.add(d)
            moves = {d: level[d] for d in dims if (std[d] and level[d] != std[d]) or d in explicit}
            ests = set(R.get("estimands", []))
            covers_q = set(ests) | {b for q in ests for b in p["_base_estimands"][q]}
            rows.append(dict(paper=r["paper_id"], id=R["id"], type=R["type"], status=R["status"], text=R["text"],
                             designs=designs, estimators=R.get("estimators", []), estimands=sorted(ests),
                             covers_estimands=sorted(covers_q), level=level, moves=moves,
                             relative_to=[x["relative_to"] for x in R.get("relaxes", [])], where=R.get("where", "")))

    def covers(row, q, cell, design=None):
        if q not in row["covers_estimands"]: return False
        if design and design not in row["designs"]: return False
        return all(F.at_least_as_weak(p, row["level"][d], lv) for d, lv in cell.items())

    leads = []
    def lead(rule, key, title, papers, **kw):
        leads.append(dict(rule=rule, key=key, title=title, papers=sorted(set(papers)), **kw))

    # ---------- F1 untried relaxation pair ----------
    estimands = sorted({q for row in rows for q in row["covers_estimands"]})
    for q in estimands:
        seen = defaultdict(lambda: defaultdict(set))  # dim -> level -> papers making that move alone or with others
        for row in rows:
            if q in row["covers_estimands"]:
                for d, lv in row["moves"].items(): seen[d][lv].add(row["paper"])
        for d1, d2 in itertools.combinations(sorted(seen), 2):
            open_cells = []
            for l1, l2 in itertools.product(seen[d1], seen[d2]):
                cell = {d1: l1, d2: l2}
                if not any(covers(row, q, cell) for row in rows): open_cells.append(cell)
            if not open_cells: continue
            ps = set().union(*seen[d1].values(), *seen[d2].values())
            # the most modest open cell (strongest levels) is the first result to aim for
            modest = [c for c in open_cells if not any(o != c and all(F.at_least_as_weak(p, c[k], o[k]) for k in c) for o in open_cells)]
            lead("F1 untried relaxation pair", f"F1|{q}|{d1}+{d2}",
                 f"{label(q)}: relax {p['_dims'][d1]['label'].lower()} and {p['_dims'][d2]['label'].lower()} together",
                 ps, estimand=q, dimensions=[d1, d2],
                 cells=[{k: lvl_name(v) for k, v in c.items()} for c in open_cells],
                 aim_first=[{k: lvl_name(v) for k, v in c.items()} for c in modest],
                 made_alone={d: {lvl_name(l): sorted(cite(x) for x in v) for l, v in seen[d].items()} for d in (d1, d2)})

    # ---------- F2 design and estimand transfer ----------
    used_designs = {L["design"] for r in recs for L in r.get("lists", [])}   # designs actually fielded
    f2 = defaultdict(set)
    for row in rows:
        if row["type"] not in ("identification", "estimator", "bound", "test"): continue
        if not row["moves"]: continue   # a transfer carries a relaxation; plain estimator coverage is not a lead
        for q in row["estimands"]:
            cell = dict(row["moves"])
            for a in row["designs"]:
                for b in used_designs:
                    if a in p["_base_designs"].get(b, set()) and not any(covers(o, q, cell, b) for o in rows):
                        f2[("design", b, q, tuple(sorted((k, lvl_name(v)) for k, v in cell.items())))].add(row["paper"])
                for q2 in p["_base_estimands"]:   # only the next estimand up (extends q directly), not every descendant
                    if q in p["_by"][q2].get("extends", []):
                        if not any(covers(o, q2, cell, a) for o in rows):
                            f2[("estimand", a, q2, tuple(sorted((k, lvl_name(v)) for k, v in cell.items())))].add(row["paper"])
    for (kind, d, q, cell), ps in f2.items():
        moves = ", ".join(f"{p['_dims'][k]['label'].lower()} at {label(v) if v != 'none' else 'dropped'}" for k, v in cell) or "the standard assumptions"
        lead("F2 design transfer" if kind == "design" else "F2 estimand transfer",
             f"F2|{kind}|{d}|{q}|" + "+".join(f"{k}={v}" for k, v in cell),
             f"{label(q)} for {label(d).lower()} under {moves}", ps, design=d, estimand=q, cell=dict(cell),
             from_results=sorted(f"{cite(x)}" for x in ps))

    # ---------- F3 test without a bound, F4 rejected but assumed ----------
    t_used = defaultdict(lambda: defaultdict(set)); rejects = defaultdict(list); proposed = set()
    for r in recs:
        for L in r.get("lists", []):
            for t, v in (L.get("diagnostics") or {}).items():
                if v in ("rejected", "not_rejected"): t_used[t][L["design"]].add(r["paper_id"])
                if v == "rejected":
                    for a in p["_by"][t]["tests"]: rejects[a].append((r["paper_id"], L["id"], t))
        for R in r.get("results", []):
            for t in R.get("diagnostics", []):
                proposed.add(t)
                for d in (R.get("designs") or ["LD.standard"]): t_used[t][d].add(r["paper_id"])
    for t, by_d in t_used.items():
        for a in p["_by"][t]["tests"]:
            dim = p["_dim_of"][a]
            if dim == "randomization": continue   # failed randomization is a fielding failure, not an identification gap
            for d, ps in by_d.items():
                n_rej = sum(1 for (x, _, tt) in rejects[a] if tt == t)
                if not n_rej and t not in proposed: continue   # routine checks that never failed are not leads
                fam = {d} | p["_base_designs"].get(d, set())    # a bound for a base design still holds here
                if any(set(row["designs"]) & fam and dim in row["moves"] and F.at_least_as_weak(p, row["moves"][dim], a) and row["moves"][dim] != a for row in rows):
                    continue
                lead("F3 test without a bound", f"F3|{t}|{a}|{d}",
                     f"What a {label(d).lower()} identifies when the {label(t)} rejects: {label(a).lower()}",
                     ps, diagnostic=t, assumption=a, design=d, rejections=n_rej)
    users = defaultdict(list)
    for r in recs:
        for L in r.get("lists", []):
            for x in L.get("estimators", []):
                for a in p["_by"][x]["assumes"]:
                    users[a].append((r["paper_id"], L["id"], x))
                    for b in p["_weaker"].get(a, ()): users[b].append((r["paper_id"], L["id"], x))
    for a, rj in rejects.items():
        lists_rej = {(x, l) for x, l, _ in rj}
        if len(lists_rej) < 2: continue
        lead("F4 rejected but assumed", f"F4|{a}", f"{label(a)} is rejected in {len(lists_rej)} lists but still assumed by the estimators used",
             [x for x, _, _ in rj] + [x for x, _, _ in users[a]], assumption=a, rejected_in=sorted(f"{x} {l}" for x, l in lists_rej),
             assumed_by_lists=len({(x, l) for x, l, _ in users[a]}))

    # ---------- F5 checkable claims ----------
    for row in rows:
        if row["type"] in ("identification", "bound", "estimator") and row["status"] in ("asserted", "simulated"):
            lead("F5 checkable claim", f"F5|{row['paper']}|{row['id']}", f"Check by computation: {row['text']}", [row["paper"]],
                 result=f"{row['paper']}:{row['id']}", status=row["status"])

    # ---------- score, decisions ----------
    dec = {}
    dpath = os.path.join(base, "decisions.json")
    if os.path.exists(dpath): dec = json.load(open(dpath)).get("leads", {})
    for l in leads:
        base = len(l["papers"]) + (l.get("rejections", 0) if l["rule"].startswith("F3") else 0)
        if l["rule"].startswith("F4"): base = len(l["rejected_in"]) + l["assumed_by_lists"] / 5
        l["score"] = round(W[l["rule"][:2]] * base, 2)
        l["decision"] = dec.get(l["key"], {}).get("decision", "open")
    leads.sort(key=lambda l: (-l["score"], l["rule"], l["key"]))
    stale = sorted(set(dec) - {l["key"] for l in leads})

    # ---------- catalog ----------
    catalog = []
    for r in recs:
        for L in r.get("lists", []):
            d = L.get("data") or {}
            catalog.append(dict(paper=r["paper_id"], list=L["id"], topic=L.get("topic", ""), country=L.get("country", ""),
                                design=L["design"], J=(L.get("features") or {}).get("J"), n=L.get("n", {}),
                                estimators=L.get("estimators", []), estimate=L.get("estimate", ""),
                                diagnostics=L.get("diagnostics", {}), public=d.get("public"), form=d.get("form"),
                                data_doi=d.get("doi"), where=d.get("where")))
    usable = [c for c in catalog if c["public"] and c["form"] in ("microdata", "count_table")]

    # ---------- seeds for idea agents ----------
    tier_rank = {"core": 0, "methods": 1, "applied": 2}
    read = {r["paper_id"] for r in recs}
    cov = {t: (sum(1 for c in corpus["papers"] if c["tier"] == t and c["paper_id"] in read and not c.get("duplicate_of")),
               sum(1 for c in corpus["papers"] if c["tier"] == t and not c.get("duplicate_of")))
           for t in ("core", "methods", "applied")}
    def terms_of(l):
        ts = {v for k, v in l.items() if k in ("estimand", "design", "diagnostic", "assumption") and isinstance(v, str)}
        for d in l.get("dimensions", []):
            if std.get(d): ts.add(std[d])
        for k, v in (l.get("cell") or {}).items():
            if std.get(k): ts.add(std[k])
        return ts
    seeds = []
    for l in leads:
        if l["decision"] not in ("open", "card"): continue
        ts = terms_of(l)
        unread = sorted((c for c in corpus["papers"] if c["status"] in ("open", "claimed", "skipped") and not c.get("duplicate_of")
                         and c["tier"] in tier_rank and set(c.get("flags", [])) & ts),
                        key=lambda c: (tier_rank[c["tier"]], -c["cited_by"]))[:8]
        related = sorted({row["paper"] for row in rows if (l.get("estimand") in row["covers_estimands"]) and
                          (set(l.get("dimensions", [])) | set((l.get("cell") or {}))) & set(row["moves"])} - set(l["papers"]))
        broad = sorted({b for t in ts if t in p["_by"] for b in ([p["_by"][t]["broad"]] if isinstance(p["_by"][t].get("broad"), str) else p["_by"][t].get("broad", []))})
        data = [f"{c['paper']} {c['list']} ({c['form']}, {c['data_doi'] or c['where']})" for c in usable
                if not l.get("design") or c["design"] == l.get("design")][:10]
        seeds.append(dict(key=l["key"], rule=l["rule"], gap=l["title"], score=l["score"], decision=l["decision"],
                          anchors=[f"{x}: {short.get(x, '')}" for x in l["papers"]], related_read=related,
                          read_next=[f"{c['paper_id']} [{c['tier']}] {c['authors']} {c['year']}: {c['title']}" +
                                     (f" (doi {c['doi']})" if c["doi"] else "") for c in unread],
                          data=data, broad_terms=broad, detail={k: v for k, v in l.items() if k not in ("rule", "key", "title", "papers", "score", "decision")},
                          field_read={t: f"{a} of {b}" for t, (a, b) in cov.items()},
                          caution="'Open' means no field record covers it. Read the core and methods papers in read_next before calling it new."))

    # ---------- graph and broad projection ----------
    nodes, edges = [], []
    for g in ("designs", "estimators", "estimands", "assumptions", "diagnostics"):
        for t in p[g]: nodes.append(dict(id=t["id"], type=g[:-1], label=t["label"]))
    for a in p["assumptions"]:
        for b in a.get("implies", []): edges.append(dict(source=a["id"], relation="implies", target=b))
    grain_field, grain_broad = set(), set()
    for r in recs:
        nodes.append(dict(id="paper:" + r["paper_id"], type="paper", label=r["short"], main_id=r.get("main_id")))
        for L in r.get("lists", []):
            i = f"list:{r['paper_id']}:{L['id']}"; nodes.append(dict(id=i, type="list", label=L.get("topic", "")))
            edges += [dict(source="paper:" + r["paper_id"], relation="fields", target=i), dict(source=i, relation="design", target=L["design"])]
            edges += [dict(source=i, relation="estimated_by", target=x) for x in L.get("estimators", [])]
            edges += [dict(source=i, relation=f"diagnostic_{v}", target=t) for t, v in (L.get("diagnostics") or {}).items()]
        for R in r.get("results", []):
            i = f"result:{r['paper_id']}:{R['id']}"; nodes.append(dict(id=i, type="result", label=R["text"], status=R["status"]))
            edges.append(dict(source="paper:" + r["paper_id"], relation="establishes", target=i))
            for k, rel in (("designs", "for_design"), ("estimators", "uses"), ("estimands", "targets"), ("assumes", "assumes"), ("diagnostics", "proposes")):
                edges += [dict(source=i, relation=rel, target=x) for x in R.get(k, [])]
            edges += [dict(source=i, relation="relaxes", target=x["drop"]) for x in R.get("relaxes", [])]
            grain_field.add(frozenset(R.get("assumes", [])) | frozenset("-" + x["drop"] for x in R.get("relaxes", [])))
            grain_broad.add(frozenset(p["_by"][a]["broad"] for a in R.get("assumes", [])) | frozenset("-" + p["_by"][x["drop"]]["broad"] for x in R.get("relaxes", [])))
    json.dump(dict(stats=dict(records=len(recs), results=len(rows), lists=len(catalog), leads=len(leads)), nodes=nodes, edges=edges),
              open(os.path.join(OUT, "graph.json"), "w"), indent=1, ensure_ascii=False)
    for name, obj in (("coverage.json", rows), ("catalog.json", catalog), ("leads.json", leads), ("seeds.json", seeds)):
        json.dump(obj, open(os.path.join(OUT, name), "w"), indent=1, ensure_ascii=False, default=lambda x: sorted(x) if isinstance(x, set) else str(x))

    # ---------- report ----------
    st = Counter(c["status"] for c in corpus["papers"])
    by_rule = Counter(l["rule"] for l in leads)
    est_use = Counter(x for c in catalog for x in c["estimators"])
    diag_rep = Counter(t for c in catalog for t, v in c["diagnostics"].items() if v in ("rejected", "not_rejected"))
    L = ["# List-experiment field graph", "",
         f"Corpus: {len(corpus['papers'])} works ({', '.join(f'{k} {v}' for k, v in sorted(st.items()))}). "
         f"Records: {len(recs)} ({sum(r['depth'] == 'full' for r in recs)} full, {sum(r['depth'] == 'light' for r in recs)} light).", "",
         "Read so far: " + ", ".join(f"{t} {a} of {b}" for t, (a, b) in cov.items()) + ".", "",
         f"Results: {len(rows)}. Lists: {len(catalog)}; with public microdata or count tables: {len(usable)}.", "",
         "## Leads by rule", ""] + [f"- {k}: {v}" for k, v in sorted(by_rule.items())] + ["", "## Top leads", ""]
    L += [f"- {l['score']} `{l['key']}` {l['title']} ({len(l['papers'])} papers; {l['decision']})" for l in leads[:25]] + [""]
    L += ["## Practice in the catalog", "", "Estimators used: " + (", ".join(f"{k} {v}" for k, v in est_use.most_common()) or "none"),
          "", "Diagnostics reported (run, either result): " + (", ".join(f"{k} {v}" for k, v in diag_rep.most_common()) or "none"), ""]
    L += ["## Grain check against the broad vocabulary", "",
          f"Distinct assumption sets over results: {len(grain_field)} with field terms, {len(grain_broad)} after projection to broad terms.", ""]
    if warn: L += ["## Record warnings", ""] + [f"- {w}" for w in warn] + [""]
    if stale: L += ["## Decisions with no current lead (stale keys)", ""] + [f"- `{k}`" for k in stale] + [""]
    open(os.path.join(OUT, "report.md"), "w").write("\n".join(L))
    if not quiet:
        print(json.dumps(dict(records=len(recs), results=len(rows), lists=len(catalog), usable_data=len(usable),
                              leads=dict(by_rule), read=cov, warnings=len(warn)), indent=1))
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    base = HERE
    if "--base" in args:
        i = args.index("--base"); base = args[i + 1]; del args[i:i + 2]
    sys.exit(main(base, args[0] if args else None))
