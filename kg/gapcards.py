"""Gap cards: turn graph leads into narrow, closable research gaps.

A gap card states ONE result we could prove, compute or check, anchored to a
specific claim, assumption, limitation or question in a named paper. The
checker below applies the closability test, scores value (consequence, reach,
formal core, demonstrable, usable output, corrective bonus) and ranks survivors
by tier, then value; the shortlist keeps passing cards above a value floor (size and per-kind caps optional).

Usage:
    python gapcards.py            # validate + rank, write gapcards_report.md and gapcards_ranked.json
"""
import json, os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(HERE, "gapcards", "cards.json")
VOCAB = os.path.join(HERE, "vocab.json")
GRAPH = os.path.join(HERE, "graph.json")
ENC = os.path.join(HERE, "encodings")

BROAD = re.compile(r"\b(framework|theory of|general theory|comprehensive|unified|in general|all surveys)\b", re.I)
VERIFY_OK = {"proof", "simulation", "reanalysis_public", "reanalysis_tables"}
NOVELTY_PASS = {"open", "partly_done"}
CONTRIB_ORDER = {"new_result": 0, "transfer": 1, "audit": 2}
VALUE_KEYS = ("consequence", "formal_core", "demonstrable", "usable_output", "corrective")


def reach_score(n):
    return 2 if n >= 10 else 1 if n >= 6 else 0
MAX_WORDS = 60


def load_refs():
    """paper_id -> set of valid anchor refs (C*, CL*, L*, Q*) plus its assumption tags."""
    refs, short = {}, {}
    for f in glob.glob(os.path.join(ENC, "*.json")):
        e = json.load(open(f))
        s = set()
        for c in e["contributions"]:
            s.add(c["id"])
            s.update(c.get("assumptions", []))
        for k in ("claims", "limitations", "questions"):
            s.update(x["id"] for x in e[k])
        refs[e["paper_id"]] = s
        short[e["paper_id"]] = e["short"]
    return refs, short


def vocab_ids():
    v = json.load(open(VOCAB))["vocabularies"]
    out = set()
    def walk(ts):
        for t in ts:
            out.add(t["id"]); walk(t.get("children", []))
    for k, ts in v.items():
        walk(ts)
    return out


def lead_papers():
    g = json.load(open(GRAPH))
    idx = {(x["rule"], json.dumps(x["subject"])): x for x in g["gaps"]}
    out = {}
    for r in g["ranked"]:
        hit = idx.get((r["rule"], json.dumps(r["subject"])))
        out[lead_key(r)] = set(hit["papers"]) if hit else set()
    return out, g["ranked"]


def lead_key(r):
    s = r["subject"] if isinstance(r["subject"], str) else json.dumps(r["subject"])
    return f"{r['rule'].split()[0]}|{s}"


def check(card, refs, vids):
    """Return dict check_name -> (passed: bool|None, note). None = pending."""
    res = {}
    # C1 anchored to a specific item in a named paper
    bad = [f"{a['paper']}:{a['ref']}" for a in card.get("anchors", [])
           if a["paper"] not in refs or a["ref"] not in refs[a["paper"]]]
    ok = bool(card.get("anchors")) and not bad
    res["anchored"] = (ok, "unknown anchors: " + ", ".join(bad) if bad else "")
    # C2 one result, stated in one sentence, not a programme
    stmt = card.get("result", "")
    words = len(stmt.split())
    broad = BROAD.search(stmt)
    ok = bool(stmt) and words <= MAX_WORDS and not broad and stmt.count(". ") == 0
    res["single_result"] = (ok, f"{words} words" + (f"; broad term '{broad.group(0)}'" if broad else ""))
    # C3 fixed setup: estimand + assumptions in vocab; at most one relaxation and one transfer
    s = card.get("setup", {})
    unknown = [t for t in s.get("assumptions", []) + s.get("relaxes", []) if t not in vids]
    ok = bool(s.get("estimand")) and bool(s.get("assumptions")) and not unknown \
        and len(s.get("relaxes", [])) <= 1 and len(s.get("transfers", [])) <= 1
    res["fixed_setup"] = (ok, "unknown vocab: " + ", ".join(unknown) if unknown else "")
    # C4 known proof route
    ok = bool(card.get("proof_route")) and all(r.get("technique") and r.get("ref") for r in card["proof_route"])
    res["proof_route"] = (ok, "")
    # C5 verifiable without new surveys
    v = card.get("verification", {})
    ok = v.get("mode") in VERIFY_OK and not v.get("needs_new_data", False)
    if v.get("mode") == "reanalysis_public":
        ok = ok and v.get("access") in {"public", "public_registration"}
    res["verifiable"] = (ok, v.get("mode", ""))
    # C6 size: at most one open lemma
    n = card.get("size", {}).get("open_lemmas", 99)
    res["small"] = (n <= 1, f"{n} open lemma(s)")
    # C7 novelty
    st = card.get("novelty", {}).get("status", "unchecked")
    res["novel"] = (None if st == "unchecked" else st in NOVELTY_PASS, st)
    return res


