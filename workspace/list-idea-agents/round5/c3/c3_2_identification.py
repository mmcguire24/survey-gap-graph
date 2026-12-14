"""c3-2 (a) reproduce a published Blair-Imai type share with its SE (RIS16, Rosenfeld-Imai-Shapiro 2016:
'truthful NO with control count 4 is -0.03 (SE 0.01)'); (b) check by the engine LP that, with trait status
verified and NO design effect held, the per-stratum misreport mass is point-identified and equals the closed
form, for holders (liars) and for non-holders (false confessions)."""
import numpy as np
from common import D, L, runstamp, RESULTS, LISTS
from profile_tests import profile

with runstamp.Run(__file__, data=[LISTS, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "profile_tests.py")], seed=3, root=RESULTS) as run:
    out = {}
    raw = D.load("RIS16", coordinate="raw")
    dr = L.ListData(raw["J"], raw["n0"], raw["n1"], True, "RIS16/raw")
    s = L.blair_imai_shares(dr)
    n0, n1 = sum(raw["n0"]), sum(raw["n1"])
    F1 = np.cumsum(dr.q1); F0 = np.cumsum(dr.q0)
    y = 4   # share (y, 0) = F1(y) - F0(y-1)
    se = np.sqrt(F1[y] * (1 - F1[y]) / n1 + F0[y - 1] * (1 - F0[y - 1]) / n0)
    out["ris16_share_4_0"] = dict(value=float(s[(4, 0)]), se=float(se), published="-0.03 (SE 0.01)")
    # (b) engine check on random verified populations
    rng = np.random.default_rng(3)
    maxerr = {"holders": 0.0, "non_holders": 0.0}
    for t in range(200):
        J = int(rng.integers(2, 6))
        p = rng.dirichlet(np.ones(J + 1))
        lam = rng.uniform(0, 0.6, J + 1)
        # holders: control = y0, treated = y0 + 1 - w
        q0 = p
        q1 = np.zeros(J + 2)
        for a in range(J + 1):
            q1[a] += p[a] * lam[a]; q1[a + 1] += p[a] * (1 - lam[a])
        d = L.ListData(J, list(q0), list(q1), True, "verified_holders")
        m = L.build(d, [L.NoDesignEffect(), L.NoFalseConfessions(), L.PrevalenceAtLeast(1.0)])
        for a in range(J + 1):
            f = m.liar * (m.y0 == a)
            lo, _ = m.solve(f); hi, _ = m.solve(f, maximize=True)
            maxerr["holders"] = max(maxerr["holders"], abs(lo - p[a] * lam[a]), abs(hi - p[a] * lam[a]))
        # non-holders: treated = y0 + w
        q1 = np.zeros(J + 2)
        for a in range(J + 1):
            q1[a] += p[a] * (1 - lam[a]); q1[a + 1] += p[a] * lam[a]
        d = L.ListData(J, list(q0), list(q1), True, "verified_nonholders")
        m = L.build(d, [L.NoDesignEffect(), L.NoLiars(), L.PrevalenceAtMost(0.0)])
        for a in range(J + 1):
            f = m.confessor * (m.y0 == a)
            lo, _ = m.solve(f); hi, _ = m.solve(f, maximize=True)
            maxerr["non_holders"] = max(maxerr["non_holders"], abs(lo - p[a] * lam[a]), abs(hi - p[a] * lam[a]))
    out["engine_vs_closed_form_maxerr"] = maxerr
    # (c) the same populations WITHOUT verification: liar mass per stratum is not identified (range width)
    J = 3; p = np.array([0.1, 0.3, 0.4, 0.2]); lam = np.array([0.0, 0.0, 0.0, 0.4]); pi = 0.3
    q0 = p.copy(); q1 = np.zeros(J + 2)
    for a in range(J + 1):   # population mixes holders (pi) and non-holders, independent of y0
        q1[a] += (1 - pi) * p[a] + pi * p[a] * lam[a]; q1[a + 1] += pi * p[a] * (1 - lam[a])
    d = L.ListData(J, list(q0), list(q1), True, "unverified_example")
    m = L.build(d, [L.NoDesignEffect(), L.NoFalseConfessions()])
    rng_ = []
    for a in range(J + 1):
        f = m.liar * (m.y0 == a)
        lo, _ = m.solve(f); hi, _ = m.solve(f, maximize=True)
        rng_.append([lo, hi])
    out["unverified_example_liar_mass_ranges"] = dict(true=(pi * p * lam).tolist(), ranges=rng_)
    run.save("c3_2_identification.json", out)
    print(out)
