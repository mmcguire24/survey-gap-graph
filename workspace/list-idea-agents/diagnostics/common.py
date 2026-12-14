"""Shared helpers for the diagnostics idea agent. Imports the engine read-only; writes nothing outside this folder."""
import csv, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(HERE), "engine")
sys.path.insert(0, ENGINE)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENGINE, "data", "lists.json")))["lists"]}
SUMMARY = {r["key"]: r for r in csv.DictReader(open(os.path.join(ENGINE, "data", "m15_summary.csv"), encoding="utf-8"))}
KEYS31 = [k for k in LISTS if k != "RIS16_yes"]


def num(s):
    if s in ("", None):
        return None
    return np.inf if s == "inf" else float(s)


def data(k, n0=None, n1=None):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"] if n0 is None else n0, d["n1"] if n1 is None else n1, d["affirmative"], k)


def boot(k, rng):
    """Multinomial resample of both arms in the list's ORIGINAL coding."""
    d = LISTS[k]
    n0, n1 = np.asarray(d["n0"]), np.asarray(d["n1"])
    b0 = rng.multinomial(n0.sum(), n0 / n0.sum())
    b1 = rng.multinomial(n1.sum(), n1 / n1.sum())
    return data(k, b0, b1)


def fragility(dt, c, base=(), which="any"):
    """Smallest share of respondents that must break a standard assumption for some model to have pi <= c.
    which = 'any' : moved (design effect) OR false confessor; liars unrestricted (they only raise pi).
    which = 'eps' : moved only, no false confessions (= breakdown_design_effect).
    which = 'gamma': false confessors only (share of all respondents), no design effect.
    Returns np.inf when no model reaches pi <= c."""
    extra = list(base) + [L.PrevalenceAtMost(c)]
    if which == "eps":
        extra.append(L.NoFalseConfessions())
        f = lambda m: m.moved
    elif which == "gamma":
        extra.append(L.NoDesignEffect())
        f = lambda m: m.confessor
    else:
        f = lambda m: np.maximum(m.moved, m.confessor)
    v = L.min_share(dt, extra, f)
    return np.inf if v is None else v
