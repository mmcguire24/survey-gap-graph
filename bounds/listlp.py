"""Sharp bounds for list experiments by linear programming over latent response types.

One engine for every assumption set: each assumption is a linear restriction on the shares of latent types, the
observed count distributions are linear equalities, so the sharp identified set of the prevalence is the interval
between two linear programs, and an empty feasible set means the data refute the assumptions.

Data (identification analysis, population shares):
    J        number of control items
    q0[y]    P(Y = y | control),   y = 0..J
    q1[y]    P(Y = y | treatment), y = 0..J+1
Lists whose sensitive answer is "no" (affirmative=False) are mirrored (control J - y, treated J + 1 - y), so the
target is always the share holding the sensitive answer.

Latent type t = (y0, y1, z, w):
    y0  control-item count if assigned to control
    y1  control-item count if assigned to treatment (y1 != y0 is a design effect)
    z   holds the sensitive trait
    w   misreports the sensitive item: a liar if z = 1 (leaves it out), a false confessor if z = 0 (counts it)
Observed count: control -> y0; treatment -> y1 + (z XOR w). Target: pi = P(z = 1).

Assumptions (classes below; vocab ids in kg/vocab.json where one exists):
    NoDesignEffect                 y1 = y0 for everyone                          A.no_design_effect
    DesignEffectTV(eps)            P(y1 != y0) <= eps                            relaxes A.no_design_effect
    DesignEffectMean(eta)          |E[y1 - y0]| <= eta                           relaxes A.no_design_effect
    DesignEffectSign("down"|"up")  only y1 <= y0 (deflation) or y1 >= y0
    NoLiars                        P(z = 1, w = 1) = 0                           A.no_liars
    LiarCap(delta, scope)          P(w = 1 | z = 1) <= delta ("global"), or within each y1 stratum ("stratum")
    LiarsOnlyAt(strata)            liars only where y1 is in strata (Blair-Imai 2012 ceiling {J} / floor {0})
    NoFalseConfessions             P(z = 0, w = 1) = 0                           A.no_overreport
    FalseConfessionCap(gamma, scope)  P(w = 1 | z = 0) <= gamma, global or per y1 stratum
    PrevalenceAtMost(c) / PrevalenceAtLeast(c)  used for breakdown questions

Main entry points:
    bounds(data, assumptions)          -> Result(feasible, lower, upper)
    type_ranges(data, assumptions)     -> sharp range of P(y0 = y, z) for every (y, z)
    min_share(data, assumptions, f)    -> smallest value of a linear share f (e.g. the design-effect share) that
                                          keeps the model feasible; min_design_effect() is eps_min
    breakdown(data, assumptions, param_factory, c)  -> largest parameter value at which the claim pi > c survives
    li2019(data, extra)                -> Li (2019) bounds: lambda = largest liar share the top stratum can hold,
                                          then the stratum liar cap at lambda
    lattice(data, menu)                -> bounds for every subset of a menu of assumptions
Needs numpy and scipy (HiGHS). Nothing here reads or writes repository files.
"""
from dataclasses import dataclass, field
from itertools import combinations
import numpy as np
from scipy.optimize import linprog

TOL = 1e-9


# ---------------------------------------------------------------- data

@dataclass
class ListData:
    J: int
    n0: list          # control counts or shares, y = 0..J
    n1: list          # treated counts or shares, y = 0..J+1
    affirmative: bool = True
    key: str = ""

    def __post_init__(self):
        n0, n1 = np.asarray(self.n0, float), np.asarray(self.n1, float)
        if len(n0) != self.J + 1 or len(n1) != self.J + 2:
            raise ValueError(f"{self.key}: need J+1 control and J+2 treated cells, got {len(n0)} and {len(n1)}")
        if not self.affirmative:
            n0, n1 = n0[::-1].copy(), n1[::-1].copy()
        self.q0, self.q1 = n0 / n0.sum(), n1 / n1.sum()

    @property
    def dim(self):
        return float(np.arange(self.J + 2) @ self.q1 - np.arange(self.J + 1) @ self.q0)


# ---------------------------------------------------------------- the LP

