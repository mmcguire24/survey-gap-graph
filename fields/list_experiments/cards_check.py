"""Check the list-experiment field gap cards (gapcards/cards.json) the way kg/gapcards.py checks the broad cards.

    python fields/list_experiments/cards_check.py

Seven closability checks (PROCESS.md Step 5): anchored (every anchor is a real record id and R/Q/L id), single
result (one sentence, at most 60 words, no ". " inside), fixed setup (an estimand, at most one relaxed assumption,
at most one transfer, all ids in profile.json), proof route given, verifiable (proof, simulation, reanalysis_public
with access, or reanalysis_tables), at most one open lemma, not solved. Tier A: all pass, no open lemma, novelty
open; tier B: all pass otherwise. Reach is the number of field records that use the card's relaxed assumption
(in assumes or as the dropped term), or the anchored papers when nothing is relaxed. Also checks that every
current lead in build/leads.json is on a card or in rejected_leads.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fieldlib as F  # noqa: E402

p = F.load_profile(os.path.join(HERE, "profile.json"))
data = json.load(open(os.path.join(HERE, "gapcards", "cards.json")))
recs = {json.load(open(f))["paper_id"]: json.load(open(f)) for f in glob.glob(os.path.join(HERE, "records", "*.json"))}
leads = {l["key"] for l in json.load(open(os.path.join(HERE, "build", "leads.json")))}


def ids_of(r):
    return {x["id"] for x in r.get("results", []) + r.get("questions", []) + r.get("lists", [])}


def users(term):
    n = set()
    for pid, r in recs.items():
        for x in r.get("results", []):
            drops = [q["drop"] if isinstance(q, dict) else q for q in x.get("relaxes", [])]
            if term in x.get("assumes", []) or term in drops:
                n.add(pid)
    return n


bad = 0
rows = []
for c in data["cards"]:
    fails = []
    anc = c.get("anchors", [])
    if not anc or any(a["paper"] not in recs or a["ref"] not in ids_of(recs[a["paper"]]) for a in anc):
        fails.append("anchored")
    res = c.get("result", "")
    if len(res.split()) > 60 or ". " in res:
        fails.append("single result")
    s = c.get("setup", {})
    terms = [s.get("estimand")] + s.get("assumptions", []) + s.get("relaxes", []) + s.get("transfers", [])
    if not s.get("estimand") or len(s.get("relaxes", [])) > 1 or len(s.get("transfers", [])) > 1 \
            or any(t not in p["_by"] for t in terms):
        fails.append("fixed setup")
    if not c.get("proof_route"):
        fails.append("proof route")
    v = c.get("verification", {})
    if v.get("mode") not in ("proof", "simulation", "reanalysis_public", "reanalysis_tables") or \
            (v.get("mode") == "reanalysis_public" and not v.get("access")):
        fails.append("verifiable")
    lem = c.get("size", {}).get("open_lemmas", 9)
    if lem > 1:
        fails.append("open lemmas")
    nov = c.get("novelty", {}).get("status")
    if nov == "solved":
        fails.append("not solved")
    stale = [k for k in c.get("leads", []) if k not in leads]
    rel = s.get("relaxes", [])
    reach = len(users(rel[0])) if rel else len({a["paper"] for a in anc})
    tier = "-" if fails else ("A" if lem == 0 and nov == "open" else "B")
    val = c.get("value", {})
    score = sum(val.get(k, 0) for k in ("consequence", "formal_core", "demonstrable", "usable_output", "corrective")) \
        + (2 if reach >= 10 else 1 if reach >= 6 else 0)
    rows.append((tier, -score, c["id"], c["title"], reach, fails, stale))
    bad += bool(fails)

print("# List-experiment field gap cards\n")
for tier, score, cid, title, reach, fails, stale in sorted(rows):
    print(f"- {cid} tier {tier}, value {-score}, reach {reach}: {title}")
    if fails:
        print(f"  FAILS: {', '.join(fails)}")
    if stale:
        print(f"  stale lead keys: {stale}")
covered = {k for c in data["cards"] for k in c.get("leads", [])} | {k for r in data["rejected_leads"] for k in r["leads"]}
missing = sorted(leads - covered)
print(f"\nLeads covered: {len(leads) - len(missing)} of {len(leads)}")
for k in missing[:20]:
    print("  uncovered:", k)
sys.exit(1 if bad or missing else 0)
