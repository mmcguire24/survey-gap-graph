"""Concept graph build v0.6.

Inputs : vocab.json (vocabularies + governance), encodings/*.json (one per paper)
Outputs: graph.json (nodes, edges, gaps, ranked candidates, impact hubs)
         vocab_report.md (vocabulary health: provisional terms, single-paper terms,
                          always-co-occurring pairs, retired-term use, re-tag queue)
Usage  : python3 build.py [outdir]

v0.6 (claims-graph readiness):
  - every gap and ranked row carries an id-based `key` (term and node ids, stable across label edits and term
    splits) next to the old label `label_key`; `alt_label_keys` lists keys built from term aliases, so card files
    written against an older label still match (gapcards.py accepts all three).
  - assumption terms form a tree (`parent`), like error sources and methods; tags are used as given (no parent expansion).
  - contributions may carry `relaxes` (assumption ids the paper's own result drops) and `relative_to` (what it relaxes
    them relative to). G2/G3 report `relaxed_in_literature` (papers whose contributions relax the term) next to
    `relaxed_by` (any relaxation, proposed questions included).
  - G9 untried assumption pair: two assumptions assumed together in 2+ contributions from different papers, each
    relaxed on its own by some contribution, never relaxed together. Pairs only.
"""
import json, glob, os, sys, itertools
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
os.makedirs(OUT, exist_ok=True)
vocab = json.load(open(os.path.join(HERE, "vocab.json")))
encs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "encodings", "*.json")))]
V = vocab["vocabularies"]
TREES = {"error_source", "method", "assumption"}
T = {name: {t["id"]: t for t in terms} for name, terms in V.items()}  # vocab -> id -> term
NODE_TYPE = {"error_source": "problem", "structure": "structure", "regime": "regime", "method": "method",
             "assumption": "assumption", "estimand": "estimand", "property": "property"}
GENERIC = {"method:EVAL.simulation", "method:EVAL.descriptive", "property:P.generalizability", "method:TEST.classical"}
PROVABLE = {t["id"] for t in V["property"] if t.get("provable")}

errors, warnings, retag = [], [], defaultdict(list)
usage = defaultdict(set)  # (vocab, id) -> papers

def resolve(vname, k, pid, where):
    """Map a tag to an active/provisional term; follow merges; queue splits for re-tagging."""
    t = T[vname].get(k)
    if t is None:
        errors.append(f"{pid} {where}: '{k}' is not a {vname} term"); return None
    seen = set()
    while t["status"] == "merged":
        if t["id"] in seen: errors.append(f"merge loop at {k}"); return None
        seen.add(t["id"]); warnings.append(f"{pid} {where}: '{t['id']}' merged into '{t['merged_into']}'")
        t = T[vname][t["merged_into"]]
    if t["status"] == "split":
        retag[t["id"]].append(f"{pid} {where}"); return None
    usage[(vname, t["id"])].add(pid)
    return t["id"]

def ancestors(vname, k):
    out = []
    while k:
        out.append(k); k = T[vname][k].get("parent")
    return out

# ---------------- Build graph ----------------
nodes, edges = {}, []
def N(i, typ, label, **kw): nodes.setdefault(i, dict(id=i, type=typ, label=label, **kw))
def E(s, r, t): edges.append(dict(source=s, relation=r, target=t))
def vid(vname, k): return f"{NODE_TYPE[vname]}:{k}"
for vname, terms in V.items():
    for t in terms:
        if t["status"] in ("active", "provisional"):
            extra = {"provable": t["provable"]} if vname == "property" else {}
            N(vid(vname, t["id"]), NODE_TYPE[vname], t["label"], status=t["status"], **extra)
            if vname in TREES and t.get("parent"): E(vid(vname, t["id"]), "is_a", vid(vname, t["parent"]))