class Model:
    """Latent types and the linear system for one ListData. Assumptions add rows or zero out types."""

    def __init__(self, data):
        self.data, self.J = data, data.J
        J = data.J
        self.T = np.array([(y0, y1, z, w) for y0 in range(J + 1) for y1 in range(J + 1)
                           for z in (0, 1) for w in (0, 1)])
        y0, y1, z, w = self.T.T
        self.y0, self.y1, self.z, self.w = y0, y1, z, w
        self.obs1 = y1 + (z ^ w)
        self.A_eq = [(y0 == y).astype(float) for y in range(J + 1)] + \
                    [(self.obs1 == y).astype(float) for y in range(J + 2)]
        self.b_eq = list(data.q0) + list(data.q1)
        self.A_ub, self.b_ub = [], []
        self.zero = np.zeros(len(self.T), bool)          # types forced to share 0

    # handy indicator vectors over types
    @property
    def liar(self):
        return ((self.z == 1) & (self.w == 1)).astype(float)

    @property
    def confessor(self):
        return ((self.z == 0) & (self.w == 1)).astype(float)

    @property
    def moved(self):
        return (self.y0 != self.y1).astype(float)

    def add_le(self, row, rhs=0.0):
        self.A_ub.append(np.asarray(row, float)); self.b_ub.append(float(rhs))

    def add_eq(self, row, rhs=0.0):
        self.A_eq.append(np.asarray(row, float)); self.b_eq.append(float(rhs))

    def solve(self, c, maximize=False):
        """Optimise c . x; returns (value, x) or (None, None) if infeasible."""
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


# ---------------------------------------------------------------- assumptions

class Assumption:
    vocab = None          # id in kg/vocab.json this assumption is, if any
    relaxes = None        # id it is a relaxation of, if any

    def apply(self, m):
        raise NotImplementedError

    def __repr__(self):
        args = ", ".join(f"{k}={v}" for k, v in vars(self).items())
        return f"{type(self).__name__}({args})"


class NoDesignEffect(Assumption):
    vocab = "A.no_design_effect"

    def apply(self, m):
        m.zero |= m.y0 != m.y1


class DesignEffectTV(Assumption):
    relaxes = "A.no_design_effect"

    def __init__(self, eps):
        self.eps = eps

    def apply(self, m):
        m.add_le(m.moved, self.eps)


class DesignEffectMean(Assumption):
    relaxes = "A.no_design_effect"

    def __init__(self, eta):
        self.eta = eta

    def apply(self, m):
        d = (m.y1 - m.y0).astype(float)
        m.add_le(d, self.eta); m.add_le(-d, self.eta)


class DesignEffectSign(Assumption):
    def __init__(self, sign):
        assert sign in ("down", "up")
        self.sign = sign

    def apply(self, m):
        m.zero |= (m.y1 > m.y0) if self.sign == "down" else (m.y1 < m.y0)


class NoLiars(Assumption):
    vocab = "A.no_liars"

    def apply(self, m):
        m.zero |= m.liar > 0


class LiarCap(Assumption):
    relaxes = "A.no_liars"

    def __init__(self, delta, scope="global"):
        assert scope in ("global", "stratum")
        self.delta, self.scope = delta, scope

    def apply(self, m):
        row = m.liar - self.delta * m.z
        if self.scope == "global":
            m.add_le(row)
        else:
            for y in range(m.J + 1):
                m.add_le(row * (m.y1 == y))


class LiarsOnlyAt(Assumption):
    relaxes = "A.no_liars"

    def __init__(self, strata):
        self.strata = tuple(sorted(strata))

    def apply(self, m):
        m.zero |= (m.liar > 0) & ~np.isin(m.y1, self.strata)


class NoFalseConfessions(Assumption):
    vocab = "A.no_overreport"

    def apply(self, m):
        m.zero |= m.confessor > 0


class FalseConfessionCap(Assumption):
    relaxes = "A.no_overreport"

    def __init__(self, gamma, scope="global"):
        assert scope in ("global", "stratum")
        self.gamma, self.scope = gamma, scope

    def apply(self, m):
        row = m.confessor - self.gamma * (1 - m.z)
        if self.scope == "global":
            m.add_le(row)
        else:
            for y in range(m.J + 1):
                m.add_le(row * (m.y1 == y))


