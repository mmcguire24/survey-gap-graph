"""Check claims-graph statements that link to the list-experiment field graph.

    python fields/list_experiments/statements_check.py [paths]      # default: the field sets in FIELD_SETS

Statements follow the kg/statements.py schema. Field links sit under links.field, because kg/statements.py checks
links.setup/cards/anchors against the broad vocabulary, broad cards and broad encodings only:

  links.field = {"setup":   [profile ids: LD.*, LX.*, LQ.*, LA.*, LT.*],
                 "cards":   [field card ids, e.g. LE-C1],
                 "anchors": [{"paper": "le-W...", "ref": "R1" | "Q1" | "L1"}],
                 "leads":   [lead keys from build/leads.json or cards.json rejected_leads]}

Extra fields used by this set (ignored by kg/statements.py):
  novelty  {"status": "open" | "partly_known" | "known", "refs": [...], "searched": "what was searched, when"}
  source   {"idea": "PRIV3", "docs": [...], "files": [...]}  where the claim came from
  check    a bounds/check_statements.py block (re-run by that script)
  holdout  never true here: held-out statements are kept out of the repo (README, Holdout)
  links.bears_on  [{"id": statement id in any set, "relation": one of RELATIONS}]: how a prior-work or
           pipeline-method statement bears on another claim (fields/list_experiments/pipeline/README.md)

Exit status 1 on any error. Run build.py first so build/leads.json exists (lead keys are checked against it).
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KINDS = {"definition", "assumption", "fact", "data", "theorem", "corollary", "conjecture", "computed", "aggregate", "challenge"}
STATUSES = {"open", "in_progress", "proved", "computed", "checked", "disputed", "refuted", "superseded"}
NOVELTY = {"open", "partly_known", "known", "not_applicable"}
EVIDENCE = {"proof", "engine", "simulation", "reanalysis", "literature", "refuter", "hand_check", "graph"}
HELD_OUT_PAIRS = {"LQ.prevalence", "LQ.misreport_rate", "LQ.coefficients", "LQ.subgroup_prevalence"}
DE_RELAX = {"LA.bounded_design_effect", "LA.monotone_design_effect"}
LIAR_RELAX = {"LA.ceiling_floor_liars_only", "LA.one_sided_liars", "LA.bounded_liars"}
RELATIONS = {"anticipates", "partly_anticipates", "source_of", "related", "corroborates", "qualifies", "method_source",
             "contradicts"}
FIELD_SETS = ["list_ideas", "prior_work", "pipeline_method"]


def load(paths):
    for p in paths:
        files = sorted(glob.glob(os.path.join(p, "**", "*.json"), recursive=True)) if os.path.isdir(p) else [p]
        for f in files:
            d = json.load(open(f))
            for s in (d.get("statements", [d]) if isinstance(d, dict) else d):
                yield os.path.relpath(f, ROOT), s


def main(paths):
    prof = json.load(open(os.path.join(HERE, "profile.json")))
    pids = {x["id"] for k in ("designs", "estimators", "estimands", "assumptions", "diagnostics") for x in prof[k]}
    vocab = json.load(open(os.path.join(ROOT, "kg", "vocab.json")))
    vids = {t["id"] for ts in vocab["vocabularies"].values() for t in ts}
    cards = json.load(open(os.path.join(HERE, "gapcards", "cards.json")))
    cids = {c["id"] for c in cards["cards"]}
    leads = {k for r in cards.get("rejected_leads", []) for k in r["leads"]}
    lp = os.path.join(HERE, "build", "leads.json")
    if os.path.exists(lp):
        leads |= {l["key"] for l in json.load(open(lp))}
    refs = {}
    for f in glob.glob(os.path.join(HERE, "records", "*.json")):
        r = json.load(open(f))
        refs[r["paper_id"]] = {x["id"] for k in ("results", "questions", "lists") for x in r.get(k, [])}
    stmts = list(load(paths))
    ids = [s.get("id") for _, s in stmts]
    known = set(ids) | {s.get("id") for _, s in load([os.path.join(ROOT, "kg", "statements")])}
    errs, warns = [], []
    for f, s in stmts:
        w = f"{f} {s.get('id')}"
        for k in ("id", "kind", "statement", "plain", "status", "evidence", "novelty", "source"):
            if not s.get(k):
                errs.append(f"{w}: missing {k}")
        if ids.count(s.get("id")) > 1:
            errs.append(f"{w}: duplicate id")
        if s.get("kind") not in KINDS:
            errs.append(f"{w}: kind {s.get('kind')!r}")
        if s.get("status") not in STATUSES:
            errs.append(f"{w}: status {s.get('status')!r}")
        if (s.get("novelty") or {}).get("status") not in NOVELTY:
            errs.append(f"{w}: novelty.status {(s.get('novelty') or {}).get('status')!r}")
        for e in s.get("evidence") or []:
            if e.get("type") not in EVIDENCE:
                errs.append(f"{w}: evidence type {e.get('type')!r}")
        if s.get("status") in ("proved", "computed", "checked") and not any(
                e.get("type") in ("proof", "engine", "simulation", "reanalysis", "hand_check", "refuter") for e in s.get("evidence") or []):
            errs.append(f"{w}: settled status with no proof or computation in evidence")
        if s.get("status") == "computed" and "check" not in s and not any(e.get("script") for e in s.get("evidence") or []):
            warns.append(f"{w}: computed with no check block and no script")
        for e in s.get("evidence") or []:
            sc = e.get("script")
            if sc and not os.path.exists(os.path.join(ROOT, sc)):
                errs.append(f"{w}: script {sc} not in repo")
        errs += [f"{w}: depends_on unknown {d}" for d in s.get("depends_on", []) if d not in known]
        if s.get("status") == "superseded" and s.get("superseded_by") not in known:
            errs.append(f"{w}: superseded_by unknown")
        L = s.get("links", {})
        errs += [f"{w}: broad setup term {t} not in kg/vocab.json" for t in L.get("setup", []) if t not in vids]
        if L.get("cards") or L.get("anchors"):
            errs.append(f"{w}: broad cards/anchors set; field links go under links.field")
        F = L.get("field", {})
        errs += [f"{w}: field term {t} not in profile" for t in F.get("setup", []) if t not in pids]
        errs += [f"{w}: field card {c} unknown" for c in F.get("cards", []) if c not in cids]
        errs += [f"{w}: lead {k} unknown" for k in F.get("leads", []) if k not in leads]
        errs += [f"{w}: anchor {a.get('paper')}:{a.get('ref')} not in records" for a in F.get("anchors", [])
                 if a.get("ref") not in refs.get(a.get("paper"), set())]
        for b in L.get("bears_on", []):
            if b.get("id") not in known:
                errs.append(f"{w}: bears_on unknown statement {b.get('id')}")
            if b.get("relation") not in RELATIONS:
                errs.append(f"{w}: bears_on relation {b.get('relation')!r} not in {sorted(RELATIONS)}")
        st = set(F.get("setup", []))
        if st & HELD_OUT_PAIRS and st & DE_RELAX and st & LIAR_RELAX:
            errs.append(f"{w}: relaxes design effect and liars together for a held-out estimand (README, Holdout)")
        if s.get("holdout"):
            errs.append(f"{w}: holdout statements stay out of the repo")
    for e in errs:
        print("ERROR", e)
    for e in warns:
        print("WARN ", e)
    by = {}
    for _, s in stmts:
        by[s.get("status")] = by.get(s.get("status"), 0) + 1
    print(f"{len(stmts)} statements, {len(errs)} error(s), {len(warns)} warning(s); status {by}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or [os.path.join(ROOT, "kg", "statements", d) for d in FIELD_SETS]))