P = {}  # pid -> resolved summary used by rules
for enc in encs:
    pid = enc["paper_id"]; P[pid] = dict(short=enc["short"], methods=set(), est=set(), ass=set(), struct=set(),
                                           err=set(), lim_targets=set(), contributions=[], questions=[])
    N("paper:" + pid, "paper", enc["short"], reading_record=enc.get("reading_record"))
    for c in enc["contributions"]:
        cid = f"contribution:{pid}:{c['id']}"; N(cid, "contribution", c["text"]); E("paper:" + pid, "makes", cid)
        if c.get("relative_to"): nodes[cid]["relative_to"] = list(c["relative_to"])
        cs = dict(struct=set(), err=set(), assumes=set(), relaxes=set())
        for vname, rel, key in [("error_source", "addresses", "error_source"), ("structure", "has_structure", "structure"),
                                ("regime", "in_regime", "regime"), ("method", "uses_method", "methods"),
                                ("estimand", "targets", "estimands"), ("assumption", "assumes", "assumptions"),
                                ("assumption", "relaxes", "relaxes")]:
            for k in c.get(key, []):
                r = resolve(vname, k, pid, c["id"])
                if r:
                    E(cid, rel, vid(vname, r))
                    {"methods": P[pid]["methods"], "estimands": P[pid]["est"], "assumptions": P[pid]["ass"]}.get(key, set()).add(r)
                    if key == "structure": cs["struct"].add(r)
                    if key == "error_source": cs["err"].add(r)
                    if key == "assumptions": cs["assumes"].add(r)
                    if key == "relaxes": cs["relaxes"].add(r)
        if cs["relaxes"] and not c.get("relative_to"):
            warnings.append(f"{pid} {c['id']}: contribution relaxes {sorted(cs['relaxes'])} with no relative_to")
        for d in c.get("datasets", []): N("dataset:" + d, "dataset", d); E(cid, "uses_dataset", "dataset:" + d)
        P[pid]["contributions"].append((c["text"], cs))
        P[pid]["err"] |= cs["err"]
    for cl in enc["claims"]:
        i = f"claim:{pid}:{cl['id']}"; N(i, "claim", cl["text"], evidence=cl["evidence"], status=cl["status"])
        E(f"contribution:{pid}:{cl['contribution']}", "claims", i)
        if cl["status"] not in {"proven", "simulated", "empirical", "asserted"} or not cl["properties"]:
            errors.append(f"{pid} {cl['id']}: bad claim status or no property")
        for k in cl["properties"]:
            r = resolve("property", k, pid, cl["id"])
            if r: E(i, "asserts_property", vid("property", r))
    for li in enc["limitations"]:
        i = f"limitation:{pid}:{li['id']}"; N(i, "limitation", li["text"]); E(f"contribution:{pid}:{li['contribution']}", "has_limitation", i)
        if not li["concerns"]: errors.append(f"{pid} {li['id']}: untagged limitation")
        for k in li["concerns"]:
            vname = "assumption" if k.startswith("A.") else "property"
            r = resolve(vname, k, pid, li["id"])
            if r: E(i, "concerns", vid(vname, r)); P[pid]["lim_targets"].add(r)
    for q in enc["questions"]:
        i = f"question:{pid}:{q['id']}"; N(i, "question", q["text"]); E(i, "inspired_by", "paper:" + pid)
        if not any(q.get(k) for k in ("uses", "proves", "relaxes", "targets", "tests", "resolves")):
            errors.append(f"{pid} {q['id']}: untagged question")
        qs = dict(struct=set(), err=set(), uses=set(), proves=set(), relaxes=set(), uses_ordered=list(q.get("uses", [])))
        for vname, rel, key in [("method", "uses_method", "uses"), ("property", "proves_property", "proves"),
                                ("assumption", "relaxes", "relaxes"), ("estimand", "targets", "targets"),
                                ("structure", "has_structure", "structure"), ("error_source", "addresses", "error_source")]:
            for k in q.get(key, []):
                r = resolve(vname, k, pid, q["id"])
                if r:
                    E(i, rel, vid(vname, r))
                    slot = {"uses": "uses", "proves": "proves", "relaxes": "relaxes", "structure": "struct", "error_source": "err"}.get(key)
                    if slot: qs[slot].add(r)
                    if key == "uses": P[pid]["methods"].add(r)
                    if key == "targets": P[pid]["est"].add(r)
                    if key == "relaxes": P[pid]["ass"].add(r)
        for x in q.get("tests", []): E(i, "tests_claim", f"claim:{pid}:{x}")
        for x in q.get("resolves", []): E(i, "resolves", f"limitation:{pid}:{x}")
        if not qs["err"]: qs["err"] = set(P[pid]["err"])
        P[pid]["questions"].append((i, q["text"], qs))