def tier(card, res):
    if any(p is False for p, _ in res.values()):
        return "reject"
    if any(p is None for p, _ in res.values()):
        return "pending"
    if card["size"]["open_lemmas"] == 0 and card["novelty"]["status"] == "open":
        return "A"
    return "B"


def main():
    refs, short = load_refs()
    vids = vocab_ids()
    leads, ranked = lead_papers()
    data = json.load(open(CARDS))
    # extra card files from other agents: gapcards/cards_<agent>.json, same schema, own ID prefix (e.g. GCB01)
    for f in sorted(glob.glob(os.path.join(HERE, "gapcards", "cards_*.json"))):
        extra = json.load(open(f))
        data["cards"] += extra.get("cards", [])
        data["rejected_leads"] = data.get("rejected_leads", []) + extra.get("rejected_leads", [])
    ids = [c["id"] for c in data["cards"]]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"duplicate card IDs across card files: {sorted(dup)}"
    rows = []
    for c in data["cards"]:
        res = check(c, refs, vids)
        papers = {short[a["paper"]] for a in c["anchors"] if a["paper"] in short}
        for k in c.get("leads", []):
            papers |= leads.get(k, set())
        v = c.get("value", {})
        value = sum(v.get(k, 0) for k in VALUE_KEYS) + reach_score(len(papers))
        rows.append(dict(id=c["id"], title=c["title"], tier=tier(c, res),
                         contribution=c["contribution"], impact=len(papers),
                         value=value, kinds=c.get("kinds", []),
                         checks={k: v[0] for k, v in res.items()},
                         notes={k: v[1] for k, v in res.items() if v[1]},
                         papers=sorted(papers), card=c))
    order = {"A": 0, "B": 1, "pending": 2, "reject": 3}
    rows.sort(key=lambda r: (order[r["tier"]], -r["value"], -r["impact"]))

    # shortlist: walk the ranking; optional size, per-kind cap and value floor (None = no limit)
    pol = data.get("shortlist_policy", {})
    size, cap, floor = pol.get("size"), pol.get("max_per_primary_kind"), pol.get("min_value")
    used_k, short, bumped = {}, [], []
    for r in rows:
        if r["tier"] not in ("A", "B"):
            continue
        if floor is not None and r["value"] < floor:
            continue
        if r["card"].get("progress", {}).get("merged_into"):
            continue
        k = r["kinds"][0] if r["kinds"] else "none"
        room = size is None or len(short) < size
        if room and (cap is None or used_k.get(k, 0) < cap):
            short.append(r["id"]); used_k[k] = used_k.get(k, 0) + 1
        elif room:
            bumped.append(r["id"])
    for r in rows:
        r["shortlisted"] = r["id"] in short
    json.dump(rows, open(os.path.join(HERE, "gapcards_ranked.json"), "w"), indent=1)

    # lead coverage: which of the graph's leads produced a card or were explicitly rejected
    used = set()
    for c in data["cards"]:
        used.update(c.get("leads", []))
    for d in data.get("rejected_leads", []):
        used.update(d["leads"])
    uncovered = [lead_key(r) for r in ranked if lead_key(r) not in used]
    json.dump(uncovered, open(os.path.join(HERE, "gapcards_uncovered.json"), "w"), indent=1)

    L = ["# Gap card report", "",
         f"Cards: {len(rows)} | " + " | ".join(f"{t}: {sum(r['tier']==t for r in rows)}" for t in order), ""]
    L.append(f"Leads covered: {len(ranked)-len(uncovered)}/{len(ranked)}" + (f" ({len(uncovered)} uncovered; listed in gapcards_uncovered.json)" if uncovered else ""))
    missing = [k for k in data.get("kinds_list", []) if k not in used_k]
    L += [f"Shortlist ({len(short)}): {', '.join(short)}",
          f"Bumped by the kind cap: {', '.join(bumped) or 'none'}",
          f"Kinds on shortlist: " + ", ".join(f"{k} {n}" for k, n in used_k.items()),
          f"Kinds with no shortlisted card: {', '.join(missing) or 'none'}"]
    L += ["", "| Rank | Tier | Value | Card | Kind | Papers reached | Shortlist | Failed checks |", "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        fails = [k for k, v in r["checks"].items() if v is False] or ["-"]
        L.append(f"| {i} | {r['tier']} | {r['value']} | {r['id']} {r['title']} | {'/'.join(r['kinds'])} | {r['impact']} | {'yes' if r['shortlisted'] else ''} | {', '.join(fails)} |")
    open(os.path.join(HERE, "gapcards_report.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
