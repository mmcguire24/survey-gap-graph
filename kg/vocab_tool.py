"""Vocabulary governance for the concept graph.

Subcommands
  add    VOCAB ID LABEL --definition D --nearest a,b --distinct "test" --introduced-by PID
         [--parent P (error_source, method, assumption)] [--alias x] [--bad-fit "PID: why existing values fit badly"]
         [--not-combination "why this is not a mix of existing values"]
         Facet (structure, regime) and error_source additions REQUIRE --bad-fit and --not-combination.
         New terms enter as 'provisional'.
  merge  VOCAB OLD INTO --reason R        old term -> status merged, merged_into INTO; label kept as alias
  split  VOCAB OLD NEW1,NEW2 --reason R   old term -> status split; tags on OLD enter the re-tag queue
  review --papers N                       promote provisional terms used by 2+ papers; record review date
"""
import json, os, sys, argparse, datetime, glob
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
VP = os.path.join(HERE, "vocab.json")
STRICT = {"structure", "regime", "error_source"}
TREES = {"error_source", "method", "assumption"}  # vocabularies whose terms may name a parent (assumption since 2026-12-13)
TODAY = datetime.date.today().isoformat()

def load(): return json.load(open(VP))
def save(v): json.dump(v, open(VP, "w"), indent=1, ensure_ascii=False)
def norm(s): return " ".join(s.lower().replace("/", " ").replace("-", " ").split())
def find(v, vocab, k): return next((t for t in v["vocabularies"][vocab] if t["id"] == k), None)

def add(a):
    v = load(); terms = v["vocabularies"][a.vocab]
    if find(v, a.vocab, a.id): sys.exit(f"REFUSED: id {a.id} exists")
    for t in terms:
        if norm(a.label) in {norm(t["label"])} | {norm(x) for x in t.get("aliases", [])}:
            sys.exit(f"REFUSED: label matches existing term {t['id']} ({t['label']}); use it or add an alias")
    near = [x for x in (a.nearest or "").split(",") if x]
    if not near or not a.distinct: sys.exit("REFUSED: name the nearest existing term(s) and give a one-line distinctness test")
    for x in near:
        if not find(v, a.vocab, x): sys.exit(f"REFUSED: nearest term {x} not in {a.vocab}")
    if a.vocab in STRICT and not (a.bad_fit and a.not_combination):
        sys.exit(f"REFUSED: {a.vocab} additions need --bad-fit and --not-combination")
    if a.parent and a.vocab not in TREES: sys.exit(f"REFUSED: {a.vocab} terms have no parent")
    if a.vocab in TREES and a.parent and not find(v, a.vocab, a.parent):
        sys.exit(f"REFUSED: parent {a.parent} not found")
    t = dict(id=a.id, label=a.label, definition=a.definition, introduced_by=a.introduced_by, date=TODAY,
             status="provisional", merged_into=None, aliases=a.alias or [],
             audit=dict(kind="addition", nearest=near, distinctness_test=a.distinct,
                        bad_fit=a.bad_fit, not_combination=a.not_combination))
    if a.vocab in TREES and (a.parent or a.vocab != "assumption"): t["parent"] = a.parent
    if a.vocab == "property": t["provable"] = bool(a.provable)
    terms.append(t); v.setdefault("log", []).append(dict(date=TODAY, action="add", vocab=a.vocab, id=a.id, by=a.introduced_by))
    save(v); print(f"added provisional {a.vocab}:{a.id}")

def merge(a):
    v = load(); old, into = find(v, a.vocab, a.old), find(v, a.vocab, a.into)
    if not old or not into: sys.exit("REFUSED: unknown term")
    old.update(status="merged", merged_into=into["id"])
    into.setdefault("aliases", []).append(old["label"])
    v.setdefault("log", []).append(dict(date=TODAY, action="merge", vocab=a.vocab, id=a.old, into=a.into, reason=a.reason))
    save(v); print(f"merged {a.old} -> {a.into}")

def split(a):
    v = load(); old = find(v, a.vocab, a.old)
    news = a.new.split(",")
    if not old or not all(find(v, a.vocab, n) for n in news): sys.exit("REFUSED: add the new terms first, then split")
    old.update(status="split", split_into=news)
    v.setdefault("log", []).append(dict(date=TODAY, action="split", vocab=a.vocab, id=a.old, into=news, reason=a.reason))
    save(v); print(f"split {a.old} -> {news}; run build.py to see the re-tag queue")

def review(a):
    v = load(); use = defaultdict(set)
    keymap = {"error_source": ["error_source"], "structure": ["structure"], "regime": ["regime"], "method": ["methods", "uses"],
              "assumption": ["assumptions", "relaxes"], "estimand": ["estimands", "targets"], "property": ["proves"]}
    for f in glob.glob(os.path.join(HERE, "encodings", "*.json")):
        e = json.load(open(f)); pid = e["paper_id"]
        for blk in e["contributions"] + e["questions"]:
            for vn, keys in keymap.items():
                for k in keys:
                    for x in blk.get(k, []): use[(vn, x)].add(pid)
        for c in e["claims"]:
            for x in c["properties"]: use[("property", x)].add(pid)
        for l in e["limitations"]:
            for x in l["concerns"]: use[("assumption" if x.startswith("A.") else "property", x)].add(pid)
    promoted = []
    for vn, ts in v["vocabularies"].items():
        for t in ts:
            if t["status"] == "provisional" and len(use[(vn, t["id"])]) >= 2:
                t["status"] = "active"; promoted.append(f"{vn}:{t['id']}")
    v["last_review"] = dict(date=TODAY, papers_at_review=a.papers, note=f"promoted {len(promoted)}")
    v.setdefault("log", []).append(dict(date=TODAY, action="review", papers=a.papers, promoted=promoted))
    save(v); print("promoted:", promoted or "none")

p = argparse.ArgumentParser(); sp = p.add_subparsers(dest="cmd", required=True)
x = sp.add_parser("add"); x.add_argument("vocab"); x.add_argument("id"); x.add_argument("label")
x.add_argument("--definition", required=True); x.add_argument("--nearest"); x.add_argument("--distinct")
x.add_argument("--introduced-by", required=True); x.add_argument("--parent"); x.add_argument("--alias", action="append")
x.add_argument("--bad-fit"); x.add_argument("--not-combination"); x.add_argument("--provable", action="store_true")
x = sp.add_parser("merge"); x.add_argument("vocab"); x.add_argument("old"); x.add_argument("into"); x.add_argument("--reason", required=True)
x = sp.add_parser("split"); x.add_argument("vocab"); x.add_argument("old"); x.add_argument("new"); x.add_argument("--reason", required=True)
x = sp.add_parser("review"); x.add_argument("--papers", type=int, required=True)
a = p.parse_args(); {"add": add, "merge": merge, "split": split, "review": review}[a.cmd](a)