if errors:
    print("BUILD ERRORS:\n  " + "\n  ".join(errors)); sys.exit(1)

# ---------------- Gap rules ----------------
def paper_of(n): return n.split(":")[1] if n.count(":") >= 2 else None
out_e, in_e = defaultdict(list), defaultdict(list)
for e in edges: out_e[e["source"]].append(e); in_e[e["target"]].append(e)
gaps = []
S = lambda pid: P[pid]["short"]
# ---- v0.5 rules: candidates are clusters, not pairs ----
GENERIC |= {"property:P.validity", "method:EST.model.glm", "structure:S.descriptive"}
def S_(pid): return P[pid]["short"]
qnodes = [i for i, n in nodes.items() if n["type"] == "question"]
def qset(i, rel): return {e["target"] for e in out_e[i] if e["relation"] == rel and e["target"] not in GENERIC}
# G1 uncovered unproven provable claims
for i, n in nodes.items():
    if n["type"] == "claim" and n["status"] != "proven" and not any(e["relation"] == "tests_claim" for e in in_e[i]):
        props = [e["target"].split(":")[1] for e in out_e[i] if e["relation"] == "asserts_property"]
        if any(p in PROVABLE for p in props):
            gaps.append(dict(rule="G1 untested provable claim", subject=n["label"], papers=[S_(paper_of(i))], evidence=n["evidence"],
                             key=f"G1|{i}"))
# G2 assumptions assumed by 2+ papers and relaxed by none; G3 shared assumptions with relaxation in only some papers
assumed, relaxed, relaxed_lit = defaultdict(set), defaultdict(set), defaultdict(set)
for e in edges:
    if e["relation"] == "assumes": assumed[e["target"]].add(paper_of(e["source"]))
    if e["relation"] == "relaxes":
        relaxed[e["target"]].add(paper_of(e["source"]))
        if e["source"].startswith("contribution:"): relaxed_lit[e["target"]].add(paper_of(e["source"]))
for a_ in set(assumed) | set(relaxed):
    ps = assumed[a_] | relaxed[a_]
    if len(ps) < 2: continue
    rule = "G2 shared assumption never relaxed" if not relaxed[a_] else "G3 shared assumption, partly relaxed"
    gaps.append(dict(rule=rule, subject=nodes[a_]["label"], papers=sorted(S_(p) for p in ps),
                     assumed_by=sorted(S_(p) for p in assumed[a_]), relaxed_by=sorted(S_(p) for p in relaxed[a_]),
                     relaxed_in_literature=sorted(S_(p) for p in relaxed_lit[a_]), key=f"{rule[:2]}|{a_}"))
# G5 shared limitation (specific terms only)
lim = defaultdict(set)
for e in edges:
    if e["relation"] == "concerns" and e["target"] not in GENERIC: lim[e["target"]].add(paper_of(e["source"]))
for t, ps in lim.items():
    if len(ps) >= 3:
        gaps.append(dict(rule="G5 shared limitation", subject=nodes[t]["label"], papers=sorted(S_(p) for p in ps), key=f"G5|{t}"))
# G6 converging-question clusters: questions from 3+ papers sharing a specific method or proved property
by_term = defaultdict(set)
for q in qnodes:
    for t in qset(q, "uses_method") | qset(q, "proves_property"): by_term[t].add(q)
