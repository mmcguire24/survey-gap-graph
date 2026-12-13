"""Build the seed pack for idea agents from the claims graph, by script (own-miss E2: the round-2 seed pack was
assembled by hand and named the held-out result).

    python seed_pack.py OUT_DIR [--sentinels /outside/repo/sentinels.json]

Writes OUT_DIR/known_results.json (settled and refuted statements by id, plain sentence, status, novelty) and
OUT_DIR/prior_work.json (registry entries: cite, what each establishes, mechanisms). Every item goes through
holdout_guard.scan_file first; anything it flags is left out and counted, never printed. The pack carries no
persona and no ranking. Then the whole folder is scanned again; the script fails if anything is flagged.
"""
import argparse, glob, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import holdout_guard as G  # noqa: E402

ROOT = G.ROOT


def _flagged(obj, R, sentinels):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(obj, f)
    try:
        return bool(G.scan_file(f.name, R, sentinels))
    finally:
        os.unlink(f.name)


def build(out, sentinels=()):
    R = G.rules()
    os.makedirs(out, exist_ok=True)
    known, dropped = [], 0
    for f in sorted(glob.glob(os.path.join(ROOT, "kg", "statements", "**", "*.json"), recursive=True)):
        s = json.load(open(f))
        if s.get("status") not in ("proved", "computed", "checked", "refuted", "disputed"):
            continue
        if _flagged(s, R, sentinels):
            dropped += 1
            continue
        known.append(dict(id=s["id"], status=s["status"], plain=s.get("plain") or s["statement"][:300],
                          novelty=(s.get("novelty") or {}).get("status")))
    reg = json.load(open(os.path.join(HERE, "prior_work", "registry.json")))["works"]
    pw = [dict(key=w["key"], cite=w["cite"], establishes=w["establishes"], mechanisms=w["mechanisms"]) for w in reg
          if not _flagged(w, R, sentinels)]
    json.dump(dict(about="Known results from the claims graph, by statement id. Built by seed_pack.py; items the holdout "
                   "guard flags are left out.", left_out=dropped, results=known),
              open(os.path.join(out, "known_results.json"), "w"), indent=1)
    json.dump(dict(about="Prior work by mechanism (prior_work/registry.json).", works=pw),
              open(os.path.join(out, "prior_work.json"), "w"), indent=1)
    hits = [h for p in glob.glob(os.path.join(out, "*")) for h in G.scan_file(p, R, sentinels)]
    return len(known), len(pw), dropped, hits


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--sentinels", default=os.environ.get("HOLDOUT_SENTINELS"))
    a = ap.parse_args()
    sent = json.load(open(a.sentinels))["values"] if a.sentinels and os.path.exists(a.sentinels) else []
    n, m, d, hits = build(a.out, sent)
    print(f"seed pack: {n} known results, {m} prior-work entries, {d} statement(s) left out by the holdout guard")
    if hits:
        print("HOLDOUT hits in the pack after filtering; not usable"); sys.exit(1)
