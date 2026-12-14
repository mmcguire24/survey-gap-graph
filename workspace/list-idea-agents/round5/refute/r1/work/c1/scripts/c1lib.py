"""Shared test code for c1 (numpy + math only; scipy is not installed here).

Notation: V observed list count, T list arm (1 = sensitive item shown), D direct answer (1 = admits).
"""
import math
import numpy as np

SQ2 = math.sqrt(2.0)


def Phi(z):
    return 0.5 * (1.0 + math.erf(z / SQ2))


# ---------- exact one-sided two-sample comparison of proportions (Fisher, conditional) ----------
_LF = np.concatenate([[0.0], np.cumsum(np.log(np.arange(1, 400001)))])


def _logC(n, k):
    return _LF[n] - _LF[k] - _LF[n - k]


def fisher_greater(a1, n1, a0, n0):
    """One-sided Fisher exact p for H0: p1 <= p0 vs H1: p1 > p0 (a1 successes of n1 in group 1).
    Valid (size <= alpha) for the composite one-sided null of two independent binomials."""
    K = a1 + a0
    N = n1 + n0
    lo, hi = max(0, K - n0), min(K, n1)
    if a1 <= lo:
        return 1.0
    x = np.arange(a1, hi + 1)
    lt = _logC(K, x) + _logC(N - K, n1 - x) - _logC(N, n1)
    return float(min(1.0, np.exp(lt).sum()))


def fisher_two_sided(a1, n1, a0, n0):
    return min(1.0, 2 * min(fisher_greater(a1, n1, a0, n0), fisher_greater(a0, n0, a1, n1)))


# ---------- the 2J no-design-effect inequalities (Blair-Imai form), exact, Bonferroni ----------
def ineq_test(v1, v0, J):
    """v1 treated counts, v0 control counts (one stratum). Returns Bonferroni p over the 2J nontrivial
    inequalities F1(v) <= F0(v) (v = 0..J-1) and F0(v) <= F1(v+1) (v = 0..J-1), each by a one-sided exact test,
    and the list of the 2J raw p-values."""
    v1 = np.asarray(v1); v0 = np.asarray(v0)
    n1, n0 = len(v1), len(v0)
    if n1 == 0 or n0 == 0:
        return 1.0, []
    ps = []
    for v in range(J):
        # violation of F1(v) <= F0(v): treated has MORE mass at <= v
        ps.append(fisher_greater(int((v1 <= v).sum()), n1, int((v0 <= v).sum()), n0))
        # violation of F0(v) <= F1(v+1): control has more mass at <= v than treated at <= v+1
        ps.append(fisher_greater(int((v0 <= v).sum()), n0, int((v1 <= v + 1).sum()), n1))
    return min(1.0, len(ps) * min(ps)), ps


# ---------- Aronow et al. Placebo Test I (mean among admitters) ----------
def aronow_test1(v1, v0):
    v1 = np.asarray(v1, float); v0 = np.asarray(v0, float)
    b = v1.mean() - v0.mean()
    se = math.sqrt(v1.var(ddof=1) / len(v1) + v0.var(ddof=1) / len(v0))
    return b, se, 2 * (1 - Phi(abs(b - 1) / se))


# ---------- shift-equality permutation test among admitters ----------
def shift_perm_test(v1, v0, J, B=999, rng=None):
    """H0: law(V - 1 | T=1) == law(V | T=0) within the admitter stratum. Exact permutation test (arm labels
    exchangeable under H0) with a Pearson chi-square statistic on categories -1..J+1. Permutations drawn as
    multivariate hypergeometric tables (equivalent to relabelling)."""
    rng = rng or np.random.default_rng(0)
    s1 = np.asarray(v1) - 1
    s0 = np.asarray(v0)
    cats = np.arange(-1, J + 1)
    c1 = np.array([(s1 == c).sum() for c in cats]); c0 = np.array([(s0 == c).sum() for c in cats])
    n1 = int(c1.sum())
    pool = c1 + c0
    if n1 == 0 or c0.sum() == 0:
        return 1.0, 0.0
    keep = pool > 0
    pool = pool[keep]; c1 = c1[keep]; c0 = c0[keep]
    N = pool.sum()
    e1 = n1 * pool / N; e0 = (N - n1) * pool / N

    def stat(t1):
        t0 = pool - t1
        return (((t1 - e1) ** 2) / e1).sum(-1) + (((t0 - e0) ** 2) / e0).sum(-1)

    obs = stat(c1)
    perm = rng.multivariate_hypergeometric(pool, n1, size=B)
    st = stat(perm)
    p = (1 + (st >= obs - 1e-12).sum()) / (B + 1)
    return float(p), float(obs)


def full_content_test(V, T, D, J, direct_after_list=False, B=999, rng=None, alpha_split=None):
    """M4: full testable content of the list + direct-question model.
    Components: (b) shift equality among admitters (permutation), (c) 2J inequalities among deniers (exact,
    Bonferroni), (a) if direct_after_list: D independent of T (two-sided Fisher). Bonferroni across components."""
    V = np.asarray(V); T = np.asarray(T); D = np.asarray(D)
    pb, _ = shift_perm_test(V[(T == 1) & (D == 1)], V[(T == 0) & (D == 1)], J, B=B, rng=rng)
    pc, _ = ineq_test(V[(T == 1) & (D == 0)], V[(T == 0) & (D == 0)], J)
    comps = {"shift_admitters": pb, "ineq_deniers": pc}
    if direct_after_list:
        comps["D_indep_T"] = fisher_two_sided(int(D[T == 1].sum()), int((T == 1).sum()),
                                              int(D[T == 0].sum()), int((T == 0).sum()))
    p = min(1.0, len(comps) * min(comps.values()))
    return p, comps


def holm(ps):
    ps = np.asarray(ps, float); m = len(ps)
    order = np.argsort(ps); adj = np.empty(m); run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (m - r) * ps[i])); adj[i] = run
    return adj
