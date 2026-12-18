"""C1: sharp LP interval of P(Z1=Z2=1), K=2, J=2, arms {1},{2},{1,2} (no control-only arm).
Unknown: law p over (Y,Z1,Z2) in {0..J}x{0,1}^2. Constraints: p sums to 1, and the law of
T_A = Y + sum_{k in A} Z_k matches the truth for A in arms. Endpoints certified with exact
rational primal and dual solutions (Fraction)."""
import itertools, json, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

J = 2
ARMS = [(0,), (1,), (0, 1)]
cells = [(y, z1, z2) for y in range(J + 1) for z1 in (0, 1) for z2 in (0, 1)]

def constraints():
    rows, labels = [], []
    rows.append([1] * len(cells)); labels.append(('total',))
    for A in ARMS:
        for t in range(J + len(A) + 1):
            rows.append([1 if c[0] + sum(c[1 + k] for k in A) == t else 0 for c in cells]); labels.append((A, t))
    return rows, labels

def truth_law(py, p1, p2, joint=None):
    """py: dict y->prob (Fractions); Z indep of Y; (Z1,Z2) independent Bern(p1),Bern(p2) unless joint given."""
    law = {}
    for c in cells:
        y, z1, z2 = c
        if joint is None:
            pz = (p1 if z1 else 1 - p1) * (p2 if z2 else 1 - p2)
        else:
            pz = joint[(z1, z2)]
        law[c] = py.get(y, Fr(0)) * pz
    return law

def exact_cert(A, b, c, res):
    """Return exact optimum if rationalized primal x and dual y certify optimality, else None."""
    x = [Fr(v).limit_denominator(10**6) for v in res.x]
    x = [max(v, Fr(0)) for v in x]
    y = [Fr(v).limit_denominator(10**6) for v in res.eqlin.marginals]
    ok_p = all(sum(Fr(A[i][j]) * x[j] for j in range(len(x))) == b[i] for i in range(len(b)))
    # dual feasibility for min c'x, Ax=b, x>=0: c - A'y >= 0
    ok_d = all(c[j] - sum(Fr(A[i][j]) * y[i] for i in range(len(b))) >= 0 for j in range(len(x)))
    pv = sum(c[j] * x[j] for j in range(len(x))); dv = sum(b[i] * y[i] for i in range(len(b)))
    return pv if (ok_p and ok_d and pv == dv) else None

def interval(law):
    rows, labels = constraints()
    p = np.array([float(law[c]) for c in cells])
    b = [sum(Fr(r[j]) * law[cells[j]] for j in range(len(cells))) for r in rows]
    tgt = [Fr(1) if (c[1] == 1 and c[2] == 1) else Fr(0) for c in cells]
    out = []
    for sgn in (1, -1):
        cvec = [sgn * t for t in tgt]
        res = linprog(np.array([float(v) for v in cvec]), A_eq=np.array(rows, float), b_eq=np.array([float(v) for v in b]),
                      bounds=[(0, None)] * len(cells), method='highs')
        assert res.status == 0
        ex = exact_cert(rows, b, cvec, res)
        out.append({'float': sgn * res.fun, 'exact': None if ex is None else str(sgn * ex)})
    return {'lower': out[0], 'upper': out[1], 'truth': str(sum(law[c] for c in cells if c[1] and c[2]))}

h = Fr(1, 2)
cases = {
 'Y=0, Z1~B(.3), Z2~B(.2) indep': truth_law({0: Fr(1)}, Fr(3, 10), Fr(1, 5)),
 'Y~Bin(2,.5) indep, same Z': truth_law({0: Fr(1, 4), 1: Fr(1, 2), 2: Fr(1, 4)}, Fr(3, 10), Fr(1, 5)),
 'Y=0, no joint holders (P(1,0)=.3,P(0,1)=.2)': truth_law({0: Fr(1)}, None, None,
      joint={(1, 1): Fr(0), (1, 0): Fr(3, 10), (0, 1): Fr(1, 5), (0, 0): Fr(1, 2)}),
}
results = {k: interval(v) for k, v in cases.items()}
print(json.dumps(results, indent=1))
json.dump(results, open(sys.argv[1], 'w'), indent=1)
