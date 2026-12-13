"""Write a reading record and an encoding from one compact JSON spec, validating vocabulary IDs.

Usage: python ingest.py spec.json [spec2.json ...]
Spec: {"meta": {front-matter fields}, "sections": {section title: text}, "enc": {short, contributions, claims, limitations, questions}}
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RR = os.path.join(os.path.dirname(HERE), "reading_records")
SECTIONS = ["Research question", "Setup and estimand", "Data", "Methods", "Assumptions (as stated or clearly required)",
            "Evaluation design", "Key results (with numbers)", "Stated limitations", "Stated future work",
            "Claims and support", "Reader notes"]


def vocab_ids():
    v = json.load(open(os.path.join(HERE, "vocab.json")))["vocabularies"]
    out = {}
    def walk(ts):
        for t in ts:
            out[t["id"]] = t.get("status", "active"); walk(t.get("children", []))
    for ts in v.values():
        walk(ts)
    return out


def check(enc, ids):
    bad = []
    def need(xs, where):
        for x in xs:
            if x not in ids or ids[x] in ("merged", "split"):
                bad.append(f"{where}: {x}")
    for c in enc["contributions"]:
        for k in ("error_source", "structure", "regime", "methods", "estimands", "assumptions", "relaxes"):
            need(c.get(k, []), f"{c['id']}.{k}")
    for c in enc["claims"]:
        need(c.get("properties", []), f"{c['id']}.properties")
    for l in enc["limitations"]:
        need(l.get("concerns", []), f"{l['id']}.concerns")
        if not l.get("concerns"): bad.append(f"{l['id']}: no tag")
    for q in enc["questions"]:
        for k in ("structure", "error_source", "uses", "proves", "relaxes", "targets"):
            need(q.get(k, []), f"{q['id']}.{k}")
        if not any(q.get(k) for k in ("uses", "proves", "relaxes", "targets")): bad.append(f"{q['id']}: no tag")
    return bad


def main(paths):
    ids = vocab_ids()
    for p in paths:
        s = json.load(open(p))
        m, enc = s["meta"], s["enc"]
        pid = m["paper_id"]
        bad = check(enc, ids)
        if bad:
            print(f"{pid}: REFUSED unknown/retired tags:", "; ".join(bad)); continue
        fm = ["---"] + [f"{k}: {json.dumps(v) if isinstance(v, list) else v}" for k, v in m.items()] + ["record_version: 1", "---", ""]
        body = []
        for t in SECTIONS:
            v = s["sections"].get(t, "Not reported.")
            if isinstance(v, list):  # same rendering as specgen.spec
                v = "\n".join("- " + x for x in v)
            body += [f"## {t}", v, ""]
        open(os.path.join(RR, f"{pid}.md"), "w").write("\n".join(fm + body))
        e = {"paper_id": pid, "doi": m["doi"], "short": enc["short"], "reading_record": f"claude/reading_records/{pid}.md",
             "encoded_with_vocab": json.load(open(os.path.join(HERE, "vocab.json")))["version"]}
        e.update({k: enc[k] for k in ("contributions", "claims", "limitations", "questions")})
        json.dump(e, open(os.path.join(HERE, "encodings", f"{pid}.json"), "w"), indent=1, ensure_ascii=False)
        print(f"{pid}: ok ({len(enc['questions'])} questions)")


if __name__ == "__main__":
    main(sys.argv[1:])
