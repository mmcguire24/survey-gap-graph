"""Shared pieces for the f2-transfer agent (round 2): a generic latent-type LP over named potential outcomes,
blocks for several populations (cells or arms) sharing population-level constraints, and data loaders.
numpy + scipy (HiGHS) only. Reads ../../../engine/data/lists.json and downloaded data; writes nothing outside
this folder."""
import csv, gzip, io, itertools, json, os, sys
import numpy as np
from scipy.optimize import linprog
from scipy import sparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENGINE = os.path.abspath(os.path.join(ROOT, "..", "..", "engine"))
sys.path.insert(0, ENGINE)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENGINE, "data", "lists.json")))["lists"]}
CRAN = os.path.abspath(os.path.join(ROOT, "..", "..", "econ-imports", "dl_cran", "list", "data"))
RES = os.path.join(ROOT, "results")


class Block:
    """One population (cell or arm): types = product of named ranges; columns offset inside a bigger LP."""

    def __init__(self, names, ranges, weight=1.0, label=""):
        T = np.array(list(itertools.product(*ranges)), dtype=int)
        self.T, self.names, self.w, self.label = T, names, float(weight), label
        self.v = {n: T[:, i] for i, n in enumerate(names)}
        self.n = len(T)
        self.off = 0

    def __getitem__(self, k):
        return self.v[k]


class LP:
    """Several blocks; within-block shares sum to 1 per block via observed margins. Rows are dicts
    block_index -> vector over that block's types."""

    def __init__(self, blocks):
        self.B = blocks
        off = 0
        for b in blocks:
            b.off = off; off += b.n
        self.N = off
        self.eq_rows, self.eq_rhs, self.ub_rows, self.ub_rhs = [], [], [], []
        self.zero = np.zeros(self.N, bool)

    def vec(self, parts):
        x = np.zeros(self.N)
        for i, v in parts.items():
            b = self.B[i]
            x[b.off:b.off + b.n] += np.asarray(v, float)
        return x

    def eq(self, parts, rhs):
        self.eq_rows.append(self.vec(parts)); self.eq_rhs.append(float(rhs))

    def le(self, parts, rhs=0.0):
        self.ub_rows.append(self.vec(parts)); self.ub_rhs.append(float(rhs))

    def observe(self, i, obs, q):
        """Block i, observed cell index vector obs over its types, observed shares q (sum 1)."""
        for c, qc in enumerate(q):
            self.eq({i: (obs == c)}, qc)

    def kill(self, i, mask):
        b = self.B[i]
        self.zero[b.off:b.off + b.n] |= np.asarray(mask, bool)

    def solve(self, c, maximize=False):
        c = np.asarray(c, float)
        A_eq = sparse.csr_matrix(np.array(self.eq_rows)) if self.eq_rows else None
        A_ub = sparse.csr_matrix(np.array(self.ub_rows)) if self.ub_rows else None
        bnds = np.column_stack([np.zeros(self.N), np.where(self.zero, 0.0, np.inf)])
        r = linprog(-c if maximize else c, A_ub=A_ub, b_ub=self.ub_rhs if self.ub_rows else None,
                    A_eq=A_eq, b_eq=self.eq_rhs, bounds=bnds, method="highs")
        if r.status == 2:
            return None, None
        if r.status != 0:
            raise RuntimeError(r.message)
        return (-r.fun if maximize else r.fun), r.x

    def range(self, c):
        lo, _ = self.solve(c)
        if lo is None:
            return None
        hi, _ = self.solve(c, maximize=True)
        return (lo, hi)


# ------------------------------------------------------------------ data

def list_shares(key):
    d = LISTS[key]
    n0, n1 = np.asarray(d["n0"], float), np.asarray(d["n1"], float)
    if not d["affirmative"]:
        n0, n1 = n0[::-1], n1[::-1]
    return d["J"], n0 / n0.sum(), n1 / n1.sum()


def _read_tab(name):
    p = os.path.join(CRAN, name)
    raw = gzip.open(p, "rt").read() if p.endswith(".gz") else open(p).read()
    rows = list(csv.reader(io.StringIO(raw), delimiter="\t" if "\t" in raw.splitlines()[0] else " "))
    head = rows[0]
    out = []
    for r in rows[1:]:
        r = [x for x in r if x != ""]
        vals = r[1:] if len(r) == len(head) + 1 else r
        out.append(dict(zip(head, vals)))
    return out


def _num(v):
    if v in ("NA", ""):
        return np.nan
    if v in ("TRUE", "FALSE"):
        return float(v == "TRUE")
    try:
        return float(v)
    except ValueError:
        return np.nan


def cran(name):
    """race (KCG97_1), affirm (KCG97_2), mexico, mis from the CRAN list package (read as data)."""
    if name == "mexico":
        rows = _read_tab("mexico.tab")
        rows = [{k.replace("mex.", ""): v for k, v in r.items()} for r in rows]
        out = {k: np.array([_num(r[k]) for r in rows]) for k in rows[0] if k not in ("state",)}
        out["y"], out["treat"] = out["y.all"], out["t"]
        return out
    rows = _read_tab(f"{name}.tab.gz")
    keys = [k for k in rows[0] if k != "state"]
    out = {k: np.array([_num(r[k]) for r in rows]) for k in keys}
    if name == "mis":
        keep = out["list.data"] == 1
        out = {k: v[keep] for k, v in out.items()}
    return out


def london():
    """Kuhn and Vivyan (2021) London 2017 turnout list (bayeslist package data). Sensitive answer = did NOT vote.
    Returns dict with y (count), t (treated), truth (1 = validated NONvoter, nan if unvalidated), dq (1 = says did
    not vote on the control-group direct question), base (1 = says did not vote on the post-election panel
    question), and covariates."""
    sys.path.insert(0, HERE)
    import rdata
    d = rdata.load(os.path.join(ROOT, "dl", "bayeslist", "bayeslist", "data", "london.rda"))["london"]
    out = {"y": d["listCount"], "t": d["listTreat"],
           "truth": 1 - d["validturnout"], "dq": 1 - d["direct"], "base": 1 - d["baselineTurnout"],
           "age": d["age"], "agegrp": d["agegrp"], "gender": d["gender"], "grade": d["social_grade"],
           "qual": d["qual"], "qtime": d["qtime"], "comfort": d["comfort"],
           "recall1": d["recallfirst.hand.correct"], "recall2": d["recalllast.hand.correct"]}
    return out


def counts(y, t, J, mirror=False):
    """Control and treated count shares (target coordinates). mirror: sensitive answer is 'no' to the item."""
    y = np.asarray(y, float); t = np.asarray(t, float)
    ok = ~np.isnan(y) & ~np.isnan(t)
    y, t = y[ok], t[ok]
    if mirror:
        y = np.where(t == 1, J + 1 - y, J - y)
    n0 = np.bincount(y[t == 0].astype(int), minlength=J + 1)[:J + 1].astype(float)
    n1 = np.bincount(y[t == 1].astype(int), minlength=J + 2)[:J + 2].astype(float)
    return n0, n1


def dumpjson(obj, name):
    os.makedirs(RES, exist_ok=True)
    json.dump(obj, open(os.path.join(RES, name), "w"), indent=1, default=lambda o: float(o) if np.isscalar(o) else str(o))
