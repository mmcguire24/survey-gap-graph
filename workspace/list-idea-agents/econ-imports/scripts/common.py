"""Shared helpers for the econ-imports idea agent: load the 32 lists, the covariate microdata from the CRAN `list`
package (race = KCG97_1, affirm = KCG97_2, mexico = CRAN_mexico, mis = CRAN_mis), and a block LP that couples
per-covariate-cell latent-type models through population-level constraints."""
import csv, gzip, io, json, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENGINE = os.path.join(os.path.dirname(ROOT), "engine")
sys.path.insert(0, ENGINE)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENGINE, "data", "lists.json")))["lists"]}
DATA = os.path.join(ROOT, "dl_cran", "list", "data")


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


def _read_tab(name):
    p = os.path.join(DATA, name)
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
    return float(v)


def microdata(name):
    """Return dict of numpy arrays: y, treat, and covariates. name in race, affirm, mexico, mis."""
    if name == "mexico":
        rows = _read_tab("mexico.tab")
        rows = [{k.replace("mex.", ""): v for k, v in r.items()} for r in rows]
        out = {k: np.array([_num(r[k]) for r in rows]) for k in rows[0] if k not in ("state",)}
        out["y"], out["treat"] = out["y.all"], out["t"]
        return out
    rows = _read_tab(f"{name}.tab.gz")
    keys = [k for k in rows[0] if k != "state"]
    out = {k: np.array([_num(r[k]) for r in rows]) for k in keys}
    if name == "mis":   # rows with list data only
        keep = out["list.data"] == 1
        out = {k: v[keep] for k, v in out.items()}
    return out


def counts(y, t, J):
    n0 = np.bincount(y[t == 0].astype(int), minlength=J + 1)[:J + 1]
    n1 = np.bincount(y[t == 1].astype(int), minlength=J + 2)[:J + 2]
    return n0, n1


class CellLP:
    """Block LP: one latent-type model per covariate cell k (weight p_k), coupled by population constraints.
    Each cell model is a listlp.Model built from that cell's q0, q1 (randomisation makes X independent of
    assignment, so cell margins are identified). Variables are cell type shares x_k (sum to 1 in each cell);
    population shares are sum_k p_k x_k."""

    def __init__(self, cells, weights, per_cell_assumptions=()):
        self.models = []
        for d in cells:
            m = L.Model(d)
            for a in per_cell_assumptions:
                a.apply(m)
            self.models.append(m)
        self.p = np.asarray(weights, float) / np.sum(weights)
        self.nt = len(self.models[0].T)
        self.K = len(cells)
        self.N = self.nt * self.K
        self.A_ub, self.b_ub, self.A_eq, self.b_eq = [], [], [], []
        for k, m in enumerate(self.models):
            for row, rhs in zip(m.A_eq, m.b_eq):
                self.A_eq.append(self.embed(k, row)); self.b_eq.append(rhs)
            for row, rhs in zip(m.A_ub, m.b_ub):
                self.A_ub.append(self.embed(k, row)); self.b_ub.append(rhs)
        self.zero = np.concatenate([m.zero for m in self.models])

    def embed(self, k, row):
        v = np.zeros(self.N); v[k * self.nt:(k + 1) * self.nt] = row; return v

    def pop(self, f):
        """f(model) -> type vector; returns population-level row sum_k p_k f_k . x_k"""
        return np.concatenate([self.p[k] * np.asarray(f(m), float) for k, m in enumerate(self.models)])

    def cell(self, k, f):
        return self.embed(k, f(self.models[k]))

    def le(self, row, rhs=0.0):
        self.A_ub.append(np.asarray(row, float)); self.b_ub.append(float(rhs))

    def eq(self, row, rhs=0.0):
        self.A_eq.append(np.asarray(row, float)); self.b_eq.append(float(rhs))

    def solve(self, c, maximize=False):
        c = np.asarray(c, float)
        bnds = [(0, 0) if zf else (0, None) for zf in self.zero]
        r = linprog(-c if maximize else c, A_ub=np.array(self.A_ub) if self.A_ub else None,
                    b_ub=self.b_ub if self.A_ub else None, A_eq=np.array(self.A_eq), b_eq=self.b_eq,
                    bounds=bnds, method="highs")
        if r.status == 2:
            return None, None
        if r.status != 0:
            raise RuntimeError(r.message)
        return (-r.fun if maximize else r.fun), r.x

    def bounds(self):
        z = self.pop(lambda m: m.z)
        lo, _ = self.solve(z)
        if lo is None:
            return None
        hi, _ = self.solve(z, maximize=True)
        return lo, hi


def pop_tv(c, eps):
    c.le(c.pop(lambda m: m.moved), eps)


def pop_liarcap(c, delta):
    c.le(c.pop(lambda m: m.liar - delta * m.z), 0.0)


def pop_nofc(c):
    c.zero |= np.concatenate([m.confessor > 0 for m in c.models])
