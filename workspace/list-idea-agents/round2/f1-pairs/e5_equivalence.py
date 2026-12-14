"""E5. Observational equivalence checks (sharp sets computed two ways on the 32 lists, at eps_min, no liars):
 (i)  top-biased error share <= a with the error respondents' trait free  ==  false confessions allowed only at the
      raw ceiling (control J, treated J+1), share <= a of everyone (YES-coded lists); in NO-coded lists the same error
      == liars allowed only at the mirrored floor (control 0, treated 0), share <= a of everyone.
"""
import json, numpy as np, xlp
L = xlp.L
a = 0.03
mx = 0.0; res = {}
for k in xlp.LISTS:
    d = xlp.data(k)
    e = xlp.min_of(d, xlp.moved, eps="free", liar=None, nofc=True) + 1e-9
    b_err = xlp.bounds(d, eps=e, liar=None, top=a)
    m = xlp.build(d, eps=e, liar="free", nofc=False)
    J = d.J
    if d.affirmative:
        fc = (m.z_t == 0) & (m.w == 1)
        m.zero[:m.nt] |= fc & ~((m.y0 == J) & (m.y1 == J))
        liar = (m.z_t == 1) & (m.w == 1); m.zero[:m.nt] |= liar
        m.add_le(m.vec(fc.astype(float)), a)
    else:
        liar = (m.z_t == 1) & (m.w == 1)
        m.zero[:m.nt] |= liar & ~((m.y0 == 0) & (m.y1 == 0))
        m.zero[:m.nt] |= (m.z_t == 0) & (m.w == 1)
        m.add_le(m.vec(liar.astype(float)), a)
    lo, _ = m.solve(m.z); hi, _ = m.solve(m.z, maximize=True)
    diff = max(abs(lo - b_err[0]), abs(hi - b_err[1]))
    mx = max(mx, diff)
    res[k] = {"top_error": b_err, "equivalent_misreport_model": (lo, hi), "max_abs_diff": diff}
print("(i) max |difference| over 32 lists:", mx)
json.dump(res, open("e5_results.json", "w"), indent=1)
