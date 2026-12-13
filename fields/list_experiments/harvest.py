"""Harvest the list-experiment field from OpenAlex into corpus.json (no LLM).

The corpus is the census the field graph reads from: every indexed work on list experiments / the item count
technique, not the newest first. Three sources:
  query   title or abstract names the technique AND a survey term (the query in the ideas doc; 761 works on
          2026-12-13, 774 when OpenAlex keywords are added), plus works whose title alone names the technique
  citers  works citing a methods-core anchor (Imai 2011, Blair and Imai 2012, Glynn 2013, ...) whose title or
          abstract mentions a list or item count; adds applied papers that never say "list experiment" up front
  core    the methods core named in core_seeds.json, resolved by DOI

Each work gets a tier (core, methods, applied, data, registration, other), keyword flags matched against the
profile's terms (designs, estimators, assumptions; used to direct idea agents to unread sources), and a reading
`order`: core first, then methods, then applied, each oldest first. Abstracts are used for tiering and flags
only and are not stored. Existing status, claims and notes in corpus.json are kept on re-harvest.

Usage: python fields/list_experiments/harvest.py [--no-citers] [--dry-run]
"""
import argparse, datetime, json, os, re, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CORPUS = os.path.join(HERE, "corpus.json")
API = "https://api.openalex.org/works"
UA = {"User-Agent": "survey-gap-graph field harvester"}
TECH = ('("list experiment" OR "list experiments" OR "item count technique" OR "item-count technique" OR '
        '"unmatched count technique" OR "item count method" OR "item sum technique" OR "double list experiment")')
SURVEY = ('(survey OR sensitive OR "social desirability" OR respondent OR respondents OR misreport OR '
          'misreporting OR prevalence)')
LISTY = re.compile(r"list experiment|item[- ]count|item[- ]sum|unmatched count|list[- ]based|veiled|list technique", re.I)
# methods tier: the title names a methods topic, or the title and abstract name 3+ distinct ones. Words every applied list
# paper uses (estimate, bias, regression) are left out on purpose.
METHODSY = re.compile(r"\b(estimators?|bounds?|identification|design effects?|assumptions?|likelihood|bayesian|"
                      r"placebo|double[- ]list|measurement error|validation|validat(?:e|ed|ing)|meta-analy\w*|"
                      r"simulations?|statistical power|power analysis|efficien(?:t|cy)|liars?|ceiling|floor effects?|"
                      r"new (?:design|technique|method)|we propose|methodolog\w*|variance|optimal|"
                      r"nonstrategic|non-strategic|misreporting|response error)\b", re.I)
TYPE_TIER = {"dataset": "data", "peer-review": "other", "erratum": "other", "paratext": "other", "editorial": "other",
             "letter": "other", "review": "methods"}


def get(params, tries=4):
    for i in range(tries):
        try:
            r = requests.get(API, params=params, headers=UA, timeout=60)
            if r.status_code == 200: return r.json()
            if r.status_code in (429, 500, 502, 503): time.sleep(2 * (i + 1)); continue
            r.raise_for_status()
        except requests.RequestException:
            time.sleep(2 * (i + 1))
    raise SystemExit(f"OpenAlex failed for {params}")


def pages(flt):
    """Plain page numbers (cursor paging needs an API key)."""
    page = 1
    while True:
        d = get({"filter": flt, "per-page": 200, "page": page,
                 "select": "id,doi,title,publication_year,type,primary_location,cited_by_count,authorships,"
                           "abstract_inverted_index,open_access,referenced_works"})
        yield from d["results"]
        if page * 200 >= d["meta"]["count"] or not d["results"]: return
        page += 1


def abstract(inv):
    if not inv: return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


def flags_for(text, profile):
    t = text.lower(); out = []
    for group in ("designs", "estimators"):
        for term in profile[group]:
            if any(k in t for k in term.get("keywords", [])): out.append(term["id"])
    extra = {"LA.no_design_effect": ["design effect"], "LA.no_liars": ["liar", "no liars", "ceiling", "floor"],
             "LA.error_model_known_form": ["measurement error", "nonstrategic", "non-strategic", "response error"],
             "LT.validation": ["validation", "validated", "ground truth"], "LT.power": ["power analysis", "statistical power"],
             "LQ.sensitivity_bias": ["sensitivity bias", "social desirability bias"],
             "meta": ["meta-analysis", "meta analysis"], "data_public": ["dataverse", "replication data", "osf.io"]}
    for k, ws in extra.items():
        if any(w in t for w in ws): out.append(k)
    return sorted(set(out))


def row(w, profile, source):
    loc = w.get("primary_location") or {}
    src = (loc.get("source") or {}).get("display_name") or ""
    text = (w.get("title") or "") + " " + abstract(w.get("abstract_inverted_index"))
    au = [a["author"]["display_name"] for a in w.get("authorships", []) if a.get("author")]
    short_au = (au[0].split()[-1] + (" et al." if len(au) > 2 else (" and " + au[1].split()[-1] if len(au) == 2 else ""))) if au else ""
    wid = w["id"].rsplit("/", 1)[-1]
    return {"paper_id": "le-" + wid, "openalex": wid, "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
            "title": w.get("title") or "", "authors": short_au, "year": w.get("publication_year"),
            "journal": src, "type": w.get("type"), "cited_by": w.get("cited_by_count", 0),
            "oa_url": (w.get("open_access") or {}).get("oa_url"), "has_abstract": bool(w.get("abstract_inverted_index")),
            "sources": [source], "flags": flags_for(text, profile),
            "_methodsy": bool(METHODSY.search(w.get("title") or "")) or len({m.lower() for m in METHODSY.findall(text)}) >= 3,
            "_listy": bool(LISTY.search(text)), "_refs": [r.rsplit("/", 1)[-1] for r in w.get("referenced_works", [])]}


