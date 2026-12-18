"""Exact (rational) checks of Lemma 2, Corollary 2's estimator, and Corollary 2's necessity by explicit pairs of
joint laws that give identical arm distributions but different K-way joint prevalence.
Model: Y in {0..J} (control count), Z in {0,1}^K; arm A reports T_A = Y + sum_{k in A} Z_k."""
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, "/mnt/project-files/list-idea-agents/round6/sandbox/fields/list_experiments/pipeline")
import sympy
from runstamp import Run
pc = lambda x: bin(x).count("1")

def states(K, J): return [(y, z) for y in range(J + 1) for z in range(1 << K)]

def arm_law(p, K, J, A):
    law = {}
    for (y, z), pr in p.items():
        t = y + pc(z & A); law[t] = law.get(t, 0) + pr
    return {t: v for t, v in sorted(law.items()) if v != 0}

def mu(p, B): return sum(pr for (y, z), pr in p.items() if (z & B) == B)

def cvec(p, K, J):
    return {(B, r): sum(pr * comb(y, r) for (y, z), pr in p.items() if (z & B) == B) for B in range(1 << K) for r in range(J + 1)}

def from_c(c, K, J):
    S = states(K, J); keys = [(B, r) for B in range(1 << K) for r in range(J + 1)]
    M = sympy.Matrix([[comb(y, r) * (1 if (z & B) == B else 0) for (y, z) in S] for (B, r) in keys])
    pv = M.LUsolve(sympy.Matrix([sympy.Rational(c[k].numerator, c[k].denominator) for k in keys]))
    return {s: Fr(int(sympy.fraction(v)[0]), int(sympy.fraction(v)[1])) for s, v in zip(S, pv)}

def counterexample(K, J, A0, eps=Fr(1, 1000)):
    S = states(K, J); p = {s: Fr(1, len(S)) for s in S}
    c = cvec(p, K, J); full = (1 << K) - 1; rest = full & ~A0
    # psi = prod_{A0} x * prod_{rest}(1-x): coefficient of x^{A0|E} is (-1)^{|E|}; it lives at level n=K
    E = rest
    while True:
        Bm = A0 | E; r = K - pc(Bm); assert 0 <= r <= J
        c[(Bm, r)] += eps * (-1) ** pc(E)
        if E == 0: break
        E = (E - 1) & rest
    q = from_c(c, K, J)
    assert all(v >= 0 for v in q.values()) and sum(q.values()) == 1
    same = [A for A in range(1 << K) if arm_law(p, K, J, A) == arm_law(q, K, J, A)]
    return dict(K=K, J=J, missing_arm=[k for k in range(K) if A0 >> k & 1], eps=str(eps),
                arms_with_identical_law=len(same), arms_total=1 << K,
                only_missing_arm_differs=(set(range(1 << K)) - set(same)) == {A0},
                mu_full_P=str(mu(p, full)), mu_full_Q=str(mu(q, full)), lowest_cell_prob_Q=str(min(q.values())))

with Run(__file__, root="/mnt/project-files/list-idea-agents/round6/refute/r1/results", seed=7) as run:
    random.seed(7); out = {"lemma2": [], "estimator": [], "counterexamples": []}
    for K, J in [(2, 1), (2, 3), (3, 2), (3, 3), (4, 2)]:
        S = states(K, J); w = [random.randint(1, 9) for _ in S]; p = {s: Fr(wi, sum(w)) for s, wi in zip(S, w)}
        c = cvec(p, K, J); ok = True
        for A in range(1 << K):
            law = arm_law(p, K, J, A)
            for n in range(0, J + pc(A) + 1):
                lhs = sum(pr * comb(t, n) for t, pr in law.items())
                rhs = sum(c[(B, n - pc(B))] for B in range(1 << K) if (B & ~A) == 0 and max(0, n - J) <= pc(B) <= n)
                ok &= (lhs == rhs)
        out["lemma2"].append(dict(K=K, J=J, holds=ok))
        full = (1 << K) - 1
        est = sum((-1) ** (K - pc(A)) * sum(pr * comb(t, K) for t, pr in arm_law(p, K, J, A).items())
                  for A in range(1 << K) if pc(A) >= K - J)
        out["estimator"].append(dict(K=K, J=J, n_arms_used=sum(1 for A in range(1 << K) if pc(A) >= K - J),
                                     exact_match=(est == mu(p, full))))
    for K, J, A0 in [(2, 2, 0b00), (2, 2, 0b01), (3, 3, 0b000), (3, 3, 0b010), (3, 1, 0b011), (4, 4, 0b0000)]:
        out["counterexamples"].append(counterexample(K, J, A0))
    for k, v in out.items():
        for x in v: print(k, x)
    run.save("verify_exact.json", out)
