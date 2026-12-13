"""Claims-graph step: read statements, set card status, list reopened parked leads and papers that may already
answer a card. Run from anywhere after build.py and gapcards.py:

    python kg/build.py && python kg/gapcards.py && python kg/statements.py && python kg/groups.py

Input : statements/<set>/<id>.json (one statement per file, or {"statements": [...]}; see SCHEMA below),
        gapcards/cards.json + cards_*.json, vocab.json, encodings/, graph.json, ../data/queue.json (paper dates)
Output (generated, not committed):
        card_progress.json   status of every card: open, in_progress, partly_answered, closed, superseded
        reopened_leads.json  parked leads whose reopen condition a statement now meets (for review, not automatic)
        may_be_answered.json papers outside a card's anchors whose own contributions match the card's setup
        graph.json           statement nodes and edges added in place (type "statement"); rerun build.py to drop them
cards.json is never written: card status is computed, and moving a card is Agent A's decision.

SCHEMA (claims-graph design, 2026-12-11)
  id, kind, statement, plain, values, scope, depends_on [ids], status, evidence, links, history, superseded_by
  kind   definition assumption fact data theorem corollary conjecture computed aggregate challenge
  status open in_progress proved computed checked disputed refuted superseded
  links  {setup: [vocab ids], cards: [card ids], anchors: [{paper, ref}], outside: [free text]}
Settled = proved, computed or checked. On the encoding claim scale: proved -> proven, computed/checked -> empirical,
open/in_progress/disputed -> asserted.

Card status
  closed          a settled statement links the card and its setup covers the card's setup (estimand, the
                  assumptions it keeps and the ones it relaxes), or a settled challenge refutes the card's result
  partly_answered a settled statement links the card with a narrower or different setup
  in_progress     an open or in-progress statement links the card, or the card has progress notes
  superseded      the card was merged into another (progress.merged_into / superseded_by), or every
                  statement linking it is superseded
  open            otherwise
"""
import json, glob, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"definition", "assumption", "fact", "data", "theorem", "corollary", "conjecture", "computed", "aggregate", "challenge"}
STATUSES = {"open", "in_progress", "proved", "computed", "checked", "disputed", "refuted", "superseded"}
SETTLED = {"proved", "computed", "checked"}
ENC_SCALE = {"proved": "proven", "computed": "empirical", "checked": "empirical", "open": "asserted",
             "in_progress": "asserted", "disputed": "asserted"}


def load_statements(kg):
    out, errs = [], []
    for f in sorted(glob.glob(os.path.join(kg, "statements", "**", "*.json"), recursive=True)):
        d = json.load(open(f))
        for s in d.get("statements", [d]) if isinstance(d, dict) else d:
            s["_file"] = os.path.relpath(f, kg); out.append(s)
    return out, errs


def ancestors(vocab, k):
    par = {t["id"]: t.get("parent") for ts in vocab["vocabularies"].values() for t in ts}
    out = []
    while k:
        out.append(k); k = par.get(k)
    return out


def covers(have, need, vocab):
    """Every term in need is in have, directly or through a parent of a term in have (a child term is more specific)."""
    up = set()
    for h in have: up.update(ancestors(vocab, h))
    return set(need) <= set(have) | up


def lead_terms(key):
    """Vocab term ids inside an id-based lead key (G4|method:X>assumption:A.y -> {X, A.y}); empty for label keys."""
    body = key.split("|", 1)[1] if "|" in key else ""
    ids = set()
    for part in body.replace(">", " ").replace("+", " ").replace(" x ", " ").split():
        if ":" in part and not part.startswith(("claim:", "question:", "contribution:")):
            ids.add(part.split(":", 1)[1])
    return ids


