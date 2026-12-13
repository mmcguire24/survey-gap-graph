# Module (no output): round-2 f1-pairs engine extension (error and breakoff types) over listlp; used by e1_error_no_rescue.py, e1b_sim.py, r1_error_checks.py. Copied 2026-12-13, engine path made relative.
"""Extended list-experiment LP (round 2, f1-pairs): adds nonstrategic response error and treated-arm breakoff to
the type model of ../../engine/listlp.py (which is imported, not edited).

Types (population shares x, sum 1):
  truthful types  (y0, y1, z, w, s)   as in listlp, plus s = 1 if the respondent would finish the treated list,
                                       s = 0 if they would break off when given the sensitive item (monotone:
                                       everyone finishes the control list; control attrition is zero or ignorable)
  error types     (e, z)               e = 'top'  reports J in control, J+1 in treatment (Blair-Chou-Imai top-biased)
                                       e = 'unif' reports uniform 0..J in control, 0..J+1 in treatment
                                       e = 'flat' reports a count from a free distribution h on 0..J in BOTH arms
                                                   (does not react to the extra item); h is an LP unknown
Observed:  control margin of all types = q0;  treated margin of stayers = t * q1 with t = P(stay) an LP variable.
Assumptions are keyword options of build(); bounds() returns the sharp [min, max] of pi = P(z = 1) or None.
"""
import os, sys, json
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.environ.get("LISTLP_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "bounds"))
sys.path.insert(0, ENG)
import listlp as L  # noqa: E402

LISTS = {d["key"]: d for d in json.load(open(os.path.join(ENG, "data", "lists.json")))["lists"]}


def data(k):
    d = LISTS[k]
    return L.ListData(d["J"], d["n0"], d["n1"], d["affirmative"], k)


class X:
    def __init__(self, d, attrition=False, errors=()):
        self.d, J = d, d.J
        self.J = J
        # top-biased error is defined on the RAW count (respondent says yes to everything). In the mirrored
        # coordinates of a non-affirmative list it becomes a report of 0 in both arms.
        self.top0, self.top1 = (J, J + 1) if d.affirmative else (0, 0)
        tt = [(y0, y1, z, w, s) for y0 in range(J + 1) for y1 in range(J + 1) for z in (0, 1) for w in (0, 1)
              for s in ((1, 0) if attrition else (1,))]
        self.nt = len(tt)
        T = np.array(tt)
        self.y0, self.y1, self.z_t, self.w, self.s = T.T
        # error types
        self.err = []
        for e in errors:
            if e == "flat":
                for z in (0, 1):
                    for y in range(J + 1):
                        self.err.append((e, z, y))
            else:
                for z in (0, 1):
                    self.err.append((e, z, None))
        self.ne = len(self.err)
        self.n = self.nt + self.ne + 1           # last variable: t = P(stay in treatment)
        self.it = self.n - 1
        self.A_eq, self.b_eq, self.A_ub, self.b_ub = [], [], [], []
        self.zero = np.zeros(self.n, bool)
        # margins
        obs1 = self.y1 + (self.z_t ^ self.w)
        for y in range(J + 1):
            row = np.zeros(self.n)
            row[:self.nt] = (self.y0 == y)
            for i, (e, z, yy) in enumerate(self.err):
                row[self.nt + i] = {"top": float(y == self.top0), "unif": 1.0 / (J + 1), "flat": float(yy == y)}[e]
            self.add_eq(row, d.q0[y])
        for y in range(J + 2):
            row = np.zeros(self.n)
            row[:self.nt] = (obs1 == y) & (self.s == 1)
            for i, (e, z, yy) in enumerate(self.err):
                row[self.nt + i] = {"top": float(y == self.top1), "unif": 1.0 / (J + 2), "flat": float(yy == y)}[e]
            row[self.it] = -d.q1[y]
            self.add_eq(row, 0.0)

    # indicator vectors over all variables
    def vec(self, t=None, e=None):
        v = np.zeros(self.n)
        if t is not None:
            v[:self.nt] = t
        if e is not None:
            for i, rec in enumerate(self.err):
                v[self.nt + i] = e(rec)
        return v

    @property
    def z(self):
        return self.vec(self.z_t, lambda r: r[1])

    def errshare(self, kind):
        return self.vec(None, lambda r: float(r[0] == kind))

    def add_eq(self, row, rhs):
        self.A_eq.append(np.asarray(row, float)); self.b_eq.append(float(rhs))

    def add_le(self, row, rhs):
        self.A_ub.append(np.asarray(row, float)); self.b_ub.append(float(rhs))

    def solve(self, c, maximize=False):
        c = np.asarray(c, float)
        bnds = [(0, 0) if zf else (0, None) for zf in self.zero]
        bnds[self.it] = (0, 1) if not self.zero[self.it] else (1, 1)
        r = linprog(-c if maximize else c, A_ub=np.array(self.A_ub) if self.A_ub else None,
                    b_ub=self.b_ub if self.A_ub else None, A_eq=np.array(self.A_eq), b_eq=self.b_eq,
                    bounds=bnds, method="highs")
        if r.status == 2:
            return None, None
        if r.status != 0:
            raise RuntimeError(r.message)
        return (-r.fun if maximize else r.fun), r.x


def build(d, eps=None, liar=None, nofc=True, top=None, unif=None, flat=None, indep=False,
          attr=None, attr_holders=False, attr_exact=None):
    """eps:   None = no design effect; float = share of truthful types with y1 != y0 at most eps; 'free' = any.
    liar:  None = no liars; float delta = liars <= delta * truthful holders (global); ('at', strata) = liars only at
           those y1 strata, uncapped; 'free' = any.
    nofc:  no false confessions.
    top/unif/flat: None = absent; float a = share at most a; ('=', a) = share exactly a.
    indep: error types independent of z (needs every error share exact: P(z=1, e) = a_e * pi).
    attr:  None = no breakoff; float r = breakoff share (of everyone) at most r; attr_exact = exactly r.
    attr_holders: breakoff only among holders (z = 1)."""
    errs = [k for k, v in (("top", top), ("unif", unif), ("flat", flat)) if v is not None]
    m = X(d, attrition=(attr is not None or attr_exact is not None), errors=errs)
    tz = np.zeros(m.n); tz[:m.nt] = 1
    moved = m.vec((m.y0 != m.y1).astype(float))
    if eps is None:
        m.zero[:m.nt] |= m.y0 != m.y1
    elif eps != "free":
        m.add_le(moved, eps)
    liar_t = (m.z_t == 1) & (m.w == 1)
    if liar is None:
        m.zero[:m.nt] |= liar_t
    elif isinstance(liar, tuple) and liar[0] == "at":
        m.zero[:m.nt] |= liar_t & ~np.isin(m.y1, liar[1])
    elif liar != "free":
        m.add_le(m.vec(liar_t.astype(float)) - liar * m.vec(m.z_t.astype(float)), 0.0)
    if nofc:
        m.zero[:m.nt] |= (m.z_t == 0) & (m.w == 1)
    pis = m.z
    for k, v in (("top", top), ("unif", unif), ("flat", flat)):
        if v is None:
            continue
        sh = m.errshare(k)
        if isinstance(v, tuple):
            m.add_eq(sh, v[1])
            if indep:
                m.add_eq(m.vec(None, lambda r, k=k: float(r[0] == k and r[1] == 1)) - v[1] * pis, 0.0)
        else:
            assert not indep, "independence needs exact error shares (grid over them)"
            m.add_le(sh, v)
    if attr is None and attr_exact is None:
        m.zero[m.it] = True
    else:
        m.zero[:m.nt] |= False
        if attr_holders:
            m.zero[:m.nt] |= (m.s == 0) & (m.z_t == 0)
        st = np.zeros(m.n); st[:m.nt] = (m.s == 0)
        if attr_exact is not None:
            m.add_eq(st, attr_exact)
        else:
            m.add_le(st, attr)
    # t equals the stayer share (implied by margins, stated for clarity)
    row = m.vec((m.s == 1).astype(float), lambda r: 1.0); row[m.it] = -1.0
    m.add_eq(row, 0.0)
    return m


def bounds(d, **kw):
    m = build(d, **kw)
    lo, _ = m.solve(m.z)
    if lo is None:
        return None
    hi, _ = m.solve(m.z, maximize=True)
    return (lo, hi)


def min_of(d, share, **kw):
    """smallest value of share(m) . x over feasible models (None if none)."""
    m = build(d, **kw)
    v, _ = m.solve(share(m))
    return v


def moved(m):
    return m.vec((m.y0 != m.y1).astype(float))


def stayloss(m):
    return m.vec((m.s == 0).astype(float)) if hasattr(m, "s") else None


def bounds_indep_grid(d, kinds=("top",), amax=0.05, n=21, **kw):
    """Union over exact error shares on a grid of [0, amax] (each kind), with error independent of z."""
    grid = np.linspace(0, amax, n)
    lo, hi = np.inf, -np.inf
    import itertools
    for vals in itertools.product(grid, repeat=len(kinds)):
        args = dict(kw)
        for k, a in zip(kinds, vals):
            args[k] = ("=", float(a))
        b = bounds(d, indep=True, **args)
        if b is not None:
            lo, hi = min(lo, b[0]), max(hi, b[1])
    return None if lo == np.inf else (lo, hi)