class PrevalenceAtMost(Assumption):
    def __init__(self, c):
        self.c = c

    def apply(self, m):
        m.add_le(m.z.astype(float), self.c)


class PrevalenceAtLeast(Assumption):
    def __init__(self, c):
        self.c = c

    def apply(self, m):
        m.add_le(-m.z.astype(float), -self.c)


def blair_imai():
    """Blair and Imai (2012): no design effect and no liars (false confessions ruled out too)."""
    return [NoDesignEffect(), NoLiars(), NoFalseConfessions()]


# ---------------------------------------------------------------- results

@dataclass
class Result:
    feasible: bool
    lower: float = None
    upper: float = None
    assumptions: list = field(default_factory=list)
    x_lower: np.ndarray = None
    x_upper: np.ndarray = None

    def __repr__(self):
        if not self.feasible:
            return "Result(refuted)"
        return f"Result([{self.lower:.4f}, {self.upper:.4f}])"


def build(data, assumptions):
    m = Model(data)
    for a in assumptions:
        a.apply(m)
    return m


def bounds(data, assumptions):
    """Sharp lower and upper prevalence under the assumptions, or Result(feasible=False) if the data refute them."""
    m = build(data, assumptions)
    lo, xl = m.solve(m.z)
    if lo is None:
        return Result(False, assumptions=list(assumptions))
    hi, xu = m.solve(m.z, maximize=True)
    return Result(True, lo, hi, list(assumptions), xl, xu)


def type_ranges(data, assumptions):
    """Sharp range of P(y0 = y, z = k) for each control count y and trait k; None if refuted.
    Under blair_imai() every range collapses to the Blair-Imai (2012) identified share."""
    m = build(data, assumptions)
    out = {}
    for y in range(data.J + 1):
        for k in (0, 1):
            c = ((m.y0 == y) & (m.z == k)).astype(float)
            lo, _ = m.solve(c)
            if lo is None:
                return None
            hi, _ = m.solve(c, maximize=True)
            out[(y, k)] = (lo, hi)
    return out


def blair_imai_shares(data):
    """Closed form of Blair and Imai (2012), for checking: pi(y,1) = F0(y) - F1(y), pi(y,0) = F1(y) - F0(y-1)."""
    F0, F1 = np.cumsum(data.q0), np.cumsum(data.q1)
    out = {}
    for y in range(data.J + 1):
        out[(y, 1)] = F0[y] - F1[y]
        out[(y, 0)] = F1[y] - (F0[y - 1] if y else 0.0)
    return out


def min_share(data, assumptions, share):
    """Smallest value of share(model) . x over models consistent with the data and the assumptions (None if none).
    share is a function of the Model returning a vector over types, e.g. lambda m: m.moved."""
    m = build(data, assumptions)
    v, _ = m.solve(share(m))
    return v


def min_design_effect(data, assumptions=()):
    """eps_min: the smallest share of respondents whose control-item answer must move for the data to fit."""
    return min_share(data, assumptions, lambda m: m.moved)


def breakdown(data, assumptions, param, c, lo=0.0, hi=1.0, tol=1e-7):
    """Largest value p of a sensitivity parameter at which every model has pi > c, i.e. the claim 'prevalence
    exceeds c' survives. param(p) returns the Assumption for value p (e.g. lambda e: DesignEffectTV(e)); the
    feasible set must grow with p. Returns inf if the claim survives at hi, None if the model is refuted at hi,
    and lo if the claim already fails at lo. Bisection on feasibility of {pi <= c}; the answer is the infimum
    of p at which some model reaches pi <= c."""
    def refutes_claim(p):
        return bounds(data, list(assumptions) + [param(p), PrevalenceAtMost(c)]).feasible
    if not bounds(data, list(assumptions) + [param(hi)]).feasible:
        return None
    if not refutes_claim(hi):
        return np.inf
    if refutes_claim(lo):
        return lo
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if refutes_claim(mid):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def breakdown_design_effect(data, assumptions, c):
    """Exact LP version of breakdown for the design-effect share: the smallest eps at which some consistent model
    has pi <= c (claims 'pi > c' hold for every eps below it). None if no model reaches pi <= c at any eps."""
    return min_share(data, list(assumptions) + [PrevalenceAtMost(c)], lambda m: m.moved)


