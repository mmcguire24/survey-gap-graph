"""Check a drafted spec (kg/drafts/<id>.json) before ingest, without an LLM.

Checks: required meta fields, all 11 sections present, 3-5 questions, vocabulary IDs
(same rule as ingest.py), cross-references (claim -> contribution, question resolves/tests
-> existing L/CL ids), and grounding: every number quoted in the draft's sections and
claims must appear in fulltext/<id>.txt. Ungrounded numbers are listed for review.
Questions must carry 'stakes' and 'known'; more than one generic-audit question is a warning.

Usage: python kg/check_draft.py kg/drafts/<id>.json [...]
Exit code 1 if any draft has errors (warnings alone do not fail).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from ingest import SECTIONS, check, vocab_ids  # noqa: E402

META = ["paper_id", "doi", "title", "authors", "journal", "date", "source_url", "source_version", "read_method",
        "gaps_in_reading"]
AUDIT = re.compile(r"multiplicit|holm|bonferroni|benjamini|false discovery|\bTOST\b|equivalence test|minimum detectable|\bMDE\b|power analysis|statistical power|manski|lee bound|lee \(2009\)|recomput", re.I)
NUM = re.compile(r"(?<![\w.])-?\d+(?:[.,]\d+)*(?:\.\d+)?%?")


def numbers(s):
    out = set()
    for m in NUM.findall(s or ""):
        n = m.rstrip("%").replace(",", "")
        if re.fullmatch(r"(19|20)\d\d", n) or re.fullmatch(r"\d", n):   # years and single digits are noise
            continue
        out.add(n)
    return out


def norm_text(t):
    t = re.sub(r"(?<=\d)\s+,\s*(?=\d{3}\b)", "", t)   # PDF splits thousands: "2\n,\n610" -> "2610"
    t = t.replace("−", "-").replace("–", "-").replace(",", "")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(?<![\w)])- (?=\d)", "-", t)   # tables print "− 0.093"; readers write "-0.093"
    return re.sub(r"(\d) ?\. ?(\d)", r"\1.\2", t)   # PDF extraction splits decimals: "0 .35", "2. 37"


def check_one(path, ids):
    s = json.load(open(path))
    err, warn = [], []
    m, sec, enc = s.get("meta", {}), s.get("sections", {}), s.get("enc", {})
    pid = m.get("paper_id", os.path.basename(path)[:-5])
    err += [f"meta missing: {k}" for k in META if k not in m]
    err += [f"section missing: {k}" for k in SECTIONS if not sec.get(k)]
    err += [f"unknown section: {k}" for k in sec if k not in SECTIONS]
    for k in ("short", "contributions", "claims", "limitations", "questions"):
        if k not in enc:
            err.append(f"enc missing: {k}")
    if err:
        return pid, err, warn
    nq = len(enc["questions"])
    if not 3 <= nq <= 5:
        err.append(f"{nq} questions (need 3-5)")
    err += check(enc, ids)
    # rules enforced later by build.py
    for c in enc["claims"]:
        if c.get("status") not in ("proven", "simulated", "empirical", "asserted"):
            err.append(f"{c['id']}: status must be proven / simulated / empirical / asserted")
        if not c.get("properties") or any(not k.startswith("P.") for k in c["properties"]):
            err.append(f"{c['id']}: properties must be non-empty P.* terms")
    for l in enc["limitations"]:
        bad_c = [k for k in l.get("concerns", []) if not k.startswith(("P.", "A."))]
        if bad_c:
            err.append(f"{l['id']}: concerns must be P.* or A.* terms, not {', '.join(bad_c)}")
    for x in enc["contributions"] + enc["questions"]:
        bad_s = [k for k in x.get("structure", []) if not k.startswith("S.")]
        if bad_s:
            err.append(f"{x['id']}: structure must be S.* terms, not {', '.join(bad_s)}")
    # contribution relaxes / relative_to (2026-12-13): assumptions the paper's own result drops, and relative to what
    for c in enc["contributions"]:
        rx = c.get("relaxes", [])
        if any(not k.startswith("A.") for k in rx):
            err.append(f"{c['id']}: relaxes must be A.* terms")
        if set(rx) & set(c.get("assumptions", [])):
            err.append(f"{c['id']}: {sorted(set(rx) & set(c.get('assumptions', [])))} both assumed and relaxed")
        rt = c.get("relative_to", [])
        if not isinstance(rt, list) or any(not isinstance(x, str) or not x.strip() for x in rt):
            err.append(f"{c['id']}: relative_to must be a list of short strings")
        elif rx and not rt:
            warn.append(f"{c['id']}: relaxes with no relative_to (say what the result relaxes the assumption relative to)")
        elif rt and not rx:
            err.append(f"{c['id']}: relative_to given but relaxes is empty")
    cids = {c["id"] for c in enc["contributions"]}
    lids = {l["id"] for l in enc["limitations"]}
    clids = {c["id"] for c in enc["claims"]}
    for x in enc["claims"] + enc["limitations"]:
        if x.get("contribution", "C1") not in cids:
            err.append(f"{x['id']}: contribution {x.get('contribution')} not defined")
    for q in enc["questions"]:
        for r in q.get("resolves", []):
            if r not in lids:
                err.append(f"{q['id']}.resolves: {r} not a limitation")
        for t in q.get("tests", []):
            if t not in clids:
                err.append(f"{q['id']}.tests: {t} not a claim")
    if not any(q.get("resolves") or q.get("tests") for q in enc["questions"]):
        warn.append("no question resolves a limitation or tests a claim (no anchors for gap cards)")
    # question quality (from batch A9 on): each question states its stakes and what is already known,
    # and at most one is a generic audit (multiplicity, TOST, power/MDE, Manski/Lee bounds, table recomputation)
    for q in enc["questions"]:
        for f in ("stakes", "known"):
            if not str(q.get(f, "")).strip():
                err.append(f"{q['id']}: missing '{f}' (one sentence; see Questions in paper-reader.md)")
    audit = [q["id"] for q in enc["questions"] if AUDIT.search(q["text"])]
    if len(audit) > 1:
        warn.append(f"{len(audit)} generic-audit questions ({', '.join(audit)}); keep at most one, and only if its stakes show the main conclusion depends on it")
    # grounding against the full text
    ft = os.path.join(ROOT, "fulltext", pid + ".txt")
    if not os.path.exists(ft):
        warn.append("no fulltext file; grounding not checked")
    else:
        text = norm_text(open(ft).read())
        quoted = " ".join(v if isinstance(v, str) else " ".join(v) for k, v in sec.items() if k != "Reader notes")
        quoted += " " + " ".join(c["text"] for c in enc["claims"])
        quoted += " " + " ".join(str(q.get("stakes", "")) for q in enc["questions"])
        missing = sorted(n for n in numbers(norm_text(quoted)) if n not in text)
        if missing:
            warn.append(f"numbers not found in full text ({len(missing)}): {', '.join(missing[:25])}")
    return pid, err, warn


def main(paths):
    ids, bad = vocab_ids(), False
    for p in paths:
        pid, err, warn = check_one(p, ids)
        bad |= bool(err)
        print(f"{pid}: {'ERRORS' if err else 'ok'}" + (f" ({len(warn)} warnings)" if warn else ""))
        for e in err:
            print("  ERROR", e)
        for w in warn:
            print("  warn ", w)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
