"""Content-based holdout guard: find files that state or compute the held-out joint result (design effect and
liars relaxed together), wherever they are, not only under kg/statements.

    python fields/list_experiments/pipeline/holdout_guard.py                 # scan the repo paths in holdout_rules.json
    python .../holdout_guard.py --files a.py b.json                          # scan given files (pre-push hook, seed packs)
    python .../holdout_guard.py --sentinels /outside/repo/sentinels.json     # also match held-out values

What it flags:
  combo     one line, or one engine "assumptions" list in a JSON check block, uses a design-effect relaxation and
            a liar relaxation together (DesignEffectTV + LiarCap, ...)
  setup     a statement whose links.field.setup has a held-out estimand with both relaxations
  value     a number equal (to 4 decimals) to a held-out value in the external sentinels file, or a percentage
            with at least one decimal (17.2%, 17.2 percent) equal to one at its own precision
            ({"values": [..]}, kept outside the repo); only file:line and the sentinel's index are printed
Known exposures are listed in exposure_log.json with the sha256 of each file as it was when logged; a logged
file that has not changed since is reported as 'logged' and does not fail the scan, so the guard stops new
leaks without deciding the blind-test question. A logged file that changed is flagged again.
Exit status 1 if anything not logged is found. Standard library only.
"""
import argparse, glob, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
NUM = re.compile(r"(?<![\w.])-?\d+\.\d{3,}")
PCT = re.compile(r"(?<![\w.])(\d+\.\d+)\s?(?:%|percent|per cent|pct)")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def rules():
    return json.load(open(os.path.join(HERE, "holdout_rules.json")))


def logged():
    p = os.path.join(HERE, "exposure_log.json")
    out = {}
    if os.path.exists(p):
        for e in json.load(open(p)).get("exposures", []):
            for f in e.get("repo_files", []):
                out[f["path"]] = f["sha256"]
    return out


def files_in_scope(R):
    sc = R["scan"]
    skip = [os.path.normpath(s) for s in sc["skip"]]
    for p in sc["paths"]:
        for f in sorted(glob.glob(os.path.join(ROOT, p, "**", "*"), recursive=True)):
            rel = os.path.relpath(f, ROOT)
            if not os.path.isfile(f) or os.path.splitext(f)[1] not in sc["extensions"]:
                continue
            if any(rel == s or rel.startswith(s + os.sep) for s in skip) or "__pycache__" in rel:
                continue
            yield rel


def _json_checks(obj):
    if isinstance(obj, dict):
        if "assumptions" in obj and isinstance(obj["assumptions"], list):
            yield obj["assumptions"]
        for v in obj.values():
            yield from _json_checks(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _json_checks(v)


def scan_file(rel, R, sentinels=()):
    path = os.path.join(ROOT, rel) if not os.path.isabs(rel) else rel
    de, li = R["engine_classes"]["de_relax"], R["engine_classes"]["liar_relax"]
    P = R["profile_terms"]
    hits = []
    try:
        text = open(path, encoding="utf-8").read()
    except (UnicodeDecodeError, OSError):
        return hits
    for i, line in enumerate(text.splitlines(), 1):
        if any(c in line for c in de) and any(c in line for c in li):
            hits.append((i, "combo", "design-effect and liar relaxations on one line"))
        for tok in NUM.findall(line):
            for k, v in enumerate(sentinels):
                if abs(float(tok) - float(v)) < 5e-5:
                    hits.append((i, "value", f"matches held-out sentinel #{k}"))
        for tok in PCT.findall(line):
            tol = 0.5 * 10 ** -len(tok.split(".")[1]) / 100 + 1e-12
            for k, v in enumerate(sentinels):
                if abs(float(tok) / 100 - float(v)) <= tol:
                    hits.append((i, "value", f"percentage matches held-out sentinel #{k}"))
    if path.endswith(".json"):
        try:
            obj = json.loads(text)
        except ValueError:
            obj = None
        for ass in _json_checks(obj):
            names = {(a if isinstance(a, str) else a.get("name") if isinstance(a, dict) else a[0]) for a in ass}
            if names & set(de) and names & set(li):
                hits.append((0, "combo", "engine check block relaxes design effect and liars together"))
        for s in (obj.get("statements", [obj]) if isinstance(obj, dict) else obj or []):
            st = set(((s.get("links") or {}).get("field") or {}).get("setup", [])) if isinstance(s, dict) else set()
            if st & set(P["estimands"]) and st & set(P["de_relax"]) and st & set(P["liar_relax"]):
                hits.append((0, "setup", f"statement {s.get('id')} has a held-out estimand with both relaxations"))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", nargs="*")
    ap.add_argument("--sentinels", default=os.environ.get("HOLDOUT_SENTINELS"))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    R = rules()
    sentinels = json.load(open(a.sentinels))["values"] if a.sentinels and os.path.exists(a.sentinels) else []
    log = logged()
    files = [os.path.relpath(os.path.abspath(f), ROOT) for f in a.files] if a.files else list(files_in_scope(R))
    new = known = 0
    for rel in files:
        hits = scan_file(rel, R, sentinels)
        if not hits:
            continue
        p = os.path.join(ROOT, rel)
        is_logged = rel in log and os.path.exists(p) and sha(p) == log[rel]
        if is_logged:
            known += 1
            if not a.quiet:
                print(f"logged  {rel} ({len(hits)} hit(s), unchanged since exposure_log.json)")
            continue
        new += 1
        for line, kind, msg in hits:
            print(f"HOLDOUT {rel}:{line} {kind}: {msg}")
    print(f"holdout guard: {len(files)} file(s), {new} with new hits, {known} logged exposure(s) unchanged"
          + ("" if sentinels else "; no value sentinels given"))
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
