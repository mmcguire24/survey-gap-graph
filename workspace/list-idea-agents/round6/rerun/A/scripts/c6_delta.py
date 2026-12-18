"""C6: delta_f(eps) = sum_y (f(y-1) - e^eps f(y))_+ over y = 0..J+1, list channel with J=0, f = point mass at 0.
Q0 = f on {0,1} (f(1)=0), Q1(y) = f(y-1). Also checked as the max over answer sets S of Q1(S) - e^eps Q0(S)."""
import json, sys, itertools
import sympy as sp
eps = sp.symbols('eps', nonnegative=True)
J = 0; f = {0: sp.Integer(1)}
fy = lambda y: f.get(y, sp.Integer(0))
Q0 = {y: fy(y) for y in range(J + 2)}; Q1 = {y: fy(y - 1) for y in range(J + 2)}
delta = sum(sp.Max(Q1[y] - sp.exp(eps) * Q0[y], 0) for y in range(J + 2))
sets = [S for r in range(J + 3) for S in itertools.combinations(range(J + 2), r)]
vals = {str(eps0): max(sum(Q1[y] for y in S) - sp.exp(eps0) * sum(Q0[y] for y in S) for S in sets) for eps0 in (0, sp.Rational(1, 2), 1, 5)}
out = {'delta_symbolic': str(sp.simplify(delta)), 'max_over_sets': {k: str(v) for k, v in vals.items()}}
print(out); json.dump(out, open(sys.argv[1], 'w'), indent=1)
