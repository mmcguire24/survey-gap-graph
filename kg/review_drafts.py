"""Compact review view of drafts (Step 3 of PROCESS.md): what the main session reads instead of
whole draft files. Shows authors present, error sources, each question with its tags and anchors,
and the reader notes that claim an error in the paper (to spot-check with grep against fulltext/).

Usage: python kg/review_drafts.py jrsssa-qnae071 poq-nfae099 ...   [--full-notes]
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLAGS = ("inconsisten", "error", "typo", "contradict", "mismatch", "does not match", "disagree", "should be", "but table")


def show(pid, full_notes):
    s = json.load(open(os.path.join(ROOT, "kg", "drafts", pid + ".json")))
    m, e, sec = s["meta"], s["enc"], s["sections"]
    print(f"== {pid}: {m['title'][:80]}")
    print(f"   authors: {'ok' if m.get('authors') else 'EMPTY (fill from OpenAlex)'} | source: {str(m.get('source_version'))[:70]}")
    print(f"   error sources: {[c.get('error_source') for c in e['contributions']]}")
    for q in e["questions"]:
        print(f"   {q['id']} {q['text'][:160]}")
        print(f"      uses={q.get('uses')} proves={q.get('proves')} structure={q.get('structure')} resolves={q.get('resolves')} tests={q.get('tests')}")
        if q.get("stakes") or q.get("known"):
            print(f"      stakes: {str(q.get('stakes', ''))[:200]}")
            print(f"      known:  {str(q.get('known', ''))[:200]}")
    rn = sec.get("Reader notes", "")
    lines = (rn if isinstance(rn, list) else rn.split("\n"))
    for l in lines:
        if full_notes or any(f in l.lower() for f in FLAGS):
            print(f"   RN: {l.strip()[:300]}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for pid in args:
        show(pid, "--full-notes" in sys.argv)
