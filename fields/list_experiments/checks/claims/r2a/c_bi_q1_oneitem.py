# Run: python3 c_bi_q1_oneitem.py. 2026-12-13 printed: "BI-refuted 15 fit with at-most-one-down 13 fit with any down 13"; AMJ14_1 eps_min 0.079 (one-item) vs 0.050; upper bounds 0.668-1.0.
"""le-W2092564267 Q1 / R9 setting: sharp bounds when adding the sensitive item lowers the control count by at most one
item (y1 in {y0-1, y0}), no liars, no false confessions; compare with sign-only deflation and with no design effect.
Also: smallest share of deflaters needed (eps_min under the one-item restriction)."""
from common import L, load_lists
class AtMostOneDown(L.Assumption):
    def apply(self, m):
        m.zero |= ~((m.y1 == m.y0) | (m.y1 == m.y0 - 1))
base = [L.NoLiars(), L.NoFalseConfessions()]
f = lambda r: (round(r.lower, 4), round(r.upper, 4)) if r.feasible else 'refuted'
n_ref_bi = n_fit_one = n_fit_sign = 0
for d in load_lists():
    bi = L.bounds(d, L.blair_imai())
    one = L.bounds(d, base + [AtMostOneDown()])
    sgn = L.bounds(d, base + [L.DesignEffectSign('down')])
    e1 = L.min_design_effect(d, base + [AtMostOneDown()]) if one.feasible else None
    if not bi.feasible:
        n_ref_bi += 1; n_fit_one += one.feasible; n_fit_sign += sgn.feasible
    print(d.key, 'DiM', round(d.dim, 4), 'BI', f(bi), '| at most one down', f(one), 'eps_min', None if e1 is None else round(e1, 4), '| any down', f(sgn))
print('BI-refuted', n_ref_bi, 'fit with at-most-one-down', n_fit_one, 'fit with any down', n_fit_sign)
