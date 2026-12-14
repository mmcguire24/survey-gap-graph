"""Lint idea records before refuters see them (own-misses A1, failure kinds K1-K5).

    python lint_ideas.py path/to/ideas.json [more.json ...]       # exit 1 on any error

Checks every idea against headline_schema.json, then these rules, each from a real miss:
  missing field              each headline names estimand, denominator, comparator, sampling, scope, ...
  true by construction       dgp_builds_in shares an assumption with tested_assumption (DES1, F2T-A)
  units                      denominator must be a known population; a comparator naming an engine parameter
                             whose population differs from the headline's is flagged (a liar cap is a share of holders)
  universal claim            'all', 'every', 'never', ... in a headline or statement needs scope with n of n and a script
  N of N without script      'k of n' in a headline needs a script
  sampling                   a point estimate with no uncertainty cannot carry a 'significant' or 'reject' word
  ademp                      ideas with a simulation give aims, DGMs, estimands, methods, performance measures
Warnings do not fail the lint. Standard library only.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import units  # noqa: E402

S = json.load(open(os.path.join(HERE, "headline_schema.json")))
NOFN = re.compile(r"\b(\d+)\s+(of|/)\s+(\d+)\b")


def _words(text, words):
    t = " " + re.sub(r"[^a-z ]", " ", (text or "").lower()) + " "
    return [w for w in words if f" {w} " in t]


def lint_idea(idea):
    errs, warns = [], []
    iid = idea.get("id", "?")
    for k in S["idea_required"]:
        if k not in idea:
            errs.append(f"{iid}: missing {k}")
    for i, h in enumerate(idea.get("headlines", [])):
        w = f"{iid} headline {i + 1}"
        for k in S["headline_required"]:
            if k not in h or h[k] in (None, ""):
                errs.append(f"{w}: missing {k}")
        built = set(h.get("dgp_builds_in") or [])
        tested = set(h.get("tested_assumption") or [])
        if built & tested:
            errs.append(f"{w}: true by construction: the DGP builds in {sorted(built & tested)}, the assumption it tests")
        den = h.get("denominator")
        if den and den not in S["denominators"]:
            errs.append(f"{w}: denominator {den!r} not in {S['denominators']}")
        comp = str(h.get("comparator_at_equal_slack", ""))
        for cls in units.PARAMS:
            if cls in comp and den in units.POPULATIONS and units.population(cls) != den:
                warns.append(f"{w}: comparator uses {cls} (a share of {units.population(cls)}) but the headline is a share of {den}")
        if h.get("sampling") and h["sampling"] not in S["sampling"]:
            errs.append(f"{w}: sampling {h['sampling']!r} not in {S['sampling']}")
        if h.get("sided") and h["sided"] not in S["sided"]:
            errs.append(f"{w}: sided {h['sided']!r} not in {S['sided']}")
        text = " ".join(str(h.get(k, "")) for k in ("value", "estimand", "claim"))
        uni = _words(text, S["universal_words"])
        if uni and not (NOFN.search(str(h.get("scope", ""))) and h.get("script")):
            errs.append(f"{w}: universal claim ({', '.join(uni)}) needs scope 'n of n datasets' and a script")
        if NOFN.search(text + " " + str(h.get("scope", ""))) and not h.get("script"):
            errs.append(f"{w}: 'k of n' count with no script")
        if h.get("sampling") == "point estimate" and _words(text, ["significant", "reject", "rejects", "rejected"]):
            errs.append(f"{w}: test language on a point estimate with no uncertainty")
        if h.get("sampling") == "population" and str(h.get("estimator", "")).lower() not in ("identification", "population", ""):
            warns.append(f"{w}: sampling says population but the estimator is {h.get('estimator')!r}")
    if any(h.get("dgp_builds_in") for h in idea.get("headlines", [])):
        ad = idea.get("ademp") or {}
        for k in S["ademp_required"]:
            if not ad.get(k):
                errs.append(f"{iid}: simulation without ADEMP {k}")
    uni = _words(idea.get("statement", ""), S["universal_words"])
    if uni:
        warns.append(f"{iid}: statement uses {', '.join(uni)}; check its scope")
    return errs, warns


def main(paths):
    E = W = 0
    for p in paths:
        d = json.load(open(p))
        ideas = d.get("ideas", d) if isinstance(d, dict) else d
        for idea in ideas:
            e, w = lint_idea(idea)
            E += len(e); W += len(w)
            for x in e:
                print(f"ERROR {p}: {x}")
            for x in w:
                print(f"WARN  {p}: {x}")
    print(f"lint_ideas: {E} error(s), {W} warning(s)")
    return 1 if E else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
