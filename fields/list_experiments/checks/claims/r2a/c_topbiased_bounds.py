# Run: python3 c_topbiased_bounds.py. 2026-12-13 printed: "BI-refuted lists: 15 ; rescued by top-biased p<=.03: 0 ; by uniform p<=.03: 0"; BIL14 top lower 0.0235, ACCG15_4 0.1144 (BCI independence form).
"""Record le-W2781040951 Q2: bounds on prevalence when a share p <= pbar of respondents give a top-biased answer
(J in control, J+1 in treatment) or a uniform answer, independent of type and arm, with the Blair-Imai
assumptions on the rest. Clean data: c = (q - p*e)/(1-p). Under BI the clean model is just identified, so
pi(p) = (DiM - p)/(1-p) (top) or (DiM - p/2)/(1-p) (uniform); the feasible p form an interval (linear in p)."""
import numpy as np
from common import L, load_lists

def bi_shares_scaled(q0, q1, J):
    """(1-p)-scaled BI type shares are linear: share(y,1) = F0(y) - F1(y), share(y,0) = F1(y) - F0(y-1)."""
    F0, F1 = np.cumsum(q0), np.cumsum(q1)[:J + 1]
    s1 = F0 - F1
    s0 = F1 - np.concatenate([[0.0], F0[:-1]])
    return np.concatenate([s1, s0])

def feasible_p(d, kind, grid=np.linspace(0, 0.2, 20001)):
    J = d.J
    e0, e1 = np.zeros(J + 1), np.zeros(J + 2)
    if kind == 'top':
        e0[J] = 1; e1[J + 1] = 1
    else:
        e0[:] = 1 / (J + 1); e1[:] = 1 / (J + 2)
    ok = []
    for p in grid:
        c0, c1 = d.q0 - p * e0, d.q1 - p * e1
        if c0.min() < -1e-12 or c1.min() < -1e-12: ok.append(False); continue
        ok.append(bi_shares_scaled(c0, c1, J).min() >= -1e-12)
    ok = np.array(ok)
    return grid[ok]

rows = []
for d in load_lists():
    out = [d.key, round(d.dim, 4)]
    for kind, shift in [('top', 1.0), ('unif', 0.5)]:
        fp = feasible_p(d, kind)
        if len(fp) == 0:
            out += [None, None, None]; continue
        pmin = fp.min()
        sel = fp[fp <= 0.03]
        if len(sel):
            vals = (d.dim - shift * sel) / (1 - sel)
            out += [round(pmin, 4), round(vals.min(), 4), round(vals.max(), 4)]
        else:
            out += [round(pmin, 4), None, None]
    out.append(round(d.q1[-1], 4))
    rows.append(out); print(out)
print('columns: key, DiM, top p_min, top lower(p<=.03), top upper, unif p_min, unif lower, unif upper, share of treated at J+1')
bi_ref = [r for r in rows if r[2] is None or r[2] > 0]
print('BI-refuted lists:', len(bi_ref), '; rescued by top-biased p<=.03:', sum(1 for r in bi_ref if r[2] is not None and r[2] <= 0.03),
      '; by uniform p<=.03:', sum(1 for r in bi_ref if r[5] is not None and r[5] <= 0.03))
