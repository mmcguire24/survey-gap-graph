"""Run every pipeline check in one go (engine checks statements on insert: run this before pushing).

    python fields/list_experiments/pipeline/check_all.py [--sentinels /outside/repo/sentinels.json]

  1. statements_check.py      schema, links (incl. bears_on), holdout setup rule, over the field statement sets
  2. bounds/check_statements  re-run every statement's engine check block
  3. compare.py --check       the assumption implication table still holds
  4. make_prior_work --check  prior-work statements match the registry
  5. listdata                 lists_meta.json matches bounds/data/lists.json
  6. holdout_guard            no new file states or computes the held-out joint result
  7. counts lint (warning)    a settled statement that reports 'k of n' should name a script or carry a check
Exit status 1 if any of 1-6 fails. Run kg/build.py and fields/list_experiments/build.py first.
"""
import argparse, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PY = sys.executable
NOFN = re.compile(r"\b\d+ of (the )?\d+\b")


def run(name, args):
    r = subprocess.run([PY] + args, cwd=ROOT, capture_output=True, text=True)
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {name}: {tail}")
    if r.returncode:
        print("\n".join("     " + l for l in (r.stdout + r.stderr).strip().splitlines()[-15:]))
    return r.returncode == 0


def counts_lint():
    n = 0
    for f in glob.glob(os.path.join(ROOT, "kg", "statements", "**", "*.json"), recursive=True):
        s = json.load(open(f))
        if s.get("status") in ("computed", "checked", "proved") and NOFN.search(s.get("statement", "")):
            if "check" not in s and not any(e.get("script") for e in s.get("evidence", [])):
                n += 1
    print(f"warn counts lint: {n} settled statement(s) report 'k of n' with no script or check block")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sentinels", default=os.environ.get("HOLDOUT_SENTINELS"))
    a = ap.parse_args(argv)
    P = os.path.relpath(HERE, ROOT)
    ok = all([
        run("statements_check", ["fields/list_experiments/statements_check.py"]),
        run("engine checks", ["bounds/check_statements.py", "kg/statements"]),
        run("implications", [f"{P}/compare.py", "--check"]),
        run("prior work", [f"{P}/prior_work/make_prior_work.py", "--check"]),
        run("list meta", ["-c", f"import sys; sys.path.insert(0, '{P}'); import listdata as D; D.meta(); print(len(D.datasets()), 'datasets')"]),
        run("holdout guard", [f"{P}/holdout_guard.py", "--quiet"] + (["--sentinels", a.sentinels] if a.sentinels else [])),
    ])
    counts_lint()
    print("all checks passed" if ok else "some checks failed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