for t, qs in by_term.items():
    ps = {paper_of(q) for q in qs}
    if len(ps) >= 3:
        gaps.append(dict(rule="G6 converging cluster", subject=nodes[t]["label"], papers=sorted(S_(p) for p in ps),
                         questions=sorted(f"{S_(paper_of(q))}: {nodes[q]['label']}" for q in qs), key=f"G6|{t}"))
# G7 structure analogy clusters: one per structure value spanning 2+ error-source branches
def branch(k):
    anc = ancestors("error_source", k); return anc[-2] if len(anc) > 1 else anc[-1]
span = defaultdict(lambda: defaultdict(set))  # structure -> branch -> papers
for pid in P:
    for _, cs in P[pid]["contributions"]:
        for st in cs["struct"]:
            for e_ in cs["err"]: span[st][branch(e_)].add(pid)
    for _, _, qs in P[pid]["questions"]:
        for st in qs["struct"]:
            for e_ in qs["err"]: span[st][branch(e_)].add(pid)
for st, br in span.items():
    if st == "S.descriptive" or len(br) < 2: continue
    ps = set().union(*br.values())
    gaps.append(dict(rule="G7 structure analogy cluster", subject=T["structure"][st]["label"], papers=sorted(S_(p) for p in ps),
                     branches={T["error_source"][b]["label"]: sorted(S_(p) for p in v) for b, v in br.items()}, key=f"G7|structure:{st}"))
# G4 method transfer, aggregated: question in A uses M to fix X on a survey error source; B has a limitation on X,
# lacks M, shares a structure with A and an error-source branch with A's question. Since batch A8 (vocabulary review at
# 322 papers) source questions must carry a survey error source (not NA), the target must share its branch, and
# P.reporting is never a transfer target: without these, method/property co-occurrence across unrelated papers
# (mostly econometrics papers tagged NA, and template audits) produced most G4 leads and no cards.
def branches(errs): return {branch(e_) for e_ in errs if e_ != "NA"}
paper_br = {pid: branches(P[pid]["err"] | set().union(*[qs["err"] for _, _, qs in P[pid]["questions"]])) for pid in P}
fixes = defaultdict(set)
for pid in P:
    for _, _, qs in P[pid]["questions"]:
        primary = next((m for m in qs["uses_ordered"] if "method:" + m not in GENERIC), None)  # first-listed specific method
        qbr = branches(qs["err"])
        if primary and qbr:
            for x in (qs["proves"] | qs["relaxes"]) - {"P.reporting"}:
                fixes[(primary, x)].add((pid, frozenset(qs["struct"]), frozenset(qbr)))
for (m, x), srcs in fixes.items():
    targets = set()
    for b_ in P:
        if x in P[b_]["lim_targets"] and m not in P[b_]["methods"]:
            bstruct = set().union(*[cs["struct"] for _, cs in P[b_]["contributions"]], *[qs["struct"] for _, _, qs in P[b_]["questions"]])
            if any(st & bstruct and br & paper_br[b_] for a_, st, br in srcs if a_ != b_): targets.add(b_)
    if targets:
        lab = (T["assumption"].get(x) or T["property"].get(x))["label"]
        gaps.append(dict(rule="G4 method transfer", subject=f"{T['method'][m]['label']} for {lab}",
                         papers=sorted({S_(p) for p, _, _ in srcs} | {S_(p) for p in targets}),
                         sources=sorted({S_(p) for p, _, _ in srcs}), targets=sorted(S_(p) for p in targets),
                         key=f"G4|{vid('method', m)}>{vid('assumption' if x in T['assumption'] else 'property', x)}"))
# G8 empty facet cells among well-populated rows and columns (3+ papers each)
cell, rows, cols = defaultdict(set), defaultdict(set), defaultdict(set)
for st, br in span.items():
    for b_, ps in br.items():
        cell[(b_, st)] |= ps; rows[b_] |= ps; cols[st] |= ps
for b_ in rows:
    for st in cols:
        if st == "S.descriptive" or len(rows[b_]) < 3 or len(cols[st]) < 3 or cell.get((b_, st)): continue
        gaps.append(dict(rule="G8 empty facet cell", subject=f"{T['error_source'][b_]['label']} x {T['structure'][st]['label']}",
                         papers=sorted(S_(p) for p in rows[b_] | cols[st]), key=f"G8|{vid('error_source', b_)} x {vid('structure', st)}"))
