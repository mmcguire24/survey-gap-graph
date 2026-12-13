# Run: python3 c_r8_ceiling_floor.py   (LISTLP_DIR or ../../../../../bounds). 2026-12-13 printed: "lists 32 BI refuted 15 CF lower != DiM 0 CF infeasible 15" (ceiling/floor liars rescue 0 of 15 BI-refuted lists; lower bound = DiM on the other 17).
"""Check le-W2092564267 R8: sharp bounds under ceiling/floor liars (no design effect, no false confessions);
claimed lower bound = difference in means. Compare the LP sharp lower bound with DiM on 32 lists."""
from common import L, load_lists
rows = []
for d in load_lists():
    J = d.J
    bi = L.bounds(d, L.blair_imai())
    cf = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([0, J])])
    cfl = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions(), L.LiarsOnlyAt([J])])
    rows.append((d.key, J, round(d.dim, 4), bi.feasible, cf.feasible,
                 None if not cf.feasible else round(cf.lower, 4), None if not cf.feasible else round(cf.upper, 4)))
    print(rows[-1])
n_diff = sum(1 for r in rows if r[4] and abs(r[5] - r[2]) > 1e-6)
n_inf = sum(1 for r in rows if not r[4])
print('lists', len(rows), 'BI refuted', sum(1 for r in rows if not r[3]), 'CF lower != DiM', n_diff, 'CF infeasible', n_inf)