def main(kg=HERE):
    sys.path.insert(0, kg)
    import gapcards
    vocab = json.load(open(os.path.join(kg, "vocab.json")))
    vids = {t["id"] for ts in vocab["vocabularies"].values() for t in ts}
    data = json.load(open(os.path.join(kg, "gapcards", "cards.json")))
    for f in sorted(glob.glob(os.path.join(kg, "gapcards", "cards_*.json"))):
        extra = json.load(open(f))
        data["cards"] += extra.get("cards", []); data["rejected_leads"] = data.get("rejected_leads", []) + extra.get("rejected_leads", [])
    cards = {c["id"]: c for c in data["cards"]}
    encs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(kg, "encodings", "*.json")))]
    refs = {}
    for e in encs:
        s = {c["id"] for c in e["contributions"]}
        for k in ("claims", "limitations", "questions"): s.update(x["id"] for x in e[k])
        refs[e["paper_id"]] = s
    stmts, errs = load_statements(kg)

    # ---- validate ----
    ids = [s.get("id") for s in stmts]
    errs += [f"duplicate statement id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for s in stmts:
        w = f"{s.get('_file')} {s.get('id')}"
        for f_ in ("id", "kind", "statement", "status"):
            if not s.get(f_): errs.append(f"{w}: missing {f_}")
        if s.get("kind") not in KINDS: errs.append(f"{w}: kind {s.get('kind')!r} not in {sorted(KINDS)}")
        if s.get("status") not in STATUSES: errs.append(f"{w}: status {s.get('status')!r} not in {sorted(STATUSES)}")
        errs += [f"{w}: depends_on unknown {d}" for d in s.get("depends_on", []) if d not in ids]
        L = s.get("links", {})
        errs += [f"{w}: setup term {t} not in vocab" for t in L.get("setup", []) if t not in vids]
        errs += [f"{w}: unknown card {c}" for c in L.get("cards", []) if c not in cards]
        errs += [f"{w}: unknown anchor {a.get('paper')}:{a.get('ref')}" for a in L.get("anchors", [])
                 if a.get("ref") not in refs.get(a.get("paper"), set())]
        if s.get("status") == "superseded" and s.get("superseded_by") not in ids:
            errs.append(f"{w}: superseded with no known superseded_by")
    if errs:
        print("STATEMENT ERRORS:\n  " + "\n  ".join(errs)); sys.exit(1)

    # ---- card status ----
    by_card = defaultdict(list)
    for s in stmts:
        for c in s.get("links", {}).get("cards", []): by_card[c].append(s)
    rows, counts = [], defaultdict(int)
    for cid, c in cards.items():
        st = c.get("setup", {}); prog = c.get("progress") or {}
        relax = list(st.get("relaxes", [])); keep = [a for a in st.get("assumptions", []) if a not in relax]
        need = ([st["estimand"]] if st.get("estimand") else []) + keep
        linked = by_card.get(cid, [])
        live = [s for s in linked if s["status"] != "superseded"]
        status, answer, why = "open", None, ""
        full = [s for s in live if s["status"] in SETTLED and s["kind"] != "challenge"
                and covers(s["links"].get("setup", []), need + relax, vocab)]
        refuted = [s for s in live if s["status"] in SETTLED and s["kind"] == "challenge"]
        part = [s for s in live if s["status"] in SETTLED and s not in full and s not in refuted]
        going = [s for s in live if s["status"] in ("open", "in_progress", "disputed")]
        if prog.get("merged_into") or prog.get("superseded_by"):
            status, why = "superseded", f"merged into {prog.get('merged_into') or prog.get('superseded_by')}"
        elif linked and not live:
            status, why = "superseded", "every linked statement is superseded"
        elif full:
            status, answer, why = "closed", "proved", "settled statement with the card's setup: " + ", ".join(s["id"] for s in full)
        elif refuted:
            status, answer, why = "closed", "refuted", "settled challenge: " + ", ".join(s["id"] for s in refuted)
        elif part:
            status, why = "partly_answered", "settled statement with a different setup: " + ", ".join(s["id"] for s in part)
        elif going or prog:
            status, why = "in_progress", ("open statements: " + ", ".join(s["id"] for s in going)) if going else "card has progress notes"
        counts[status] += 1
        rows.append(dict(id=cid, status=status, answer=answer, why=why,
                         statements=[dict(id=s["id"], kind=s["kind"], status=s["status"], scale=ENC_SCALE.get(s["status"])) for s in linked]))
    json.dump(dict(counts=dict(counts), statements=len(stmts), cards=rows), open(os.path.join(kg, "card_progress.json"), "w"), indent=1, ensure_ascii=False)

    # ---- reopened parked leads ----
    def matches(s, r, leads):
        L = s.get("links", {}); setup = set(L.get("setup", []))
        an = {(a["paper"], a["ref"]) for a in L.get("anchors", [])}
        if an & {(a["paper"], a["ref"]) for a in r.get("anchors", [])}: return "anchor"
        if r.get("setup") and covers(setup, r["setup"], vocab): return "setup"
        for k in leads:
            t = lead_terms(k)
            if len(t) >= 2 and covers(setup, t, vocab): return f"lead {k}"
        return None
    canon = None
    gp = os.path.join(kg, "graph.json")
    if os.path.exists(gp):
        canon = gapcards.key_resolver(json.load(open(gp))["ranked"])
    reopened = []
    for i, d in enumerate(data.get("rejected_leads", [])):
        r = d.get("reopen") or {}
        kind = r.get("kind")
        if kind in (None, "never", "rule_change"): continue
        leads = [(canon(k) if canon else None) or k for k in d["leads"]]
        hits = []
        for s in stmts:
            if s["status"] == "superseded": continue
            ok = {"statement": s["status"] in SETTLED, "new_card": s["status"] in SETTLED, "restatement": s["status"] in SETTLED,
                  "refutation": s["kind"] == "challenge" or s["status"] in ("refuted", "disputed"),
                  "public_data": s["kind"] == "data" and s["status"] == "checked",
                  "data": s["kind"] == "data" and s["status"] == "checked"}.get(kind, False)
            how = ok and matches(s, r, leads)
            if how: hits.append(dict(statement=s["id"], match=how))
        if hits:
            reopened.append(dict(entry=i, reason=d["reason"], note=d["note"], reopen=r, leads=d["leads"], by=hits))
    json.dump(reopened, open(os.path.join(kg, "reopened_leads.json"), "w"), indent=1, ensure_ascii=False)

    # ---- papers that may already answer a card ----
    dates = {}
    qp = os.path.join(kg, "..", "data", "queue.json")
    if os.path.exists(qp):
        dates = {p["paper_id"]: p.get("date") or "" for p in json.load(open(qp))["papers"]}
    mba, skipped = {}, 0
    for cid, c in cards.items():
        st = c.get("setup", {}); relax = list(st.get("relaxes", [])); trans = list(st.get("transfers", []))
        if not (relax or trans): skipped += 1; continue
        keep = [a for a in st.get("assumptions", []) if a not in relax]
        anchored = {a["paper"] for a in c.get("anchors", [])}
        hits = []
        for e in encs:
            if e["paper_id"] in anchored: continue
            for k in e["contributions"]:
                if st.get("estimand") and st["estimand"] not in k.get("estimands", []): continue
                if not covers(k.get("assumptions", []) + k.get("relaxes", []), keep, vocab): continue
                if relax and not covers(k.get("relaxes", []), relax, vocab): continue
                if trans and not covers(k.get("methods", []), trans, vocab): continue
                hits.append(dict(paper=e["paper_id"], contribution=k["id"], text=k["text"], date=dates.get(e["paper_id"], "")))
        if hits:
            mba[cid] = sorted(hits, key=lambda h: h["date"], reverse=True)
    json.dump(dict(note="Candidates for a novelty re-check, not findings: the paper's own contribution shares the card's "
                        "estimand and kept assumptions and relaxes the same assumption (or uses the transferred method). "
                        f"Cards with neither relaxes nor transfers are skipped ({skipped}).", cards=mba),
              open(os.path.join(kg, "may_be_answered.json"), "w"), indent=1, ensure_ascii=False)

    # ---- statement nodes in graph.json ----
    if os.path.exists(gp):
        g = json.load(open(gp))
        g["nodes"] = [n for n in g["nodes"] if n["type"] != "statement"]
        g["edges"] = [e for e in g["edges"] if not e["source"].startswith("statement:")]
        nid = {n["id"] for n in g["nodes"]}
        typ = {vn: t for vn, t in [("error_source", "problem"), ("structure", "structure"), ("regime", "regime"), ("method", "method"),
                                   ("assumption", "assumption"), ("estimand", "estimand"), ("property", "property")]}
        term_node = {t["id"]: f"{typ[vn]}:{t['id']}" for vn, ts in vocab["vocabularies"].items() for t in ts}
        prefix = {"C": "contribution", "CL": "claim", "L": "limitation", "Q": "question"}
        for s in stmts:
            sid = "statement:" + s["id"]
            g["nodes"].append(dict(id=sid, type="statement", label=s.get("plain") or s["statement"], kind=s["kind"],
                                   status=s["status"], scale=ENC_SCALE.get(s["status"]), cards=s.get("links", {}).get("cards", [])))
            for d in s.get("depends_on", []): g["edges"].append(dict(source=sid, relation="depends_on", target="statement:" + d))
            for t in s.get("links", {}).get("setup", []):
                if term_node.get(t) in nid: g["edges"].append(dict(source=sid, relation="in_setup", target=term_node[t]))
            for a in s.get("links", {}).get("anchors", []):
                p_ = next((v for k_, v in sorted(prefix.items(), key=lambda x: -len(x[0])) if a["ref"].startswith(k_) and a["ref"][len(k_):].isdigit()), None)
                tgt = f"{p_}:{a['paper']}:{a['ref']}" if p_ else "paper:" + a["paper"]
                if tgt in nid: g["edges"].append(dict(source=sid, relation="anchored_in", target=tgt))
            if s.get("superseded_by"): g["edges"].append(dict(source=sid, relation="superseded_by", target="statement:" + s["superseded_by"]))
        g.setdefault("stats", {})["statements"] = len(stmts)
        json.dump(g, open(gp, "w"), indent=1, ensure_ascii=False)

    print(json.dumps(dict(statements=len(stmts), card_status=dict(counts), reopened_lead_entries=len(reopened),
                          cards_with_possible_answers=len(mba)), indent=1))


if __name__ == "__main__":
    main()