# G9 untried assumption pair (pairs only; tags as given, no parent expansion)
co_ass, relaxed_c, both_relaxed, proposed = defaultdict(set), defaultdict(set), set(), defaultdict(set)
for pid in P:
    for _, cs in P[pid]["contributions"]:
        for a_, b_ in itertools.combinations(sorted(cs["assumes"]), 2): co_ass[(a_, b_)].add(pid)
        for a_ in cs["relaxes"]: relaxed_c[a_].add(pid)
        for a_, b_ in itertools.combinations(sorted(cs["relaxes"]), 2): both_relaxed.add((a_, b_))
    for _, _, qs in P[pid]["questions"]:
        for a_, b_ in itertools.combinations(sorted(qs["relaxes"]), 2): proposed[(a_, b_)].add(pid)
for (a_, b_), ps in sorted(co_ass.items()):
    if len(ps) < 2 or not relaxed_c[a_] or not relaxed_c[b_] or (a_, b_) in both_relaxed: continue
    la, lb = T["assumption"][a_]["label"], T["assumption"][b_]["label"]
    gaps.append(dict(rule="G9 untried assumption pair", subject=f"{la} + {lb}",
                     papers=sorted(S_(p) for p in ps | relaxed_c[a_] | relaxed_c[b_]),
                     assumed_together_by=sorted(S_(p) for p in ps),
                     relaxed_alone_by={la: sorted(S_(p) for p in relaxed_c[a_]), lb: sorted(S_(p) for p in relaxed_c[b_])},
                     proposed_by=sorted(S_(p) for p in proposed[(a_, b_)]),
                     key=f"G9|{vid('assumption', a_)}+{vid('assumption', b_)}"))

# ---------------- Scoring + impact ----------------
W = {"G1": 1.0, "G6": 1.0, "G4": 0.8, "G3": 0.8, "G9": 0.8, "G5": 0.7, "G2": 0.6, "G8": 0.5}
def score(g):
    if g["rule"].startswith("G8"):
        r_, c_ = g["subject"].split(" x ")
        rk = next(k for k in rows if T["error_source"][k]["label"] == r_); ck = next(k for k in cols if T["structure"][k]["label"] == c_)
        return round(W["G8"] * min(len(rows[rk]), len(cols[ck])), 2)
    return round(W[g["rule"][:2]] * len(set(g["papers"])), 2)
themes = sorted(({"structure": g["subject"], "papers": len(set(g["papers"])), "branches": g["branches"]} for g in gaps if g["rule"].startswith("G7")),
                key=lambda t: -t["papers"])
# label keys: the pre-v0.6 lead key format (rule code | subject label); alt keys rebuild the label from term aliases
def label_key(rule, subject): return f"{rule.split()[0]}|{subject}"
ALIASES = {}  # node id -> [alias labels]
for vname, terms in V.items():
    for t in terms:
        if t.get("aliases"): ALIASES[vid(vname, t["id"])] = [a for a in t["aliases"] if isinstance(a, str) and a]
def alt_label_keys(g):
    code, k = g["key"].split("|", 1)
    if code in ("G2", "G3", "G5", "G6"):
        return [f"{code}|{a}" for a in ALIASES.get(k, [])]
    if code == "G4":
        m_, x_ = k.split(">")
        ms = [nodes[m_]["label"]] + ALIASES.get(m_, []); xs = [nodes[x_]["label"]] + ALIASES.get(x_, [])
        return [f"G4|{a} for {b}" for a in ms for b in xs][1:]
    return []
for g in gaps:
    g["label_key"] = label_key(g["rule"], g["subject"]); g["alt_label_keys"] = alt_label_keys(g)
