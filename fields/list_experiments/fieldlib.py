"""Shared loading and checking for the list-experiment field graph (standard library only).

Record format (records/<paper_id>.json; EXAMPLE_record.json shows every field):
  paper_id     corpus id (le-W...); main_id when the paper is also in the broad graph
  short, depth (full | light), kind (methods | applied | review | meta), read_method, source_url, read_date
  lists        one entry per list experiment fielded or reanalysed: topic, country, design (LD.*), features,
               n {control, treatment, total}, estimators (LX.*), estimands (LQ.*), estimate (as printed),
               diagnostics {LT.*: rejected | not_rejected | not_run | not_reported}, data {public, doi, form, where}
  results      one entry per result the paper itself establishes: type, text, designs, estimators, estimands,
               assumes [LA.*], relaxes [{drop, to, relative_to}], diagnostics [LT.* it proposes], status, where
  questions    optional (full reads): text, relaxes, designs, estimands, anchors [result ids], stakes, known
  notes        [reader note] lines
A relaxation `{drop: A, to: B}` means the result replaces assumption A by the weaker B (B must be implied by A, in
the same dimension); `to: null` drops A with nothing in its place. Light records usually have lists and no results.
"""
import glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIAG_VALUES = {"rejected", "not_rejected", "not_run", "not_reported"}
STATUS = {"proven", "simulated", "empirical", "asserted"}


def load_profile(path=None):
    p = json.load(open(path or os.path.join(HERE, "profile.json")))
    p["_by"] = {t["id"]: t for g in ("designs", "estimators", "estimands", "assumptions", "diagnostics") for t in p[g]}
    p["_dims"] = {d["id"]: d for d in p["dimensions"]}
    # weaker(a): every assumption a implies, transitively (a itself excluded)
    imp = {a["id"]: set(a.get("implies", [])) for a in p["assumptions"]}
    def closure(a, seen=None):
        seen = seen if seen is not None else set()
        for b in imp.get(a, ()):
            if b not in seen: seen.add(b); closure(b, seen)
        return seen
    p["_weaker"] = {a: closure(a) for a in imp}
    p["_dim_of"] = {a["id"]: a["dimension"] for a in p["assumptions"]}
    def up(key, rel):
        out = {}
        for t in p[key]:
            s, stack = set(), list(t.get(rel, []))
            while stack:
                x = stack.pop()
                if x not in s: s.add(x); stack += next(u for u in p[key] if u["id"] == x).get(rel, [])
            out[t["id"]] = s
        return out
    p["_base_designs"] = up("designs", "generalizes")      # design -> designs it generalizes (transitively)
    p["_base_estimands"] = up("estimands", "extends")      # estimand -> estimands it extends (transitively)
    return p


def load_corpus(path=None):
    return json.load(open(path or os.path.join(HERE, "corpus.json")))


def load_records(folder=None):
    out = []
    for f in sorted(glob.glob(os.path.join(folder or os.path.join(HERE, "records"), "*.json"))):
        r = json.load(open(f)); r["_file"] = os.path.basename(f); out.append(r)
    return out


def at_least_as_weak(p, a, b):
    """Level a is at least as weak as level b (None = assumption dropped, the weakest)."""
    if a == b or a is None: return True
    if b is None: return False
    return a in p["_weaker"].get(b, set())


def check_profile(p, broad_ids):
    err = []
    for g in ("designs", "estimators", "estimands", "assumptions", "diagnostics"):
        for t in p[g]:
            for b in ([t["broad"]] if isinstance(t.get("broad"), str) else t.get("broad", [])):
                if b not in broad_ids: err.append(f"profile {t['id']}: broad term {b} not in kg/vocab.json")
    for a in p["assumptions"]:
        if a["dimension"] not in p["_dims"]: err.append(f"profile {a['id']}: unknown dimension {a['dimension']}")
        for b in a.get("implies", []):
            if b not in p["_dim_of"]: err.append(f"profile {a['id']}: implies unknown {b}")
            elif p["_dim_of"][b] != a["dimension"]: err.append(f"profile {a['id']}: implies {b} in another dimension")
        if a["id"] in p["_weaker"][a["id"]]: err.append(f"profile {a['id']}: implication cycle")
    for x in p["estimators"]:
        for k in x["designs"] + x["estimands"] + x["assumes"]:
            if k not in p["_by"]: err.append(f"profile {x['id']}: unknown {k}")
    for t in p["diagnostics"]:
        for k in t["tests"]:
            if k not in p["_dim_of"]: err.append(f"profile {t['id']}: tests unknown {k}")
    for d in p["dimensions"]:
        if d["standard"] and p["_dim_of"].get(d["standard"]) != d["id"]: err.append(f"profile dimension {d['id']}: bad standard")
    return err


