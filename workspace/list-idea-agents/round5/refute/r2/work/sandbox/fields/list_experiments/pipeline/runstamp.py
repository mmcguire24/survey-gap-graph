"""Run-stamped outputs: every script run writes into results/<stamp>/ with a manifest, so a re-run never
overwrites the numbers a statement cites (own-miss K9: re-running refuter scripts rewrote r1_results.json and
r2_results.json after their NOTES were written).

    from runstamp import Run
    with Run(__file__, data=["bounds/data/lists.json"], seed=1) as run:
        ...
        run.save("results.json", obj)          # results/<stamp>/results.json
    # manifest.json: script path and sha256, data sha256s, argv, seed, python, git commit, start/end, files written

    python runstamp.py verify results/<stamp>   # re-hash the script and data; say what changed since the run

A statement that reports "N of N" checks names the script and the stamp in its evidence (lint_ideas.py and
statements_lint.py warn when it does not).
"""
import datetime, hashlib, json, os, platform, subprocess, sys


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def _git(cwd):
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=cwd, capture_output=True, text=True).stdout.strip() or None
    except OSError:
        return None


class Run:
    def __init__(self, script, data=(), seed=None, root=None, stamp=None):
        self.script = os.path.abspath(script)
        self.base = os.path.abspath(root or os.path.join(os.path.dirname(self.script), "results"))
        now = datetime.datetime.now(datetime.timezone.utc)
        self.stamp = stamp or now.strftime("%Y%m%dT%H%M%S%fZ") + "-" + _sha(self.script)[:8]
        self.dir = os.path.join(self.base, self.stamp)
        self.data = [os.path.abspath(d) for d in data]
        self.manifest = dict(stamp=self.stamp, script=self.script, script_sha256=_sha(self.script),
                             data={d: _sha(d) for d in self.data}, argv=sys.argv[1:], seed=seed,
                             python=platform.python_version(), git_commit=_git(os.path.dirname(self.script)),
                             started=now.isoformat(), files=[])

    def __enter__(self):
        os.makedirs(self.dir, exist_ok=False)
        return self

    def path(self, name):
        p = os.path.join(self.dir, name)
        if os.path.exists(p):
            raise FileExistsError(f"{p} already written in this run")
        self.manifest["files"].append(name)
        return p

    def save(self, name, obj):
        with open(self.path(name), "w") as f:
            json.dump(obj, f, indent=1, default=str)

    def __exit__(self, exc_type, exc, tb):
        self.manifest["ended"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        self.manifest["status"] = "ok" if exc_type is None else f"error: {exc_type.__name__}: {exc}"
        self.manifest["outputs"] = {n: _sha(os.path.join(self.dir, n)) for n in self.manifest["files"]
                                    if os.path.exists(os.path.join(self.dir, n))}
        with open(os.path.join(self.dir, "manifest.json"), "w") as f:
            json.dump(self.manifest, f, indent=1)
        return False


def verify(run_dir):
    m = json.load(open(os.path.join(run_dir, "manifest.json")))
    problems = []
    for p, h in [(m["script"], m["script_sha256"])] + list(m["data"].items()):
        if not os.path.exists(p):
            problems.append(f"missing {p}")
        elif _sha(p) != h:
            problems.append(f"changed since the run: {p}")
    for n, h in m.get("outputs", {}).items():
        q = os.path.join(run_dir, n)
        if not os.path.exists(q) or _sha(q) != h:
            problems.append(f"output edited after the run: {n}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "verify":
        probs = verify(sys.argv[2])
        print("\n".join(probs) or "unchanged")
        sys.exit(1 if probs else 0)
    print(__doc__)
