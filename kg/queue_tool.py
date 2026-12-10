"""Update paper status in data/queue.json without hand-editing it.

Usage (from the repo root):
  python kg/queue_tool.py claim A jrsssa-qnae071 poq-nfae099 ...   # open/skipped -> claimed by agent A
  python kg/queue_tool.py done jrsssa-qnae071 ...                  # claimed -> done
  python kg/queue_tool.py skip jrsssa-qnae071 --note "no OA copy; OUP 403"
  python kg/queue_tool.py release jrsssa-qnae071 ...               # claimed -> open (abandon a claim)
  python kg/queue_tool.py stats
Reopening a skipped paper with `claim` appends a note. Dates are today's (UTC).
Commit and push the queue right after `claim`, before reading (see HANDOFF.md).
"""
import argparse, datetime, json, os, sys
from collections import Counter

QUEUE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "queue.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["claim", "done", "skip", "release", "stats"])
    ap.add_argument("args", nargs="*", help="for claim: agent letter then paper ids; otherwise paper ids")
    ap.add_argument("--note", default="", help="reason for skip (what was tried)")
    a = ap.parse_args()

    raw = open(QUEUE, encoding="utf-8").read()
    q = json.loads(raw)
    papers = q["papers"]
    if a.action == "stats":
        print(dict(Counter(p["status"] for p in papers)))
        return 0
    today = datetime.date.today().isoformat()
    agent, ids = (a.args[0], a.args[1:]) if a.action == "claim" else (None, a.args)
    if not ids:
        sys.exit("no paper ids given")
    by_id = {p["paper_id"]: p for p in papers}
    unknown = [i for i in ids if i not in by_id]
    if unknown:
        sys.exit(f"unknown ids: {' '.join(unknown)}")
    allowed = {"claim": ("open", "skipped"), "done": ("claimed",), "skip": ("open", "claimed"), "release": ("claimed",)}
    bad = [f"{i} ({by_id[i]['status']})" for i in ids if by_id[i]["status"] not in allowed[a.action]]
    if bad:
        sys.exit(f"cannot {a.action}: {', '.join(bad)}")
    for i in ids:
        p = by_id[i]
        if a.action == "claim":
            if p["status"] == "skipped":
                p["note"] = (p.get("note") or "") + f" | reopened {today}"
            p.update(status="claimed", agent=agent, claimed=today)
        elif a.action == "done":
            p.update(status="done", done=today)
        elif a.action == "skip":
            if not a.note:
                sys.exit("skip needs --note")
            p.update(status="skipped", note=a.note)
        elif a.action == "release":
            p.update(status="open", agent=None)   # open entries carry "agent": null
            p.pop("claimed", None)
    open(QUEUE, "w", encoding="utf-8").write(json.dumps(q, indent=1, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""))
    print(f"{a.action}: {len(ids)} papers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
