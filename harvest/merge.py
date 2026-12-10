"""Merge Crossref 2025-2026 harvest into the AAPOR Paper Database CSV.
usage: merge.py <existing.csv> <raw_dir> <out.csv> <report.json>"""
import csv, json, re, sys, glob, os, collections, unicodedata, html

src, raw, out, rep = sys.argv[1:5]
rows = list(csv.DictReader(open(src, encoding="utf-8")))
fields = list(rows[0].keys())

def norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"[^a-z0-9]+", "", t)[:120]

by_doi = {r["doi"].lower(): r for r in rows if r["doi"]}
by_title = collections.defaultdict(list)
for r in rows:
    by_title[(r["journal"], norm(r["title"]))].append(r)

SKIP = re.compile(r"^(issue information|front matter|back matter|cover|masthead|editorial board|table of contents|"
                  r"index to volume|volume index|reviewer|referees|acknowledg|in this issue|ifc|ibc|obc)", re.I)
NOTE = re.compile(r"(correction|corrigendum|erratum|retraction|expression of concern|addendum)", re.I)
REVIEW = re.compile(r"^(book review|review of|reviews?:)", re.I)

stats = collections.defaultdict(collections.Counter)
added = []
for f in sorted(glob.glob(os.path.join(raw, "*.json"))):
    jname = os.path.basename(f)[:-5]
    for it in json.load(open(f)):
        if it["type"] != "journal-article":
            stats[jname]["not_article"] += 1; continue
        t = html.unescape(html.unescape(re.sub(r"<[^>]+>", "", it["title"]))).strip()
        it["authors"] = html.unescape(it["authors"])
        if not t:
            stats[jname]["no_title"] += 1; continue
        if it["doi"] in by_doi:
            stats[jname]["already_listed"] += 1; continue
        m = [r for r in by_title.get((jname, norm(t)), []) if r["list"] != "Crossref 2025-2026" or SKIP.search(t)]
        if m:
            for r in m:
                if not r["doi"]:
                    r["doi"] = it["doi"]
                    r["tags"] = (r["tags"] + "; " if r["tags"] else "") + "DOI backfilled from Crossref"
                    stats[jname]["doi_backfilled"] += 1
            if not any(r["doi"] == it["doi"] for r in m) and any(r["list"] == "Crossref 2025-2026" for r in m):
                print("TITLE-DUP", jname, it["doi"], t[:70], file=sys.stderr)
            stats[jname]["already_listed"] += 1; continue
        if SKIP.search(t):
            kind, inc = "Front/back matter", "No"
        elif NOTE.search(t):
            kind, inc = "Correction/notice", "No"
        elif REVIEW.search(t):
            kind, inc = "Book review", "No"
        elif not it["volume"]:
            kind, inc = "Advance article", "Yes"
        else:
            kind, inc = "Articles", "Yes"
        date = it["print_date"] or (it["date"] + " (online)")
        r = {k: "" for k in fields}
        r.update({"list": "Crossref 2025-2026", "journal": jname, "volume": it["volume"], "issue": it["issue"],
                  "date": date, "section_or_type": kind, "authors": it["authors"], "pages": it["pages"],
                  "doi": it["doi"], "title": t, "include": inc, "pdf_status": "Not yet checked",
                  "tags": "Source: Crossref API (harvested 2026-12-10)"})
        by_doi[it["doi"]] = r
        by_title[(jname, norm(t))].append(r)
        added.append(r)
        stats[jname]["added_" + ("include" if inc == "Yes" else "excluded")] += 1

with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows + added)
json.dump({k: dict(v) for k, v in stats.items()}, open(rep, "w"), indent=1)
for k, v in sorted(stats.items()):
    print(f"{k:50s} {dict(v)}")
print("rows:", len(rows) + len(added), "added:", len(added))
