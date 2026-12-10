"""Reorder data/queue.json: open papers in blocks of 5 per journal, interleaved, newest first.

usage: python harvest/queue_sort.py [--block 5] [--sort-dates dates.json]

- Each journal's open papers are sorted by issue date, newest first, and cut into blocks of --block.
- Round 1 holds every journal's first (newest) block, round 2 every journal's second block, and so on.
  Within a round, blocks are ordered by the date of their newest paper, newest first.
- Claimed, done, skipped and excluded entries follow, in their existing order.
- Dates: "YYYY-MM[-DD]", "YYYY-Season" (Spring 03, Summer 06, Fall 09, Winter 12) or "YYYY". An entry's
  optional "sort_date" (YYYY-MM) overrides "date" for sorting only. --sort-dates takes {paper_id: "YYYY-MM"}
  and stores those as sort_date. A bare year sorts as December for the current year (advance articles)
  and June otherwise; no date sorts last.
"""
import argparse, collections, datetime, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "data", "queue.json")
SEASON = {"spring": 3, "summer": 6, "fall": 9, "autumn": 9, "winter": 12}
THIS_YEAR = datetime.date.today().year


def key(p):
    d = (p.get("sort_date") or p.get("date") or "").strip()
    m = re.match(r"^(\d{4})(?:-(\d{1,2}|[A-Za-z]+))?(?:-(\d{1,2}))?", d)
    if not m:
        return (0, 0, 0)
    y, mo, day = int(m.group(1)), m.group(2), int(m.group(3) or 0)
    if mo is None:
        return (y, 12 if y >= THIS_YEAR else 6, 0)
    mo = int(mo) if mo.isdigit() else SEASON.get(mo.lower(), 6)
    return (y, mo, day)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--block", type=int, default=5)
    ap.add_argument("--sort-dates")
    a = ap.parse_args()
    raw = open(QUEUE, encoding="utf-8").read()
    q = json.loads(raw)
    papers = q["papers"]
    if a.sort_dates:
        hints = json.load(open(a.sort_dates))
        for p in papers:
            if hints.get(p["paper_id"]):
                p["sort_date"] = hints[p["paper_id"]]
    by_j = collections.defaultdict(list)
    rest = []
    for p in papers:
        (by_j[p["journal"]] if p["status"] == "open" else rest).append(p)
    blocks = collections.defaultdict(list)          # round -> [(newest key, papers)]
    for j, ps in by_j.items():
        ps.sort(key=key, reverse=True)              # stable: ties keep queue order
        for r, i in enumerate(range(0, len(ps), a.block)):
            b = ps[i:i + a.block]
            blocks[r].append((key(b[0]), j or "", b))
    out = []
    for r in sorted(blocks):
        for _, _, b in sorted(blocks[r], key=lambda t: (t[0], t[1]), reverse=True):
            out += b
    q["papers"] = out + rest
    assert len(q["papers"]) == len(papers)
    open(QUEUE, "w", encoding="utf-8").write(json.dumps(q, indent=1, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""))
    print(f"{len(out)} open papers in {sum(len(v) for v in blocks.values())} blocks over {len(blocks)} rounds; "
          f"{len(rest)} other entries after them")


if __name__ == "__main__":
    main()