def tier(r, core_ids):
    if r["openalex"] in core_ids: return "core"
    if r["type"] in TYPE_TIER: return TYPE_TIER[r["type"]]
    if (r["journal"] or "").lower().find("registry") >= 0 or "pre-analysis" in r["title"].lower() or "preregistration" in r["title"].lower():
        return "registration"
    return "methods" if r["_methodsy"] else "applied"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-citers", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    profile = json.load(open(os.path.join(HERE, "profile.json")))
    seeds = json.load(open(os.path.join(HERE, "core_seeds.json")))["seeds"]
    rows = {}

    def add(w, source):
        r = row(w, profile, source)
        if r["openalex"] in rows:
            if source not in rows[r["openalex"]]["sources"]: rows[r["openalex"]]["sources"].append(source)
        else: rows[r["openalex"]] = r

    for w in pages(f"title_and_abstract.search:{TECH} AND {SURVEY}"): add(w, "query")
    for w in pages(f"title.search:{TECH}"): add(w, "query")   # title names the technique; no survey term needed
    print("query:", len(rows))
    core_ids = set()
    for s in seeds:
        d = get({"filter": "doi:" + s["doi"], "select": "id,doi,title,publication_year,type,primary_location,cited_by_count,"
                 "authorships,abstract_inverted_index,open_access,referenced_works"})
        if not d["results"]:
            print("  core seed not in OpenAlex:", s["doi"], s["cite"]); continue
        w = d["results"][0]; add(w, "core"); core_ids.add(w["id"].rsplit("/", 1)[-1])
    print("core resolved:", len(core_ids), "of", len(seeds))
    if not a.no_citers:
        before = len(rows)
        for cid in sorted(core_ids):
            for w in pages(f"cites:{cid}"):
                r = row(w, profile, "citers")
                if r["_listy"] or r["openalex"] in rows: add(w, "citers")
        print("citers added:", len(rows) - before)

    old = {}
    if os.path.exists(CORPUS):
        old = {p["paper_id"]: p for p in json.load(open(CORPUS))["papers"]}
    def tnorm(t): return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()[:60]
    mq = json.load(open(os.path.join(ROOT, "data", "queue.json")))["papers"]
    main_q = {p["doi"].lower(): p["paper_id"] for p in mq if p.get("doi")}
    main_t = {tnorm(p.get("title")): p["paper_id"] for p in mq if len(tnorm(p.get("title"))) > 30}   # SRM rows have no DOI
    tier_rank = {"core": 0, "methods": 1, "applied": 2, "data": 3, "registration": 4, "other": 5}
    out = []
    for r in rows.values():
        r["tier"] = tier(r, core_ids)
        r["cites_core"] = sorted(set(r.pop("_refs")) & core_ids)
        r.pop("_methodsy"); r.pop("_listy")
        if r["doi"].lower() in main_q: r["main_id"] = main_q[r["doi"].lower()]
        elif tnorm(r["title"]) in main_t: r["main_id"] = main_t[tnorm(r["title"])]
        prev = old.get(r["paper_id"], {})
        for k in ("status", "agent", "claimed", "depth", "note", "tier_override"):
            if k in prev: r[k] = prev[k]
        r.setdefault("status", "open" if r["tier"] in ("core", "methods", "applied") else "catalog" if r["tier"] == "data" else "unscreened")
        if r.get("tier_override"): r["tier"] = r["tier_override"]
        out.append(r)
    # duplicates: same normalised title (preprint, working paper and article of one paper). Keep the journal
    # article (else the most cited) as the work to read; the others point to it and are not read.
    def norm(t): return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()[:80]
    groups = {}
    for r in out:
        if r["tier"] in ("core", "methods", "applied") and len(norm(r["title"])) > 25: groups.setdefault(norm(r["title"]), []).append(r)
    for g in groups.values():
        if len(g) < 2: continue
        keep = min(g, key=lambda r: (r["tier"] != "core", r["type"] != "article", -r["cited_by"], r["paper_id"]))
        for r in g:
            if r is keep: continue
            r["duplicate_of"] = keep["paper_id"]
            if r["status"] == "open": r["status"] = "duplicate"
        keep["tier"] = min((r["tier"] for r in g), key=lambda t: tier_rank[t])
    out.sort(key=lambda r: (r.get("duplicate_of") is not None, tier_rank[r["tier"]], r["year"] or 9999, -r["cited_by"], r["paper_id"]))
    for i, r in enumerate(out, 1): r["order"] = i
    for pid in set(old) - {r["paper_id"] for r in out}:
        out.append(dict(old[pid], note=(old[pid].get("note", "") + " not returned by the last harvest").strip()))
    counts = {}
    for r in out:
        if not r.get("duplicate_of"): counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    counts["duplicates"] = sum(1 for r in out if r.get("duplicate_of"))
    print("tiers:", counts)
    if a.dry_run: return
    json.dump({"note": "List-experiment census corpus. Generated by fields/list_experiments/harvest.py from OpenAlex; "
                       "status fields are edited with fields/list_experiments/field_queue.py. Committed (it is the field's queue).",
               "harvested": datetime.date.today().isoformat(), "query": f"title_and_abstract.search:{TECH} AND {SURVEY}",
               "counts": counts, "papers": out}, open(CORPUS, "w"), indent=1, ensure_ascii=False)
    print("wrote", CORPUS, len(out))


if __name__ == "__main__":
    sys.exit(main())