ranked = sorted((dict(score=score(g), papers_joined=len(set(g["papers"])), rule=g["rule"], subject=g["subject"],
                      key=g["key"], label_key=g["label_key"], alt_label_keys=g["alt_label_keys"])
                 for g in gaps if not g["rule"].startswith("G7")), key=lambda r: (-r["score"], r["rule"], r["subject"]))
reach = defaultdict(set)
for e in edges:
    for a2, b2 in ((e["source"], e["target"]), (e["target"], e["source"])):
        pa = paper_of(a2)
        if pa and nodes[b2]["type"] in ("structure", "assumption", "property", "method", "problem", "estimand", "regime"):
            reach[b2].add(pa)
impact = sorted(({"node": nodes[k]["label"], "type": nodes[k]["type"], "papers": len(v)} for k, v in reach.items()
                 if len(v) >= 2 and k not in GENERIC), key=lambda r: (-r["papers"], r["node"]))

# ---------------- Vocabulary health report ----------------
n_papers = len(P)
lines = [f"# Vocabulary health report", "", f"Papers encoded: {n_papers}. Last review: {vocab['last_review']['date']} "
         f"at {vocab['last_review']['papers_at_review']} papers. Next review due at "
         f"{vocab['last_review']['papers_at_review'] + vocab['growth_policy']['review_every_n_papers']} papers.", ""]
prov = [(vn, t) for vn, ts in V.items() for t in ts if t["status"] == "provisional"]
lines += ["## Provisional terms", ""] + ([f"- {vn} `{t['id']}` {t['label']} (used by {len(usage[(vn, t['id'])])}; nearest: {', '.join(t['audit'].get('nearest', []))})" for vn, t in prov] or ["- none"]) + [""]
single = [(vn, t) for vn, ts in V.items() for t in ts if t["status"] in ("active", "provisional")
          and len(usage[(vn, t["id"])]) == 1 and not any(c.get("parent") == t["id"] for c in ts)]
lines += ["## Leaf terms used by only one paper (merge candidates at review)", "", f"{len(single)} terms.", ""]
lines += [f"- {vn} `{t['id']}` {t['label']}" for vn, t in single] + [""]
unused = [(vn, t) for vn, ts in V.items() for t in ts if t["status"] in ("active", "provisional")
          and not usage[(vn, t["id"])] and not any(c.get("parent") == t["id"] for c in ts)]
lines += ["## Leaf terms never used", ""] + ([f"- {vn} `{t['id']}` {t['label']}" for vn, t in unused] or ["- none"]) + [""]
co = []
for vn in V:
    used = [(k, ps) for (v2, k), ps in usage.items() if v2 == vn and len(ps) >= 2]
    for (a, pa), (b, pb) in itertools.combinations(used, 2):
        if pa == pb: co.append(f"- {vn}: `{a}` and `{b}` always co-occur ({len(pa)} papers)")
lines += ["## Terms that always co-occur (possible duplicates; 2+ papers)", ""] + (co or ["- none"]) + [""]
lines += ["## Merged-term use (auto-mapped)", ""] + ([f"- {w}" for w in sorted(set(warnings))] or ["- none"]) + [""]
lines += ["## Re-tag queue (tags on split terms)", ""] + ([f"- `{k}`: {', '.join(v)}" for k, v in retag.items()] or ["- none"]) + [""]
open(os.path.join(OUT, "vocab_report.md"), "w").write("\n".join(lines))

stats = dict(papers=n_papers, nodes=len(nodes), edges=len(edges),
             gaps_by_rule={r: sum(g["rule"] == r for g in gaps) for r in sorted({g["rule"] for g in gaps})},
             vocab_terms={vn: sum(t["status"] in ("active", "provisional") for t in ts) for vn, ts in V.items()},
             provisional=len(prov), single_paper_leaf_terms=len(single), retag_queue=sum(map(len, retag.values())))
json.dump(dict(schema_version="0.6", vocab_version=vocab["version"], stats=stats, nodes=list(nodes.values()), edges=edges,
               gaps=gaps, ranked=ranked, themes=themes, impact=impact), open(os.path.join(OUT, "graph.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(stats, indent=1))
