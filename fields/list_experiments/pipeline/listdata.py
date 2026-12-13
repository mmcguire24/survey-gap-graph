"""Typed loader for bounds/data/lists.json: one place that knows which lists are the same data, share a control
arm, or are coded 'no', so a script cannot count Mississippi twice or average two lists that share controls.

    import listdata as D
    d = D.load("RIS16", coordinate="engine")      # ListData; coordinate must be named ("engine" or "raw")
    D.datasets()                                  # 31 keys, one per dataset (RIS16_yes dropped as a duplicate)
    D.independent(["KCG97_1", "KCG97_2"])         # raises DependenceError: shared control arm
    D.dedupe(rows, key=("estimate", "se", "n"))   # drops rows that repeat the same numbers (BCM 2020 vote-buying)

Every failure here was a real miss in the round 1-2 idea work (method-improvements/own-misses/NOTES.md, K2).
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
LISTS_PATH = os.path.join(ROOT, "bounds", "data", "lists.json")
META_PATH = os.path.join(HERE, "lists_meta.json")


class DependenceError(ValueError):
    pass


def _raw():
    return {d["key"]: d for d in json.load(open(LISTS_PATH))["lists"]}


def meta(check=True):
    m = json.load(open(META_PATH))
    if check:
        sha = hashlib.sha256(open(LISTS_PATH, "rb").read()).hexdigest()
        if sha != m["lists_sha256"]:
            raise RuntimeError("bounds/data/lists.json changed since lists_meta.json was written; update the meta")
    return {r["key"]: r for r in m["lists"]}


def load(key, coordinate):
    """coordinate='engine': ListData as the bounds engine sees it ('no' lists mirrored, target = sensitive answer).
    coordinate='raw': the counts as fielded, as a dict. There is no default, because the round-2 slips came from
    reading one coordinate as the other."""
    if coordinate not in ("engine", "raw"):
        raise ValueError("coordinate must be 'engine' or 'raw'")
    d = _raw()[key]
    if coordinate == "raw":
        return dict(d, meta=meta()[key])
    sys.path.insert(0, os.path.join(ROOT, "bounds"))
    import listlp as L
    return L.ListData(d["J"], d["n0"], d["n1"], d.get("affirmative", True), key)


def datasets():
    """One key per dataset: the first key (sorted) of each dataset_id."""
    seen, out = set(), []
    for k, r in sorted(meta().items()):
        if r["dataset_id"] not in seen:
            seen.add(r["dataset_id"]); out.append(k)
    return out


def independent(keys):
    """Raise DependenceError if two of the keys are one dataset or share a control arm; returns keys otherwise."""
    M = meta()
    for field in ("dataset_id", "control_arm_id"):
        by = {}
        for k in keys:
            by.setdefault(M[k][field], []).append(k)
        dup = {v: ks for v, ks in by.items() if len(ks) > 1}
        if dup:
            raise DependenceError(f"same {field}: " + "; ".join(", ".join(ks) for ks in dup.values()))
    return list(keys)


def dedupe(rows, key=("estimate", "se", "n"), ndigits=6):
    """Drop rows whose key fields repeat an earlier row (after rounding); returns (kept, dropped)."""
    seen, kept, dropped = set(), [], []
    for r in rows:
        k = tuple(round(r[f], ndigits) if isinstance(r[f], float) else r[f] for f in key)
        (dropped if k in seen else kept).append(r)
        seen.add(k)
    return kept, dropped
