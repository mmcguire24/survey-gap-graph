"""Fetch legal open-access full texts via OpenAlex, with no LLM in the loop.

For each paper: look up the DOI in OpenAlex, try its open-access locations
(PMC via the Europe PMC API, then repository / arXiv / OSF PDFs and pages),
extract text, check it is the full paper (length + title match), strip the
reference list, and save it under fulltext/ (gitignored).

academic.oup.com blocks scripts (HTTP 403); those papers are reported as
`publisher_only` and are left to the agent's WebFetch route. Never add
mirrors or other ways around a block.

Usage:
  python kg/fetch_fulltext.py poq-nfag012 jssam-smag007      # specific papers
  python kg/fetch_fulltext.py --status open --journal JSSAM --limit 20
  python kg/fetch_fulltext.py --status skipped                # re-check skips
  python kg/fetch_fulltext.py --queue fields/list_experiments/corpus.json --tier core   # a field corpus
Outputs: fulltext/<paper_id>.txt and fulltext/index.json (one entry per paper).
"""
import argparse, io, json, os, re, sys, threading, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "fulltext")
INDEX = os.path.join(OUT, "index.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; survey-gap-graph fulltext fetcher)"}
BLOCKED_HOSTS = ("academic.oup.com", "watermark.silverchair.com")
SUPP = re.compile(r"supplementary material|supplement to|online appendix|supplemental appendix|online supplement", re.I)
MIN_CHARS = 15000         # shorter than this is treated as abstract / landing page
VERSION_RANK = {"publishedVersion": 0, "acceptedVersion": 1, "submittedVersion": 2, None: 3}


def get(url, **kw):
    for i in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=(10, 25), allow_redirects=True, **kw)
            if r.status_code in (429, 500, 502, 503):
                time.sleep(2 * (i + 1)); continue
            return r
        except requests.Timeout:
            return None                      # slow hosts: give up rather than wait 3x
        except requests.RequestException:
            time.sleep(2 * (i + 1))
    return None


