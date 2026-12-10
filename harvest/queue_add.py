"""Add papers from the AAPOR Paper Database CSV to data/queue.json.

usage: python harvest/queue_add.py <papers.csv> [--dry-run]

A row already in the queue (same DOI, or same normalised title in the same journal) is left alone.
Rows whose `include` starts with "Yes" are added as `open`; other rows as `excluded` with a note.
paper_id = <journal prefix>-<last DOI segment>, or, with no DOI, <prefix>-v<vol>i<issue>-<title slug>.
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "data", "queue.json")

PREFIX = {
    "JSSAM": "jssam", "POQ": "poq", "JRSS Series A": "jrsssa", "Survey Practice": "sp",
    "Political Analysis": "pan", "Survey Research Methods": "srm", "Survey Methodology (Statistics Canada)": "sm",
    "Journal of Official Statistics": "jos", "Sociological Methods & Research": "smr",
    "Journal of Educational and Behavioral Statistics": "jebs", "Social Science Research": "ssr",
    "Journal of Economic and Social Measurement": "jesm", "Econometrica": "ecta", "Journal of Econometrics": "joe",
    "Review of Economics and Statistics": "rest", "Quantitative Economics": "qe", "Econometric Theory": "et",
    "The Econometrics Journal": "ectj", "Econometric Reviews": "er", "Journal of Business & Economic Statistics": "jbes",
    "Journal of Applied Econometrics": "jae", "Journal of Financial Econometrics": "jfec",
    "Empirical Economics": "empe", "Oxford Bulletin of Economics and Statistics": "obes",
}

def norm(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())[:80]

def slug(s, n):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:n].strip("-")

def make_id(row):
    p = PREFIX[row["journal"]]
    doi = row["doi"].strip().lower()
    if doi:
        tail = doi.split("/", 1)[1]
        tail = tail.rsplit("/", 1)[-1] if p != "sm" else tail
        tail = re.sub(r"^(j\.|s)", "", tail) if p in ("joe", "ssr") else tail
        return f"{p}-{slug(tail, 40)}"
    vi = f"v{row['volume']}i{row['issue']}-" if row["volume"] else ""
    return f"{p}-{vi}{slug(row['title'], 32)}"

def main():
    src, dry = sys.argv[1], "--dry-run" in sys.argv
    raw = open(QUEUE, encoding="utf-8").read()
    q = json.loads(raw)
    papers = q["papers"]
    ids = {p["paper_id"] for p in papers}
    dois = {p["doi"].lower() for p in papers if p.get("doi")}
    titles = {(p.get("journal"), norm(p.get("title"))) for p in papers if p.get("title")}
    added = {"open": 0, "excluded": 0}
    for r in csv.DictReader(open(src, encoding="utf-8")):
        doi = r["doi"].strip().lower()
        if (doi and doi in dois) or (r["journal"], norm(r["title"])) in titles:
            continue
        pid, k = make_id(r), 2
        while pid in ids:
            pid, k = f"{make_id(r)}-{k}", k + 1
        e = {"paper_id": pid, "doi": r["doi"].strip() or None, "journal": r["journal"], "date": r["date"] or None,
             "title": r["title"], "status": "open", "agent": None}
        if not r["include"].startswith("Yes"):
            e["status"] = "excluded"
            e["note"] = f"non-research ({r['section_or_type'] or r['include']})"
        papers.append(e)
        ids.add(pid); titles.add((r["journal"], norm(r["title"])))
        if doi:
            dois.add(doi)
        added[e["status"]] += 1
    print(f"added {added['open']} open, {added['excluded']} excluded; queue now {len(papers)}")
    if not dry:
        open(QUEUE, "w", encoding="utf-8").write(json.dumps(q, indent=1, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""))

if __name__ == "__main__":
    main()