# ---------------------------------------------------------------- Li (2019)

def li_lambda(data, extra=()):
    """Largest liar share among holders the top stratum (y1 = J) can have under the extra assumptions.
    The truthful top holders are observed directly (q1[J+1] when there are no false confessions), so the ratio
    L / (L + truthful) is largest when the liar share L is; both come from one LP."""
    m = build(data, list(extra))
    top = (m.y1 == m.J).astype(float)
    L, x = m.solve(m.liar * top, maximize=True)
    if L is None:
        return None
    truthful = float(((m.z == 1) & (m.w == 0) & (m.y1 == m.J)) @ x)
    return L / (L + truthful) if L + truthful > TOL else 0.0


def li2019(data, extra=(NoDesignEffect(), NoFalseConfessions())):
    """Li (2019) bounds: no design effect, liars allowed with a liar share in every stratum no larger than the
    largest the top stratum can hold. Returns (Result, lambda)."""
    lam = li_lambda(data, extra)
    if lam is None:
        return Result(False, assumptions=list(extra)), None
    return bounds(data, list(extra) + [LiarCap(lam, "stratum")]), lam


def li_monotone_upper(data, extra, grid=201, refine=4):
    """Upper bound under Li's monotone-liar assumption when the top stratum's liar share is not pinned down
    (for example with a design effect): for each lambda the top stratum has liar share exactly lambda and every
    stratum at most lambda; maximise over lambda by grid and local refinement (an inner approximation)."""
    def at(lam):
        m = build(data, list(extra) + [LiarCap(lam, "stratum")])
        top = (m.y1 == m.J)
        m.add_eq(m.liar * top - lam * m.z * top, 0.0)
        v, _ = m.solve(m.z, maximize=True)
        return -np.inf if v is None else v
    lo, hi, best = 0.0, 1 - 1e-9, -np.inf
    for _ in range(refine + 1):
        lams = np.linspace(lo, hi, grid)
        vals = [at(l) for l in lams]
        i = int(np.argmax(vals))
        best = max(best, vals[i])
        step = (hi - lo) / (grid - 1)
        lo, hi = max(0.0, lams[i] - 2 * step), min(1 - 1e-9, lams[i] + 2 * step)
    return None if best == -np.inf else best


# ---------------------------------------------------------------- lattice

def lattice(data, menu, base=()):
    """Bounds for base plus every subset of menu (a dict name -> Assumption). Returns a list of
    (names, Result), smallest subsets first, so a reader can see which assumption buys which part of the bound."""
    names = list(menu)
    out = []
    for k in range(len(names) + 1):
        for sub in combinations(names, k):
            out.append((sub, bounds(data, list(base) + [menu[n] for n in sub])))
    return out


# ---------------------------------------------------------------- specs (for statements and scripts)

ASSUMPTIONS = {c.__name__: c for c in (NoDesignEffect, DesignEffectTV, DesignEffectMean, DesignEffectSign, NoLiars,
                                       LiarCap, LiarsOnlyAt, NoFalseConfessions, FalseConfessionCap,
                                       PrevalenceAtMost, PrevalenceAtLeast)}


def from_spec(spec):
    """["DesignEffectTV", 0.05] or {"name": "LiarCap", "args": [0.1, "stratum"]} -> Assumption."""
    if isinstance(spec, str):
        name, args = spec, []
    elif isinstance(spec, dict):
        name, args = spec["name"], spec.get("args", [])
    else:
        name, args = spec[0], list(spec[1:])
    if name not in ASSUMPTIONS:
        raise ValueError(f"unknown assumption {name}; known: {sorted(ASSUMPTIONS)}")
    return ASSUMPTIONS[name](*args)