def check_record(r, p, corpus_ids):
    """Return (errors, warnings) for one record."""
    err, warn = [], []
    pid = r.get("paper_id", "?")
    def need(k, prefix, where):
        if k not in p["_by"] or not k.startswith(prefix): err.append(f"{pid} {where}: '{k}' is not a {prefix}* term")
    if pid not in corpus_ids: err.append(f"{pid}: not in corpus.json")
    if r.get("_file") and r["_file"] != pid + ".json": err.append(f"{pid}: file name {r['_file']} does not match paper_id")
    for k in ("short", "depth", "kind", "read_method", "read_date"):
        if not r.get(k): err.append(f"{pid}: missing {k}")
    if r.get("depth") not in ("full", "light"): err.append(f"{pid}: depth must be full or light")
    if not r.get("lists") and not r.get("results"): err.append(f"{pid}: no lists and no results")
    ids = set()
    for L in r.get("lists", []):
        w = L.get("id", "?"); ids.add(w)
        need(L.get("design", ""), "LD.", w)
        for k in L.get("estimators", []):
            need(k, "LX.", w)
            if k in p["_by"] and L.get("design") not in p["_by"][k]["designs"]:
                warn.append(f"{pid} {w}: estimator {k} is not listed for design {L.get('design')} in the profile")
        for k in L.get("estimands", []): need(k, "LQ.", w)
        for k, v in (L.get("diagnostics") or {}).items():
            need(k, "LT.", w)
            if v not in DIAG_VALUES: err.append(f"{pid} {w}: diagnostic {k} value '{v}' not in {sorted(DIAG_VALUES)}")
        d = L.get("data") or {}
        if d.get("public") not in (True, False, None): err.append(f"{pid} {w}: data.public must be true, false or null")
        if d.get("form") not in p["data_forms"]: err.append(f"{pid} {w}: data.form must be one of {p['data_forms']}")
        if d.get("public") and not (d.get("doi") or d.get("where")): err.append(f"{pid} {w}: public data needs doi or where")
        if "J" not in (L.get("features") or {}): warn.append(f"{pid} {w}: features.J not given")
    for R in r.get("results", []):
        w = R.get("id", "?")
        if w in ids: err.append(f"{pid}: duplicate id {w}")
        ids.add(w)
        if R.get("type") not in p["result_types"]: err.append(f"{pid} {w}: type must be one of {p['result_types']}")
        if R.get("status") not in STATUS: err.append(f"{pid} {w}: status must be one of {sorted(STATUS)}")
        if not R.get("text"): err.append(f"{pid} {w}: no text")
        for k in R.get("designs", []): need(k, "LD.", w)
        for k in R.get("estimators", []): need(k, "LX.", w)
        for k in R.get("estimands", []): need(k, "LQ.", w)
        for k in R.get("diagnostics", []): need(k, "LT.", w)
        for k in R.get("assumes", []): need(k, "LA.", w)
        if not R.get("estimands") and R.get("type") in ("identification", "estimator", "bound"):
            err.append(f"{pid} {w}: an {R['type']} result needs estimands")
        dims = {}
        for k in R.get("assumes", []):
            if k in p["_dim_of"]:
                if p["_dim_of"][k] in dims: warn.append(f"{pid} {w}: two assumptions in dimension {p['_dim_of'][k]} ({dims[p['_dim_of'][k]]}, {k})")
                dims[p["_dim_of"][k]] = k
        for x in R.get("relaxes", []):
            a, b = x.get("drop"), x.get("to")
            need(a or "", "LA.", w)
            if b is not None:
                need(b, "LA.", w)
                if a in p["_weaker"] and b not in p["_weaker"][a]:
                    err.append(f"{pid} {w}: relaxes {a} to {b}, but {a} does not imply {b} (to must be weaker, same dimension)")
            if a in R.get("assumes", []): err.append(f"{pid} {w}: {a} both assumed and relaxed")
            if b is not None and b not in R.get("assumes", []):
                warn.append(f"{pid} {w}: relaxes {a} to {b}; {b} added to assumes")
            if not x.get("relative_to"): err.append(f"{pid} {w}: relaxes {a} with no relative_to")
            if a in p["_dim_of"] and p["_dim_of"][a] in dims and dims[p["_dim_of"][a]] not in (b,):
                err.append(f"{pid} {w}: relaxes {a} but assumes {dims[p['_dim_of'][a]]} in the same dimension")
    for q in r.get("questions", []):
        w = q.get("id", "?")
        for k in q.get("relaxes", []): need(k, "LA.", w)
        for k in q.get("designs", []): need(k, "LD.", w)
        for k in q.get("estimands", []): need(k, "LQ.", w)
        for k in q.get("anchors", []):
            if k not in ids: err.append(f"{pid} {w}: anchor {k} is not a list or result id")
        for k in ("stakes", "known"):
            if not q.get(k): err.append(f"{pid} {w}: question needs {k}")
    return err, warn


def broad_ids():
    v = json.load(open(os.path.join(ROOT, "kg", "vocab.json")))["vocabularies"]
    return {t["id"] for ts in v.values() for t in ts if t["status"] in ("active", "provisional")}
