"""Write the prior work found so far into the claims graph as statements, linked to the claims they bear on.

    python fields/list_experiments/pipeline/prior_work/make_prior_work.py          # writes kg/statements/prior_work/
    python .../make_prior_work.py --check                                         # exit 1 if the files are stale

Source of truth: registry.json (one entry per work: cite, DOI or URL, what it establishes, how far it was read,
regex patterns for the free-text novelty refs in kg/statements/list_ideas, mechanisms). Each work becomes
kg/statements/prior_work/PW.<key>.json, kind "fact":
  status   checked when someone in these sessions read the work (full text, part, or abstract), with a
           hand_check entry saying how far; open when only its metadata was matched or an agent cited it,
           because then what it establishes is still an agent's claim
  links.bears_on  [{id, relation}] for every list_ideas statement whose novelty refs match the work:
           anticipates (the statement is marked known), partly_anticipates (partly_known), source_of (the
           statement is a fact describing this prior work), related (otherwise)
The pipeline_method statements link the AI-research and formal-graph works from their own side.
Standard library only. Rerun after editing registry.json or adding list_ideas statements.
"""
import argparse, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
OUT = os.path.join(ROOT, "kg", "statements", "prior_work")
IDEAS = os.path.join(ROOT, "kg", "statements", "list_ideas")
DATE = "2026-12-13"
READ = {"full": "full text read", "part": "part read (contents and the relevant sections)", "abstract": "abstract read",
        "metadata": "title, venue, year and DOI matched; not read", "cited": "cited by an agent; not opened in these sessions"}
AREAS = {"list": "list experiments", "rr": "randomized response and indirect questioning", "privacy": "differential privacy",
         "pi": "partial identification", "causal": "causal sensitivity analysis", "meta": "meta-analysis",
         "epi": "epidemiology", "stats": "statistics", "survey": "survey methodology", "review": "reviews",
         "sim": "methods for simulation studies", "ai_research": "AI agents doing research", "formal": "formal statement graphs"}


def relation(s):
    nov = (s.get("novelty") or {}).get("status")
    if s.get("kind") == "fact" and ".prior_" in s["id"]:
        return "source_of"
    return {"known": "anticipates", "partly_known": "partly_anticipates"}.get(nov, "related")


def build():
    reg = json.load(open(os.path.join(HERE, "registry.json")))["works"]
    ideas = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(IDEAS, "*.json")))]
    out = {}
    for w in reg:
        pats = [re.compile(p) for p in w.get("patterns", [])]
        bears = []
        for s in ideas:
            refs = " || ".join((s.get("novelty") or {}).get("refs") or [])
            if pats and any(p.search(refs) for p in pats):
                bears.append(dict(id=s["id"], relation=relation(s)))
        read = w["read"]
        settled = read in ("full", "part", "abstract")
        where = w.get("read_where", "")
        ev = [dict(type="hand_check" if settled else "literature",
                   where=where or "agent citation in kg/statements/list_ideas novelty refs",
                   result=READ[read], date=DATE)]
        ident = w.get("doi") and f"https://doi.org/{w['doi']}" or w.get("url")
        values = {k: w[k] for k in ("doi", "url", "openalex") if w.get(k)}
        values["read"] = read
        s = dict(id=f"PW.{w['key']}", kind="fact",
                 statement=f"{w['cite']}: {w['establishes']}" + (f" Note: {w['note']}" if w.get("note") else ""),
                 plain=f"Prior work in {AREAS.get(w['area'], w['area'])}: {w['cite']}.",
                 values=values, scope=f"Prior work ({AREAS.get(w['area'], w['area'])})", depends_on=[],
                 status="checked" if settled else "open", evidence=ev,
                 novelty=dict(status="not_applicable", refs=[], searched=""),
                 links=dict(setup=[], outside=[ident] if ident else [],
                            field=dict(setup=[], cards=[], anchors=[], leads=[]), bears_on=bears),
                 source=dict(idea="prior-work", files=["fields/list_experiments/pipeline/prior_work/registry.json"],
                             group="pw1", mechanisms=w.get("mechanisms", [])),
                 history=[dict(date=DATE, event="added from the prior-work registry (make_prior_work.py)")])
        out[s["id"]] = s
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    new = build()
    stale = []
    for sid, s in new.items():
        p = os.path.join(OUT, sid + ".json")
        text = json.dumps(s, indent=1, ensure_ascii=False) + "\n"
        if a.check:
            if not os.path.exists(p) or open(p).read() != text:
                stale.append(sid)
        else:
            os.makedirs(OUT, exist_ok=True)
            open(p, "w").write(text)
    extra = [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(OUT, "PW.*.json")) if os.path.basename(f)[:-5] not in new]
    if a.check:
        print(f"prior work: {len(new)} statements, {len(stale)} stale, {len(extra)} not in the registry")
        return 1 if stale or extra else 0
    for x in extra:
        print(f"note: {x} is no longer in the registry; delete its file if that is intended")
    n_links = sum(len(s["links"]["bears_on"]) for s in new.values())
    by = {}
    for s in new.values():
        by[s["status"]] = by.get(s["status"], 0) + 1
    print(f"prior work: wrote {len(new)} statements ({by}), {n_links} links to list-idea claims")
    return 0


if __name__ == "__main__":
    sys.exit(main())
