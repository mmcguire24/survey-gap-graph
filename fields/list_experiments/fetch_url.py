"""Save the legal full text of one field-corpus paper from a URL found by hand or by web search.

    python fields/list_experiments/fetch_url.py le-W2094397907 <url> --kind author_page

Applies the same checks as kg/fetch_fulltext.py (length, title match, not a supplement, blocked hosts)
and refuses shadow libraries and social-network uploads (ResearchGate, Academia.edu), whose copies
often breach publisher terms. On success writes fulltext/<id>.txt (gitignored) and records the source
in fields/list_experiments/found_sources.json, which is committed so the provenance of each read is kept.
"""
import argparse, fcntl, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "kg"))
import logging  # noqa: E402
logging.getLogger("pypdf").setLevel(logging.ERROR)   # font-encoding chatter on TeX PDFs
import fetch_fulltext as FF  # noqa: E402

LOG = os.path.join(HERE, "found_sources.json")
REFUSED = ("sci-hub", "scihub", "libgen", "library.lol", "z-lib", "zlibrary", "booksc", "annas-archive",
           "researchgate.net", "academia.edu", "scribd.com", "dokumen.pub", "pdfcoffee", "vdoc.pub")
# catalog record pages: long HTML (navigation, related items) but no paper body
RECORD_PAGES = ("ideas.repec.org", "econpapers.repec.org", "papers.ssrn.com/sol3/papers.cfm", "scholar.archive.org",
                "semanticscholar.org/paper", "philpapers.org/rec", "europepmc.org/abstract", "pubmed.ncbi")
KINDS = ("author_page", "university_repository", "preprint_server", "working_paper", "data_archive",
         "open_access_publisher", "thesis_repository", "government_or_ngo", "other_legal")


DIGITS = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine".split())}


def fix_glyphs(text):
    """Some publisher PDFs (Cambridge) extract digits as glyph names: /two.pnum -> 2."""
    return re.sub(r"/(zero|one|two|three|four|five|six|seven|eight|nine)\.(?:pnum|tnum|lf|osf)", lambda m: DIGITS[m.group(1)], text)


def strict_title(title, text, share=0.8):
    """The title, as a run of words, must open the document (first 3000 chars, or 12000 for a thesis or
    report with a cover page). FF.title_match only counts title words anywhere near the start, which a
    paper that cites the target in its first pages also passes (Blair and Imai 2012 passed as Imai 2011)."""
    t = FF.norm(title)
    if len(t) < 3:
        return FF.title_match(title, text)
    for span in (3000, 12000):
        h = FF.norm(text[:span])
        need = max(3, int(share * len(t) + 0.999))
        # longest run of consecutive title words found consecutively in the head
        best = 0
        for i in range(len(t)):
            for j in range(len(h)):
                k = 0
                while i + k < len(t) and j + k < len(h) and t[i + k] == h[j + k]:
                    k += 1
                best = max(best, k)
            if best >= need:
                return True
        # extraction can split words ("V alidation"): compare letters with spaces removed
        tj, hj = "".join(t), "".join(h)
        k = int(share * len(tj) + 0.999)
        if tj[:k] in hj or tj[-k:] in hj:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paper_id")
    ap.add_argument("url")
    ap.add_argument("--kind", choices=KINDS, required=True, help="what kind of legal source the URL is")
    ap.add_argument("--version", default="unknown", help="published, accepted, preprint, working_paper or unknown")
    ap.add_argument("--note", default="")
    a = ap.parse_args()

    corpus = json.load(open(os.path.join(HERE, "corpus.json")))["papers"]
    row = next((x for x in corpus if x.get("paper_id") == a.paper_id), None)
    if row is None:
        sys.exit(f"{a.paper_id}: not in corpus.json")
    url = a.url.strip()
    if any(h in url.lower() for h in REFUSED) or FF.blocked(url):
        sys.exit(f"REFUSED {url}: not a source this project uses")
    m = re.fullmatch(r"(?i)(?:.*/)?(PMC\d+)/?", url)
    if m:   # PubMed Central: read through the Europe PMC API (direct PMC pages answer 403 here)
        text = FF.europepmc(m.group(1))
        final = url = f"https://europepmc.org/article/PMC/{m.group(1)}"
        if not text:
            sys.exit(f"FAIL {url}: Europe PMC has no full text XML")
    else:
        r = FF.get(url)
        if r is None or not r.ok:
            sys.exit(f"FAIL {url}: HTTP {r.status_code if r is not None else 'error'}")
        final = r.url
        if any(h in r.url.lower() for h in REFUSED) or FF.blocked(r.url):
            sys.exit(f"REFUSED {r.url}: redirected to a source this project does not use")
        try:
            is_pdf = "pdf" in r.headers.get("content-type", "") or r.content[:5] == b"%PDF-"
            if not is_pdf and any(h in final.lower() for h in RECORD_PAGES):
                sys.exit(f"FAIL {url}: catalog record page, not the paper; follow its PDF link instead")
            text = FF.pdf_text(r.content) if is_pdf else FF.html_text(r.content)
        except Exception as e:
            sys.exit(f"FAIL {url}: parse error {type(e).__name__}")
    text = fix_glyphs(text or "")
    if not text or len(text) < FF.MIN_CHARS:
        sys.exit(f"FAIL {url}: too short ({len(text or '')} chars), probably an abstract or landing page")
    if FF.SUPP.search(text.lstrip()[:200]):
        sys.exit(f"FAIL {url}: supplement only")
    title = row.get("title") or ""
    if not strict_title(title, text):
        sys.exit(f"FAIL {url}: title mismatch, the title is not near the start of the text (expected '{title[:80]}')")
    body = FF.strip_refs(text.replace("\x00", ""))
    body = (f"[field corpus] Title: {title}\n[field corpus] Year: {row.get('year')}\n"
            f"[source] {url} ({a.kind}, version {a.version})\n\n") + body
    os.makedirs(FF.OUT, exist_ok=True)
    open(os.path.join(FF.OUT, a.paper_id + ".txt"), "w").write(body)

    with open(LOG + ".lock", "w") as lk:      # several searchers may write at once
        fcntl.flock(lk, fcntl.LOCK_EX)
        log = json.load(open(LOG)) if os.path.exists(LOG) else {}
        log[a.paper_id] = dict(url=url, final_url=final, kind=a.kind, version=a.version, chars=len(body),
                               found=time.strftime("%Y-%m-%d"), note=a.note)
        tmp = LOG + ".tmp"
        json.dump(log, open(tmp, "w"), indent=1, sort_keys=True)
        os.replace(tmp, LOG)
    print(f"OK {a.paper_id}: {len(body)} chars from {url}")


if __name__ == "__main__":
    main()
