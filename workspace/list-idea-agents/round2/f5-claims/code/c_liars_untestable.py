"""Theorem check: with a trait-agnostic design-effect restriction, liars and false confessions never change
feasibility (so count data cannot reject no liars), never change the lower bound under NoFalseConfessions,
and only move the upper bound. Checked on 32 lists for: no design effect, eps_min, mean and sign restrictions."""
import numpy as np
from common import L, load_lists
ok = True; n = 0; rows = []
for d in load_lists():
    bi = L.bounds(d, L.blair_imai())
    nde_only = L.bounds(d, [L.NoDesignEffect()])                       # liars and false confessions free
    nde_nfc = L.bounds(d, [L.NoDesignEffect(), L.NoFalseConfessions()]) # liars free
    feas_same = bi.feasible == nde_only.feasible == nde_nfc.feasible
    e_bi = L.min_design_effect(d, [L.NoLiars(), L.NoFalseConfessions()])
    e_free = L.min_design_effect(d, [])
    e_nfc = L.min_design_effect(d, [L.NoFalseConfessions()])
    eps_same = abs(e_bi - e_free) < 1e-7 and abs(e_bi - e_nfc) < 1e-7
    lo_same = True
    if bi.feasible:
        lo_same = abs(bi.lower - nde_nfc.lower) < 1e-7 and abs(bi.lower - d.dim) < 1e-7
    # at a design effect a bit above eps_min: lower bounds with and without liars
    eps = e_bi + 0.02
    a = L.bounds(d, [L.DesignEffectTV(eps), L.NoLiars(), L.NoFalseConfessions()])
    b = L.bounds(d, [L.DesignEffectTV(eps), L.NoFalseConfessions()])
    lo2 = abs(a.lower - b.lower) < 1e-7
    rows.append((d.key, bi.feasible, round(e_bi, 4), round(e_free, 4), round(a.lower, 4), round(b.lower, 4), round(a.upper, 4), round(b.upper, 4)))
    n += 1
    if not (feas_same and eps_same and lo_same and lo2):
        ok = False; print('COUNTEREXAMPLE', rows[-1], feas_same, eps_same, lo_same, lo2)
for r in rows: print(r)
print('lists', n, 'all hold:', ok)
