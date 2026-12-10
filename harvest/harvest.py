"""Harvest 2025-2026 journal records from Crossref by ISSN. Writes one JSON per journal."""
import urllib.error, json, sys, time, urllib.parse, urllib.request, os

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

JOURNALS = {
    "JSSAM": ["2325-0984", "2325-0992"],
    "POQ": ["0033-362X", "1537-5331"],
    "JRSS Series A": ["0964-1998", "1467-985X"],
    "Survey Practice": ["2168-0094"],
    "Political Analysis": ["1047-1987", "1476-4989"],
    "Survey Research Methods": ["1864-3361"],
    "Survey Methodology (Statistics Canada)": ["0714-0045", "1492-0921"],
    "Journal of Official Statistics": ["0282-423X", "2001-7367"],
    "Sociological Methods & Research": ["0049-1241", "1552-8294"],
    "Journal of Educational and Behavioral Statistics": ["1076-9986", "1935-1054"],
    "Social Science Research": ["0049-089X", "1096-0317"],
    "Journal of Economic and Social Measurement": ["0747-9662", "1875-8932"],
    "Econometrica": ["0012-9682", "1468-0262"],
    "Journal of Econometrics": ["0304-4076", "1872-6895"],
    "Review of Economics and Statistics": ["0034-6535", "1530-9142"],
    "Quantitative Economics": ["1759-7323", "1759-7331"],
    "Econometric Theory": ["0266-4666", "1469-4360"],
    "The Econometrics Journal": ["1368-4221", "1368-423X"],
    "Econometric Reviews": ["0747-4938", "1532-4168"],
    "Journal of Business & Economic Statistics": ["0735-0015", "1537-2707"],
    "Journal of Applied Econometrics": ["0883-7252", "1099-1255"],
    "Journal of Financial Econometrics": ["1479-8409", "1479-8417"],
    "Empirical Economics": ["0377-7332", "1435-8921"],
    "Oxford Bulletin of Economics and Statistics": ["0305-9049", "1468-0084"],
}
only = sys.argv[2:] or list(JOURNALS)

def get(url):
    for a in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "survey-gap-graph-harvest/0.1"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            print("  retry", a, e, file=sys.stderr); time.sleep(2 * (a + 1))
        except Exception as e:
            print("  retry", a, e, file=sys.stderr); time.sleep(2 * (a + 1))
    raise RuntimeError(url)

def datepart(it):
    for k in ("published-print", "issued", "published-online"):
        p = it.get(k, {}).get("date-parts", [[None]])[0]
        if p and p[0]:
            return "-".join(f"{v:02d}" if i else str(v) for i, v in enumerate(p))
    return ""

for name in only:
    recs = {}
    for issn in JOURNALS[name]:
        cursor = "*"
        while True:
            q = urllib.parse.urlencode({
                "filter": "from-pub-date:2025-01-01,until-pub-date:2026-12-31",
                "rows": 1000, "cursor": cursor,
                "select": "DOI,title,author,volume,issue,page,issued,published-print,published-online,type,container-title,ISSN",
            })
            d = get(f"https://api.crossref.org/journals/{issn}/works?{q}")
            if d is None:
                print(f"  {issn}: not in Crossref", file=sys.stderr); break
            items = d["message"]["items"]
            for it in items:
                recs[it["DOI"].lower()] = {
                    "doi": it["DOI"].lower(),
                    "title": " ".join((it.get("title") or [""])[0].split()),
                    "authors": "; ".join(" ".join(filter(None, [a.get("given"), a.get("family")])) or a.get("name", "") for a in it.get("author", [])),
                    "volume": it.get("volume", ""), "issue": it.get("issue", ""),
                    "pages": it.get("page", ""), "date": datepart(it),
                    "print_date": datepart({"issued": it.get("published-print", {})}) if it.get("published-print") else "",
                    "type": it.get("type", ""),
                }
            if not items or len(items) < 1000:
                break
            cursor = d["message"]["next-cursor"]
    json.dump(list(recs.values()), open(f"{OUT}/{name.replace('/', '_')}.json", "w"), indent=0)
    print(f"{name}: {len(recs)}")