def openalex(doi):
    r = get("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi.lower()))
    return r.json() if r is not None and r.ok else None


def openalex_by_title(title, journal):
    """OpenAlex work whose normalised title equals the queue title (and, if named, from the same journal)."""
    if not title or title.startswith("("):
        return None
    q = re.sub(r"[^\w\s]", " ", title)
    r = get("https://api.openalex.org/works?per-page=5&filter=title.search:" + urllib.parse.quote(q))
    if r is None or not r.ok:
        return None
    jw = set(norm(journal.split("(")[0]))
    for w in r.json().get("results") or []:
        if norm(w.get("title")) != norm(title):
            continue
        src = norm(((w.get("primary_location") or {}).get("source") or {}).get("display_name"))
        if not jw or jw <= set(src):
            return w
    return None


def norm(s):
    return re.findall(r"[a-z0-9]+", (s or "").lower())


def title_match(title, text):
    words = [w for w in norm(title) if len(w) > 3]
    if not words:
        return True
    head = set(norm(text[:8000]))
    return sum(w in head for w in words) / len(words) >= 0.7


def strip_refs(text):
    """Drop the reference list (last 'References'/'Bibliography' heading in the back 45%)."""
    cut = None
    for m in re.finditer(r"(?im)^\s*(references|bibliography|literature cited|works cited)\s*$", text):
        if m.start() > 0.55 * len(text):
            cut = m.start()
    return text[:cut] if cut else text


def pdf_text(content):
    reader = PdfReader(io.BytesIO(content))
    return "\n".join((p.extract_text() or "") for p in reader.pages)


def html_text(content):
    soup = BeautifulSoup(content, "html.parser")
    for t in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        t.decompose()
    main = soup.find("article") or soup.find("main") or soup.body or soup
    return re.sub(r"\n\s*\n+", "\n\n", main.get_text("\n"))


def europepmc(pmcid):
    pmcid = pmcid.rsplit("/", 1)[-1]
    if not pmcid.upper().startswith("PMC"):
        pmcid = "PMC" + pmcid
    r = get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")
    if r is None or not r.ok or b"<body" not in r.content:
        return None
    soup = BeautifulSoup(r.content, "xml")
    for t in soup.find_all(["ref-list", "back"]):
        t.decompose()
    parts = [soup.find("article-title"), soup.find("abstract"), soup.find("body")]
    return "\n\n".join(p.get_text("\n") for p in parts if p)


def blocked(url):
    return any(h in (url or "") for h in BLOCKED_HOSTS)


def candidates(work):
    """Yield (kind, url, location) in preference order."""
    pmcid = (work.get("ids") or {}).get("pmcid")
    locs = [l for l in work.get("locations") or [] if l.get("is_oa")]
    for l in locs:
        lp = l.get("landing_page_url") or ""
        m = re.search(r"(PMC\d+)", lp)
        if m and not pmcid:
            pmcid = m.group(1)
    if pmcid:
        yield "europepmc", pmcid, {"version": "publishedVersion", "license": None, "source": "PMC"}
    locs.sort(key=lambda l: VERSION_RANK.get(l.get("version"), 3))
    for l in locs:
        meta = {"version": l.get("version"), "license": l.get("license"),
                "source": ((l.get("source") or {}).get("display_name"))}
        for key in ("pdf_url", "landing_page_url"):
            u = l.get(key)
            if not u or "pmc.ncbi.nlm.nih.gov" in u:
                continue
            m = re.search(r"arxiv\.org/abs/([\w.\-/]+)", u)
            if m:
                u = "https://arxiv.org/pdf/" + m.group(1)
            m = re.search(r"osf\.io/([a-z0-9]{5})(?:_v\d+)?/?$", u)   # OSF pages are a JS app; use the file download
            if m:
                u = f"https://osf.io/{m.group(1)}/download"
            yield key, u, meta


def fetch_one(paper):
    pid, doi, title = paper["paper_id"], paper["doi"], paper.get("title", "")
    rec = {"paper_id": pid, "doi": doi, "tried": []}
    if not doi:      # queue rows without a DOI (Survey Research Methods, Survey Methodology): find the work by exact title
        work = openalex_by_title(title, paper.get("journal") or "")
        if not work:
            rec["status"] = "no_doi_not_found"; return rec
        doi = rec["doi_found"] = (work.get("doi") or "").replace("https://doi.org/", "")
    else:
        work = openalex(doi)
    if not work:
        rec["status"] = "not_in_openalex"; return rec
    rec["oa_status"] = (work.get("open_access") or {}).get("oa_status")
    if not title or title.startswith("("):      # queue placeholder such as "(title to capture)"
        title = work.get("title") or ""
    seen, publisher_only = set(), False
    for kind, url, meta in candidates(work):
        if url in seen:
            continue
        seen.add(url)
        if kind != "europepmc":
            # doi.org links for OUP journals resolve to the blocked publisher site
            if blocked(url) or (url.startswith("https://doi.org/10.1093/") and doi.lower() in url.lower()):
                publisher_only = True; continue
        try:
            if kind == "europepmc":
                text, final = europepmc(url), f"https://europepmc.org/article/PMC/{url.rsplit('/',1)[-1]}"
            else:
                r = get(url)
                if r is None or not r.ok:
                    rec["tried"].append([url, r.status_code if r is not None else "error"]); continue
                final = url if "X-Amz-" in r.url else r.url   # keep stable link, not a signed redirect
                if blocked(r.url):
                    publisher_only = True; continue
                is_pdf = "pdf" in r.headers.get("content-type", "") or r.content[:5] == b"%PDF-"
                text = pdf_text(r.content) if is_pdf else html_text(r.content)
        except Exception as e:  # bad PDF, parse error
            rec["tried"].append([url, f"parse error: {type(e).__name__}"]); continue
        if not text or len(text) < MIN_CHARS:
            rec["tried"].append([url, f"too short ({len(text or '')} chars)"]); continue
        if "/supp" in url.lower() or SUPP.search(text.lstrip()[:200]):   # online supplement carries the title but is not the paper
            rec["tried"].append([url, "supplement only"]); continue
        if not title_match(title, text):
            rec["tried"].append([url, "title mismatch"]); continue
        body = strip_refs(text.replace("\x00", ""))
        names = "; ".join(a["author"]["display_name"] for a in work.get("authorships") or [])
        body = f"[OpenAlex record] Title: {work.get('title')}\n[OpenAlex record] Authors: {names}\n\n" + body
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, pid + ".txt"), "w").write(body)
        rec.update(status="ok", source_url=final, version=meta["version"], license=meta["license"],
                   host_source=meta["source"], chars=len(body), approx_tokens=len(body) // 4)
        return rec
    rec["status"] = "publisher_only" if publisher_only else ("closed" if rec["oa_status"] == "closed" else "no_usable_copy")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--status", help="queue status to select (open, skipped, claimed, done)")
    ap.add_argument("--journal", help="substring of the queue journal name, e.g. JSSAM")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--refetch", action="store_true", help="redo papers already in the index")
    ap.add_argument("--workers", type=int, default=6, help="papers fetched in parallel")
    ap.add_argument("--queue", default=os.path.join(ROOT, "data", "queue.json"),
                    help="queue file with a 'papers' list (default data/queue.json; e.g. fields/list_experiments/corpus.json)")
    ap.add_argument("--tier", help="field corpus tier to select (core, methods, applied)")
    a = ap.parse_args()

    papers = json.load(open(a.queue))["papers"]
    if a.tier:
        papers = [p for p in papers if p.get("tier") == a.tier and not p.get("duplicate_of")]
    if a.ids:
        sel = [p for p in papers if p["paper_id"] in a.ids]
    else:
        sel = [p for p in papers if (not a.status or p["status"] == a.status)
               and (not a.journal or a.journal.lower() in (p.get("journal") or "").lower())]
    index = json.load(open(INDEX)) if os.path.exists(INDEX) else {}
    if not a.refetch:
        sel = [p for p in sel if index.get(p["paper_id"], {}).get("status") != "ok"]
    if a.limit:
        sel = sel[: a.limit]

    counts, lock = {}, threading.Lock()
    os.makedirs(OUT, exist_ok=True)
    with ThreadPoolExecutor(max_workers=a.workers) as pool:   # papers in parallel; one writer for the index
        futs = {pool.submit(fetch_one, p): p for p in sel}
        for i, f in enumerate(as_completed(futs), 1):
            p = futs[f]
            try:
                rec = f.result()
            except Exception as e:
                rec = {"paper_id": p["paper_id"], "doi": p["doi"], "status": f"error: {type(e).__name__}"}
            with lock:
                index[p["paper_id"]] = rec
                counts[rec["status"]] = counts.get(rec["status"], 0) + 1
                json.dump(index, open(INDEX, "w"), indent=1)
            extra = f"{rec.get('approx_tokens')} tok, {rec.get('version')}, {rec.get('source_url')}" if rec["status"] == "ok" else ""
            print(f"[{i}/{len(sel)}] {p['paper_id']}: {rec['status']} {extra}", flush=True)
    print("summary:", counts)


if __name__ == "__main__":
    sys.exit(main())
